"""Step 8.75.1 rows F1 to F7: FreeCAD finder (build_parts.common.freecadcmd_path) and preflight_check.
Finder rows plant a fake environment, PATH lookup, install roots and version probe; fake trees live under tmp_path.
Controls (method/tdd_method.md Key Principle 9): a known-good fake tree is found (zero); an empty tree raises (known-bad)."""
import os
import pathlib
import shutil
import subprocess
import sys
import textwrap

import pytest

from build_parts import common

EXE = "freecadcmd.exe"
D_INSTALL = pathlib.Path("D:/Program Files (x86)/bin/freecadcmd.exe")


def _touch(p):
    p = pathlib.Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b"MZ")
    return p


def _ver(table):
    """Fake version probe: maps a path (str, normalised) to a version tuple; unknown paths read as None."""
    norm = {os.path.normcase(os.path.normpath(str(k))): v for k, v in table.items()}
    return lambda path: norm.get(os.path.normcase(os.path.normpath(str(path))))


def _find(roots, local, version=(1, 1, 4), env=None, which=None, table=None):
    env = {"LOCALAPPDATA": str(local)} if env is None else env
    vo = _ver(table) if table is not None else (lambda p: version)
    return common.freecadcmd_path(env=env, which=which or (lambda n: None), roots=[str(r) for r in roots], version_of=vo)


@pytest.fixture
def tree(tmp_path, monkeypatch):
    _isolate_candidates(tmp_path, monkeypatch)
    root = tmp_path / "drive"
    local = tmp_path / "local"
    root.mkdir()
    local.mkdir()
    return root, local


def _isolate_candidates(tmp_path, monkeypatch):
    """The fixed candidates (common._FC_CANDIDATES) expand %LOCALAPPDATA% of the real machine at import, so a real install there (FreeCAD 1.1 under
    LOCALAPPDATA/Programs since 2026-12) answered every fake-tree test. Point them under tmp_path, same layout, absent."""
    fake = [str(tmp_path / "cand" / c.replace(":", "").lstrip("/\\")) for c in common._FC_CANDIDATES]
    monkeypatch.setattr(common, "_FC_CANDIDATES", fake)


def _same(a, b):
    return os.path.normcase(os.path.normpath(str(a))) == os.path.normcase(os.path.normpath(str(b)))


# ------------------------------------------------------------------ F1
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F1_env_variable_wins(tree, tmp_path):
    root, local = tree
    envexe = _touch(tmp_path / "custom" / "fc.exe")
    other = _touch(root / "Program Files" / "FreeCAD 1.1" / "bin" / EXE)
    got = _find([root], local, env={"FREECADCMD": str(envexe), "LOCALAPPDATA": str(local)},
                which=lambda n: str(other))
    assert _same(got, envexe)


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F1_env_variable_missing_file_falls_through(tree, tmp_path):
    root, local = tree
    good = _touch(root / "Program Files" / "FreeCAD 1.1" / "bin" / EXE)
    got = _find([root], local, env={"FREECADCMD": str(tmp_path / "nope.exe"), "LOCALAPPDATA": str(local)})
    assert _same(got, good)


# ------------------------------------------------------------------ F2
@pytest.mark.discriminator
@pytest.mark.green_at_8
@pytest.mark.parametrize("name", ["freecadcmd", "FreeCADCmd"])
def test_F2_which_lookup(tree, tmp_path, name):
    root, local = tree
    onpath = _touch(tmp_path / "pathdir" / "x.exe")
    drive = _touch(root / "Program Files" / "FreeCAD 1.1" / "bin" / EXE)
    got = _find([root], local, which=lambda n: str(onpath) if n == name else None)
    assert _same(got, onpath)
    assert not _same(got, drive)


# ------------------------------------------------------------------ F3 layouts
LAYOUTS = {
    "program_files_versioned": lambda root, local: root / "Program Files" / "FreeCAD 1.1" / "bin" / EXE,
    "program_files_x86_versioned": lambda root, local: root / "Program Files (x86)" / "FreeCAD 1.0" / "bin" / EXE,
    "flat": lambda root, local: root / "Program Files (x86)" / "bin" / EXE,
    "flat_pf": lambda root, local: root / "Program Files" / "bin" / EXE,
    "localappdata_programs": lambda root, local: local / "Programs" / "FreeCAD 1.1" / "bin" / EXE,
    "winget_packages": lambda root, local: local / "Microsoft" / "WinGet" / "Packages" / "FreeCAD.FreeCAD_Microsoft.Winget.Source_8wekyb3d8bbwe" / "FreeCAD 1.1" / "bin" / EXE,
    "winget_links": lambda root, local: local / "Microsoft" / "WinGet" / "Links" / EXE,
}


@pytest.mark.discriminator
@pytest.mark.green_at_8
@pytest.mark.parametrize("layout", sorted(LAYOUTS))
def test_F3_layout_found(tree, layout):
    root, local = tree
    exe = _touch(LAYOUTS[layout](root, local))
    got = _find([root], local)
    assert _same(got, exe)


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F3_every_root_scanned(tmp_path, monkeypatch):
    _isolate_candidates(tmp_path, monkeypatch)
    r1, r2, local = tmp_path / "c", tmp_path / "d", tmp_path / "local"
    for p in (r1, r2, local):
        p.mkdir()
    exe = _touch(r2 / "Program Files (x86)" / "bin" / EXE)
    got = _find([r1, r2], local)
    assert _same(got, exe)


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F3_old_candidates_stay():
    assert any("Program Files/FreeCAD 1.1" in c for c in common._FC_CANDIDATES)
    assert any("Programs/FreeCAD 1.1" in c for c in common._FC_CANDIDATES)


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F3_scan_is_read_only(tree):
    root, local = tree
    _touch(LAYOUTS["flat"](root, local))
    before = sorted(str(p) for p in root.rglob("*"))
    _find([root], local)
    assert sorted(str(p) for p in root.rglob("*")) == before


# ------------------------------------------------------------------ F4 versions
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F4_newest_first(tree):
    root, local = tree
    a = _touch(root / "Program Files" / "FreeCAD 1.0" / "bin" / EXE)
    b = _touch(root / "Program Files" / "FreeCAD 1.1" / "bin" / EXE)
    c = _touch(root / "Program Files (x86)" / "FreeCAD 1.2" / "bin" / EXE)
    got = _find([root], local, table={a: (1, 0, 2), b: (1, 1, 4), c: (1, 2, 0)})
    assert _same(got, c)


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F4_any_1x_accepted(tree):
    root, local = tree
    a = _touch(root / "Program Files" / "FreeCAD 1.0" / "bin" / EXE)
    assert _same(_find([root], local, table={a: (1, 0, 0)}), a)


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F4_0x_rejected_and_named(tree):
    root, local = tree
    old = _touch(root / "Program Files" / "FreeCAD 0.21" / "bin" / EXE)
    with pytest.raises(common.FreeCADNotFound) as ei:
        _find([root], local, table={old: (0, 21, 2)})
    msg = str(ei.value)
    assert "0.21" in msg and "FreeCAD 0.21" in msg


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F4_0x_skipped_when_1x_present(tree):
    root, local = tree
    old = _touch(root / "Program Files" / "FreeCAD 0.21" / "bin" / EXE)
    new = _touch(root / "Program Files (x86)" / "FreeCAD 1.1" / "bin" / EXE)
    assert _same(_find([root], local, table={old: (0, 21, 2), new: (1, 1, 4)}), new)


# ------------------------------------------------------------------ F5 miss
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F5_empty_tree_raises_with_search_list(tree):
    root, local = tree
    with pytest.raises(common.FreeCADNotFound) as ei:
        _find([root], local)
    msg = str(ei.value)
    assert isinstance(ei.value, RuntimeError)
    for needle in ("FREECADCMD", "freecadcmd", "FreeCADCmd", "Program Files*", "FreeCAD*", "bin", "Programs",
                   "WinGet", "Packages", "Links", str(root).replace("\\", "/")):
        assert needle in msg.replace("\\", "/"), needle
    for c in common._FC_CANDIDATES:
        assert c.replace("\\", "/") in msg.replace("\\", "/")


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F5_never_returns_none(tree):
    root, local = tree
    try:
        r = _find([root], local)
    except common.FreeCADNotFound:
        return
    assert r is not None


# ------------------------------------------------------------------ F6 machine-specific
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F6_this_machine_finds_D_install(monkeypatch):
    if not D_INSTALL.exists():
        pytest.skip(f"machine-specific row: {D_INSTALL} is absent")
    monkeypatch.delenv("FREECADCMD", raising=False)
    stripped = os.pathsep.join(p for p in os.environ.get("PATH", "").split(os.pathsep) if "freecad" not in p.lower())
    monkeypatch.setenv("PATH", stripped)
    got = common.freecadcmd_path()
    assert _same(got, D_INSTALL)


# ------------------------------------------------------------------ F7 preflight_check
@pytest.fixture(scope="module")
def fcstd(tmp_path_factory):
    """A Body with one Pad, 10 x 10 x 10, built by a freecadcmd script found through the finder."""
    try:
        exe = common.freecadcmd_path()
    except Exception as e:  # noqa: BLE001
        pytest.skip(f"no FreeCAD: {e}")
    d = tmp_path_factory.mktemp("pf")
    out = d / "cube.FCStd"
    script = d / "mk.py"
    script.write_text(textwrap.dedent(f"""
        import FreeCAD as App, Part, Sketcher
        doc = App.newDocument("cube")
        body = doc.addObject("PartDesign::Body", "Body")
        sk = body.newObject("Sketcher::SketchObject", "Sketch")
        sk.AttachmentSupport = (doc.getObject("XY_Plane"), [""])
        sk.MapMode = "FlatFace"
        pts = [App.Vector(0,0,0), App.Vector(10,0,0), App.Vector(10,10,0), App.Vector(0,10,0)]
        for i in range(4):
            sk.addGeometry(Part.LineSegment(pts[i], pts[(i+1)%4]))
        for i in range(4):
            sk.addConstraint(Sketcher.Constraint("Coincident", i, 2, (i+1)%4, 1))
        doc.recompute()
        pad = body.newObject("PartDesign::Pad", "Pad")
        pad.Profile = sk
        pad.Length = 10
        doc.recompute()
        doc.saveAs(r"{out.as_posix()}")
        print("MKFC_OK", body.Shape.Volume)
    """), encoding="utf-8")
    env = dict(os.environ, TMP=str(d), TEMP=str(d), PYTHONDONTWRITEBYTECODE="1")
    r = subprocess.run([exe, str(script)], capture_output=True, text=True, timeout=180, env=env)
    if "MKFC_OK" not in (r.stdout + r.stderr) or not out.exists():
        pytest.fail("FCStd build failed: " + (r.stdout + r.stderr)[-800:])
    return out


def _run_preflight(exe, fcstd_path, **kw):
    """Run preflight_check inside freecadcmd; returns the JSON line the child prints."""
    import json
    d = pathlib.Path(fcstd_path).parent
    script = d / f"pf_{abs(hash(json.dumps(kw, default=str)))}.py"
    script.write_text(textwrap.dedent(f"""
        import json, sys
        sys.path.insert(0, r"{common.ROOT.as_posix()}")
        from build_parts import common
        kw = json.loads({json.dumps(json.dumps(kw))})
        if kw.get("expected_bbox") is not None:
            kw["expected_bbox"] = tuple(kw["expected_bbox"])
        for k in ("expected_com", "expected_min"):
            if kw.get(k) is not None:
                kw[k] = tuple(kw[k])
        box = kw.pop("shape_box", None)
        if box is not None:
            import FreeCAD as App, Part
            kw["expected_shape"] = Part.makeBox(box[3], box[4], box[5], App.Vector(box[0], box[1], box[2]))
        try:
            rep = common.preflight_check(r"{pathlib.Path(fcstd_path).as_posix()}", **kw)
            print("PFRES " + json.dumps({{"raised": False, "report": rep}}))
        except common.PreflightDivergence as e:
            print("PFRES " + json.dumps({{"raised": True, "report": e.report}}))
    """), encoding="utf-8")
    env = dict(os.environ, TMP=str(d), TEMP=str(d), PYTHONDONTWRITEBYTECODE="1")
    r = subprocess.run([exe, str(script)], capture_output=True, text=True, timeout=180, env=env)
    out = r.stdout + r.stderr
    line = [ln for ln in out.splitlines() if ln.startswith("PFRES ")]
    assert line, out[-800:]
    return json.loads(line[-1][6:])


@pytest.fixture(scope="module")
def fc_exe():
    try:
        return common.freecadcmd_path()
    except Exception as e:  # noqa: BLE001
        pytest.skip(f"no FreeCAD: {e}")


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F7_match_passes_zero_control(fcstd, fc_exe):
    res = _run_preflight(fc_exe, fcstd, expected_volume=1000.0, expected_features=["Pad"], expected_bbox=(10, 10, 10))
    assert res["raised"] is False
    assert res["report"]["status"] == "match" and res["report"]["divergences"] == []
    assert "mtime" in res["report"]


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F7_no_expectations_matches(fcstd, fc_exe):
    res = _run_preflight(fc_exe, fcstd)
    assert res["raised"] is False and res["report"]["status"] == "match"


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F7_volume_one_percent_off_raises_known_bad(fcstd, fc_exe):
    res = _run_preflight(fc_exe, fcstd, expected_volume=1010.0)
    assert res["raised"] is True
    assert res["report"]["status"] == "diverged"
    assert any("volume" in str(d).lower() for d in res["report"]["divergences"])


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F7_missing_feature_raises(fcstd, fc_exe):
    res = _run_preflight(fc_exe, fcstd, expected_features=["Pad", "Pocket"])
    assert res["raised"] is True
    assert any("Pocket" in str(d) for d in res["report"]["divergences"])


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F7_bbox_off_raises(fcstd, fc_exe):
    res = _run_preflight(fc_exe, fcstd, expected_bbox=(10, 10, 11))
    assert res["raised"] is True
    assert any("bbox" in str(d).lower() for d in res["report"]["divergences"])


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F7_read_only(fcstd, fc_exe, tmp_path):
    copy = tmp_path / "copy.FCStd"
    shutil.copy2(fcstd, copy)
    before = (copy.stat().st_mtime_ns, copy.read_bytes())
    _run_preflight(fc_exe, copy, expected_volume=1000.0)
    _run_preflight(fc_exe, copy, expected_volume=2000.0)
    after = (copy.stat().st_mtime_ns, copy.read_bytes())
    assert before == after


# ---- Step 8.75.8c: tolerances 1e-5 volume / 1e-3 mm extent, exact feature names, centre of mass, bbox minimum, symmetric difference
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F7_volume_5e5_off_raises(fcstd, fc_exe):
    res = _run_preflight(fc_exe, fcstd, expected_volume=1000.05)
    assert res["raised"] is True and any("volume" in str(d) for d in res["report"]["divergences"])


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F7_bbox_extent_is_absolute_1e3_mm(fcstd, fc_exe):
    assert _run_preflight(fc_exe, fcstd, expected_bbox=(10, 10, 10.0004))["raised"] is False
    res = _run_preflight(fc_exe, fcstd, expected_bbox=(10, 10, 10.002))
    assert res["raised"] is True and any("bbox Z extent" in str(d) for d in res["report"]["divergences"])


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F7_feature_name_prefix_is_not_a_match(fcstd, fc_exe):
    res = _run_preflight(fc_exe, fcstd, expected_features=["Pa"])
    assert res["raised"] is True and any("feature Pa missing" in str(d) for d in res["report"]["divergences"])
    assert _run_preflight(fc_exe, fcstd, expected_features=["Pad"])["raised"] is False


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F7_reference_shape_zero_control_reads_xor_zero(fcstd, fc_exe):
    res = _run_preflight(fc_exe, fcstd, shape_box=[0, 0, 0, 10, 10, 10], expected_features=["Pad"])
    assert res["raised"] is False and res["report"]["xor_ratio"] < 1e-12


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F7_equal_volume_shifted_reference_fires_xor_com_and_min(fcstd, fc_exe):
    res = _run_preflight(fc_exe, fcstd, shape_box=[0.5, 0, 0, 10, 10, 10])
    ds = " | ".join(str(d) for d in res["report"]["divergences"])
    assert res["raised"] is True and "xor" in ds and "centre of mass" in ds and "bbox minimum" in ds, ds


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_F7_expected_com_and_min_alone(fcstd, fc_exe):
    assert _run_preflight(fc_exe, fcstd, expected_com=[5, 5, 5], expected_min=[0, 0, 0])["raised"] is False
    ds = " | ".join(str(d) for d in _run_preflight(fc_exe, fcstd, expected_com=[5, 5, 5.01])["report"]["divergences"])
    assert "centre of mass" in ds
    ds = " | ".join(str(d) for d in _run_preflight(fc_exe, fcstd, expected_min=[0, 0, 0.01])["report"]["divergences"])
    assert "bbox minimum" in ds

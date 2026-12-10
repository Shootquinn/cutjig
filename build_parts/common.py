"""Shared foundation: paths, YAML loader, params validation, 30-6060 profile builder.

Pure-python functions (no FreeCAD import) are usable from pytest. Functions that need
FreeCAD import it inside the function body.
Success of any FreeCAD run is a sentinel line plus a fresh artifact, never the exit code (A.15).
"""
import math
import os
import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
PARAMS_PATH = ROOT / "params.yaml"
RESULTS_DIR = ROOT / "results"
PARTS_CACHE = ROOT / "parts_cache"
REFERENCE_DIR = ROOT / "reference"

_FC_CANDIDATES = [
    r"C:/Program Files/FreeCAD 1.1/bin/freecadcmd.exe",  # gameplan path
    os.path.expandvars(r"%LOCALAPPDATA%/Programs/FreeCAD 1.1/bin/freecadcmd.exe"),
]
_FC_EXE_NAMES = ("freecadcmd.exe", "FreeCADCmd.exe")
_FC_ROOT_PATTERNS = [  # relative to a drive root
    "Program Files*/FreeCAD*/bin/{exe}",
    "Program Files*/bin/{exe}",  # flat NSIS layout
]
_FC_LOCAL_PATTERNS = [  # relative to %LOCALAPPDATA%
    "Programs/FreeCAD*/bin/{exe}",
    "Microsoft/WinGet/Packages/*FreeCAD*/**/bin/{exe}",
    "Microsoft/WinGet/Links/{exe}",
]


class FreeCADNotFound(RuntimeError):
    """No usable FreeCAD 1.x freecadcmd was found; the message lists everything searched."""


class PreflightDivergence(RuntimeError):
    """The FCStd disagrees with params (LLM-PLM 5.2.1 step 5: the FCStd wins). .report holds the preflight report."""

    def __init__(self, report):
        self.report = report
        super().__init__("preflight divergence: " + "; ".join(str(d) for d in report.get("divergences", [])))


def _drive_roots():
    import string
    return [f"{c}:/" for c in string.ascii_uppercase[2:] if os.path.exists(f"{c}:/")]


def _probe_version(path):
    """Run `<path> --version`; returns (major, minor, patch) or None."""
    import subprocess
    try:
        r = subprocess.run([str(path), "--version"], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    m = re.search(r"FreeCAD\s+(\d+)\.(\d+)(?:\.(\d+))?", (r.stdout or "") + (r.stderr or ""))
    return tuple(int(x or 0) for x in m.groups()) if m else None


def _vkey(v):
    return tuple(v) if isinstance(v, (tuple, list)) else tuple(int(x) for x in re.findall(r"\d+", str(v)))


def freecadcmd_path(env=None, which=None, roots=None, version_of=None):
    """Locate freecadcmd (FreeCAD 1.x). Order: FREECADCMD env var, PATH lookup, drive scan (newest version first).
    env: mapping (default os.environ); which: callable name -> path|None (default shutil.which);
    roots: drive-root folders to scan (default every existing drive letter); version_of: callable path -> version tuple|None.
    Raises FreeCADNotFound listing every folder and pattern searched; never returns None."""
    import glob
    import shutil
    env = os.environ if env is None else env
    which = which or shutil.which
    version_of = version_of or _probe_version
    roots = _drive_roots() if roots is None else list(roots)
    local = env.get("LOCALAPPDATA") or ""
    searched, rejected, seen, found = [], [], set(), []

    def consider(path, origin):
        key = os.path.normcase(os.path.normpath(str(path)))
        if key in seen:
            return
        seen.add(key)
        ver = version_of(path)
        if ver is None:
            rejected.append(f"{path} ({origin}): version unreadable")
        elif _vkey(ver)[0] < 1:
            rejected.append(f"{path} ({origin}): FreeCAD {'.'.join(str(x) for x in _vkey(ver))} rejected, need 1.x")
        else:
            found.append((_vkey(ver), str(path), origin))

    searched.append("env FREECADCMD")
    ev = env.get("FREECADCMD")
    if ev and os.path.isfile(ev):
        consider(ev, "FREECADCMD")
        if found:
            return found[0][1]
    searched.append("PATH lookup: freecadcmd, FreeCADCmd")
    for name in ("freecadcmd", "FreeCADCmd"):
        w = which(name)
        if w and os.path.isfile(w):
            consider(w, "PATH")
            if found:
                return found[0][1]
    for c in _FC_CANDIDATES:
        searched.append(c)
        if os.path.isfile(c):
            consider(c, "candidate")
    for root in roots:
        for pat in _FC_ROOT_PATTERNS:
            for exe in _FC_EXE_NAMES:
                full = os.path.join(str(root), pat.format(exe=exe)).replace("\\", "/")
                if exe == _FC_EXE_NAMES[0]:
                    searched.append(full)
                for hit in glob.glob(full, recursive=True):
                    consider(hit, "drive scan")
    if local:
        for pat in _FC_LOCAL_PATTERNS:
            for exe in _FC_EXE_NAMES:
                full = os.path.join(local, pat.format(exe=exe)).replace("\\", "/")
                if exe == _FC_EXE_NAMES[0]:
                    searched.append(full)
                for hit in glob.glob(full, recursive=True):
                    consider(hit, "LOCALAPPDATA scan")
    else:
        searched.append("%LOCALAPPDATA% unset: Programs, Microsoft/WinGet/Packages, Microsoft/WinGet/Links skipped")
    if not found:
        msg = ["FreeCAD 1.x freecadcmd not found. Searched (names tried: " + ", ".join(_FC_EXE_NAMES) + "):"]
        msg += ["  " + s for s in searched]
        msg.append("Drive roots scanned: " + (", ".join(str(r).replace("\\", "/") for r in roots) or "none"))
        if rejected:
            msg.append("Rejected:")
            msg += ["  " + r for r in rejected]
        raise FreeCADNotFound("\n".join(msg))
    found.sort(key=lambda t: t[0], reverse=True)
    return found[0][1]


def _baked(shape):
    """Copy of a shape with its Placement folded into the geometry (jig frame)."""
    import FreeCAD as App
    c = shape.copy()
    m = c.Placement.toMatrix()
    c.Placement = App.Placement()
    c.transformShape(m)
    return c.Solids[0] if len(c.Solids) == 1 else c     # a one-solid Compound has no CenterOfMass


def _slice_now(stored, params_lookup):
    """Keys of the stored params slice whose current value differs: {key: (stored, now)}."""
    import json
    out = {}
    for k, v in stored.items():
        try:
            now = json.loads(json.dumps(params_lookup(k)))
        except Exception:  # noqa: BLE001 - key gone or unreadable counts as changed
            now = "<absent>"
        if now != v:
            out[k] = (v, now)
    return out


def preflight_check(fcstd_path, expected_volume=None, expected_features=None, expected_bbox=None,
                    tol_volume=1e-5, tol_bbox=1e-3, body=None, expected_shape=None, expected_com=None, expected_min=None,
                    tol_xor=1e-5, tol_pos=1e-3, params_lookup=None):
    """LLM-PLM 5.2.1 pre-flight diff (Step 8.75.8c). Opens the FCStd read-only (never saves), takes the Tip body (or the named body) and compares
    volume (relative tol_volume, 1e-5), optimalBoundingBox extents (absolute tol_bbox mm), exact feature names (trailing digits stripped),
    and, from expected_shape (the reference solid, jig frame; supplies expected_volume, expected_bbox, expected_com and expected_min when those are None),
    the centre of mass and the bounding-box minimum corner (tol_pos mm each) and the symmetric difference
    (cut(ref, fc) + cut(fc, ref)) / ref.Volume <= tol_xor.
    params_lookup(key) -> current params value: with the Body properties ParamsSlice / ParamsSha256 / RefVolume / RefCog / RefMin written at build time
    the report names the cause: "params changed" (a stored key has another value now), "FCStd edited" (the Body no longer equals the reference it was built from),
    or both (a params edit and an FCStd edit that cancel; refused). A Body without the properties reports params_sha "absent" and no cause.
    Returns {"status", "divergences", "mtime", ...}; raises PreflightDivergence(report) on any divergence. Runs under freecadcmd."""
    import json
    import hashlib
    import FreeCAD as App
    path = str(fcstd_path)
    mtime = os.stat(path).st_mtime
    doc = App.openDocument(path)
    try:
        b = doc.getObject(body) if body else None
        if body and b is None:
            raise PreflightDivergence({"status": "diverged", "mtime": mtime, "divergences": [f"body {body} absent"]})
        if b is None:
            bodies = [o for o in doc.Objects if o.TypeId == "PartDesign::Body"]
            tips = [o for o in bodies if getattr(o, "Tip", None) is not None]
            b = tips[0] if tips else (bodies[0] if bodies else None)
        div = []
        report = {"status": "match", "divergences": div, "mtime": mtime, "body": getattr(b, "Name", None), "params_sha": "absent"}
        if b is None:
            div.append("no PartDesign::Body in document")
        else:
            shape = _baked(b.Shape)
            vol = shape.Volume
            feats = [o for o in b.Group if o.isDerivedFrom("PartDesign::Feature")]
            names = [o.Name for o in feats]
            labels = [o.Label for o in feats]
            bb = shape.optimalBoundingBox(True, False)
            ext = (bb.XLength, bb.YLength, bb.ZLength)
            com = shape.CenterOfMass
            mn = (bb.XMin, bb.YMin, bb.ZMin)
            report.update(volume=vol, features=names, feature_types=[o.TypeId.split("::")[-1] for o in feats], bbox=list(ext), com=[com.x, com.y, com.z], bbox_min=list(mn))
            ref = _baked(expected_shape) if expected_shape is not None else None
            if ref is not None:
                rbb = ref.optimalBoundingBox(True, False)
                if expected_volume is None:
                    expected_volume = ref.Volume
                if expected_bbox is None:
                    expected_bbox = (rbb.XLength, rbb.YLength, rbb.ZLength)
                if expected_com is None:
                    rc = ref.CenterOfMass
                    expected_com = (rc.x, rc.y, rc.z)
                if expected_min is None:
                    expected_min = (rbb.XMin, rbb.YMin, rbb.ZMin)
            shape_div = []
            if expected_volume is not None and abs(vol - expected_volume) > tol_volume * abs(expected_volume):
                shape_div.append(f"volume {vol:.6g} vs expected {expected_volume:.6g} ({(vol - expected_volume) / expected_volume:+.2e}, limit {tol_volume:g})")
            if expected_bbox is not None:
                for ax, h, e in zip("XYZ", ext, expected_bbox):
                    if abs(h - e) > tol_bbox:
                        shape_div.append(f"bbox {ax} extent {h:.6g} vs expected {e:.6g} (limit {tol_bbox:g} mm)")
            if expected_com is not None:
                d = math.dist((com.x, com.y, com.z), tuple(expected_com))
                report["com_offset"] = d
                if d > tol_pos:
                    shape_div.append(f"centre of mass off by {d:.4g} mm (limit {tol_pos:g} mm)")
            if expected_min is not None:
                d = max(abs(h - e) for h, e in zip(mn, expected_min))
                report["min_offset"] = d
                if d > tol_pos:
                    shape_div.append(f"bbox minimum corner off by {d:.4g} mm (limit {tol_pos:g} mm)")
            if ref is not None and ref.Volume > 0:
                c1, c2 = ref.cut(shape).Volume, shape.cut(ref).Volume
                ratio = (c1 + c2) / ref.Volume
                report["xor_ratio"] = ratio
                if ratio > tol_xor:
                    shape_div.append(f"xor |ref xor FCStd| / |ref| = {ratio:.3e} (ref minus FCStd {c1:.4g} mm3, FCStd minus ref {c2:.4g} mm3, limit {tol_xor:g})")
            if expected_features is not None:
                have = set(names) | set(labels) | {x.rstrip("0123456789") for x in names + labels}
                for want in expected_features:
                    if want not in have:
                        div.append(f"feature {want} missing (have {names})")
                if len(names) != len(expected_features):
                    div.append(f"feature count {len(names)} vs expected {len(expected_features)}")
            # cause: stored build record against the current params and the reference the Body was built from
            props = set(b.PropertiesList)
            if "ParamsSlice" in props and "ParamsSha256" in props:
                slice_txt = b.ParamsSlice
                stored = json.loads(slice_txt)
                ok_sha = hashlib.sha256(slice_txt.encode()).hexdigest() == b.ParamsSha256
                report["params_sha"] = b.ParamsSha256
                if not ok_sha:
                    div.append("ParamsSha256 does not match the stored ParamsSlice (stored record edited)")
                changed = _slice_now(stored, params_lookup) if params_lookup is not None else {}
                edited = False
                if "RefVolume" in props and "RefCog" in props and "RefMin" in props:
                    rc, rm = b.RefCog, b.RefMin
                    edited = (abs(vol - b.RefVolume) > tol_volume * abs(b.RefVolume)
                              or math.dist((com.x, com.y, com.z), (rc.x, rc.y, rc.z)) > tol_pos
                              or max(abs(h - e) for h, e in zip(mn, (rm.x, rm.y, rm.z))) > tol_pos)
                report["params_changed"] = sorted(changed)
                report["fcstd_edited"] = bool(edited or (shape_div and not changed))
                if changed:
                    ks = ", ".join(f"{k} {v[0]} -> {v[1]}" for k, v in sorted(changed.items())[:6])
                    div.append(f"params changed since the FCStd was built ({len(changed)} key(s): {ks})")
                if edited or (shape_div and not changed):
                    div.append("FCStd edited: the Body no longer equals the reference it was built from" + ("; a params change cancels it in the comparison" if changed and not shape_div else ""))
            div.extend(shape_div)
        if div:
            report["status"] = "diverged"
            raise PreflightDivergence(report)
        return report
    finally:
        App.closeDocument(doc.Name)


STATUSES = ("DECLARED", "ASSUMED", "VERIFIED", "DERIVED")
HAND = "right"  # thread hand is a constant, not a params field (T1a)
_PRINTER_KEY = re.compile(r"^(printer|bed|nozzle|material|filament|bed_size)$", re.I)


# ---------------------------------------------------------------- params access
def load_params(path=None):
    with open(path or PARAMS_PATH, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data or {}


def is_leaf(node):
    return isinstance(node, dict) and "value" in node


def iter_leaves(params, prefix=""):
    for k, v in params.items():
        key = f"{prefix}{k}"
        if is_leaf(v):
            yield key, v
        elif isinstance(v, dict):
            yield from iter_leaves(v, key + ".")


def leaf(params, key):
    node = params
    for part in key.split("."):
        if not isinstance(node, dict) or part not in node:
            raise KeyError(key)
        node = node[part]
    if not is_leaf(node):
        raise KeyError(f"{key} is not a leaf")
    return node


def get(params, key):
    return leaf(params, key)["value"]


def set_value(params, key, value):
    leaf(params, key)["value"] = value


def status_counts(params):
    c = {s: 0 for s in STATUSES}
    n = 0
    for _, lf in iter_leaves(params):
        n += 1
        if lf.get("status") in c:
            c[lf["status"]] += 1
    c["total"] = n
    return c


# ---------------------------------------------------------------- rules
REQUIRED_KEYS = [
    "iris.throat_open_diameter", "iris.throat_open_radius", "core.diameter_nominal", "core.diameters", "core.tol",
    "core.length_capture", "core.length_install", "core.length_optional",
    "upper.travel_max", "jig.height_target", "loads.torque_design", "loads.axial_design",
    "drill.tube_od", "drill.tube_id", "drill.r_face", "drill.kerf_standoff", "collets.count", "collets.spacing",
    "collets.envelope_min", "collets.envelope_max", "collets.min_throat_slack", "collet.c_i", "collet.min_wall", "thread.major", "thread.pitch",
    "chain.t_c", "chain.t_h", "chain.t_b", "fit.c_r", "fit.g_a", "fit.seat_clearance",
    "stop.collar_top_z", "stop.height_z", "stop.g_stop", "profile.width", "profile.height", "stock.on_hand", "frame.members",
]
CLEARANCE_KEYS = ["fit.c_r", "fit.g_a", "fit.seat_clearance", "collet.c_i"]
ICD_FIELDS = [
    "icd.datum_a", "icd.datum_b", "icd.datum_c", "icd.mounting_pattern", "icd.coaxiality_budget",
    "icd.keepout_radius", "icd.stop_height", "icd.stop_rating", "icd.footprint_x",
    "icd.footprint_y", "icd.tipover_statement", "icd.cable_exit",
    "icd.floor_above_datum_a", "icd.coaxiality_chain", "icd.core_lead_in_capture", "icd.core_lead_in_centring",
    "icd.core_lead_in_bore", "icd.column_foot_moment", "icd.torque_reaction", "icd.mass_target",
    "stop.collar_top_z", "stop.height_range", "stop.start_z", "upper.park_z", "upper.park_lock",
    "upper.manual_raise", "upper.raise_fuse", "upper.metal_stop", "hoist.anchor_member", "strap.rating",
    "strap.handle_radial", "column.spacing", "rest.height_positions", "rest.roller_count",
    "rest.centre_repeatability", "rest.release_tower", "rest.cam_lug_radius", "core.min_exposed",
]


def throat_diameter(params):
    """Open throat diameter, always 2 x the DECLARED radius (the diameter leaf is derived)."""
    return 2.0 * get(params, "iris.throat_open_radius")


def bore_free(params, d):
    """bore_free(d) = d + tau + c_i (tau = core tolerance)."""
    return d + get(params, "core.tol") + get(params, "collet.c_i")


def _find_printer_keys(node, path=""):
    out = []
    if isinstance(node, dict):
        for k, v in node.items():
            if _PRINTER_KEY.match(str(k)):
                out.append(f"printer key {path}{k}")
            out += _find_printer_keys(v, f"{path}{k}.")
    return out


def validate_params(params):
    """Return a list of error strings; empty list means accepted."""
    errs = []
    for k in REQUIRED_KEYS:
        try:
            leaf(params, k)
        except KeyError:
            errs.append(f"missing key {k}")
    if errs:
        return errs
    errs += _find_printer_keys(params)
    for k in CLEARANCE_KEYS:
        if get(params, k) < 0:
            errs.append(f"negative clearance {k} = {get(params, k)}")
    fam = get(params, "core.diameters")  # single source for the collet family
    if abs(get(params, "iris.throat_open_diameter") - throat_diameter(params)) > 1e-6:
        errs.append("iris.throat_open_diameter is not 2 x iris.throat_open_radius")
    if len(fam) != get(params, "collets.count"):
        errs.append("collets.count does not match len(core.diameters)")
    if any(abs((b - a) - get(params, "collets.spacing")) > 1e-9 for a, b in zip(fam, fam[1:])):
        errs.append("core.diameters not at collets.spacing")
    cap = throat_diameter(params) - get(params, "core.tol") - get(params, "collets.min_throat_slack")
    if get(params, "collets.envelope_max") > cap + 1e-9:
        errs.append(f"generator envelope_max {get(params, 'collets.envelope_max')} exceeds throat cap {cap:.3f}")
    lo, hi = get(params, "collets.envelope_min"), get(params, "collets.envelope_max")
    for d in fam:
        if not lo <= d <= hi:
            errs.append(f"family diameter {d} outside generator envelope [{lo}, {hi}]")
    if fam:
        need = bore_free(params, max(fam)) + 2 * (get(params, "chain.t_c") + get(params, "chain.t_h") + get(params, "chain.t_b"))
        if get(params, "thread.major") < need:
            errs.append(f"thread major {get(params, 'thread.major')} < largest collet bore plus walls {need:.3f}")
    if not (get(params, "core.length_capture") <= get(params, "core.length_install") <= get(params, "core.length_optional")):
        errs.append("core lengths not ordered capture <= install <= optional")
    if get(params, "upper.travel_max") <= 0:
        errs.append("upper.travel_max must be positive")
    for key, lf in iter_leaves(params):
        if lf.get("status") not in STATUSES:
            errs.append(f"{key}: bad status {lf.get('status')!r}")
    return errs


def check_throat_rule(params):
    """P8: core diameter + tolerance < open throat, for every family diameter."""
    throat = throat_diameter(params)
    tol = get(params, "core.tol")
    errs = []
    diameters = list(get(params, "core.diameters"))
    for d in sorted(set(diameters)):
        if d + tol >= throat:
            errs.append(f"d {d} + tol {tol} >= throat {throat}")
    return errs


def throat_slack_per_side(params, d):
    """Iris slack per side for a core of diameter d plus tolerance: (throat - d - tol) / 2."""
    return (throat_diameter(params) - d - get(params, "core.tol")) / 2.0


def check_envelope_request(params, d):
    """Collet generator refuses a diameter above throat - tol - slack (decision 7)."""
    cap = throat_diameter(params) - get(params, "core.tol") - get(params, "collets.min_throat_slack")
    if d > cap + 1e-9:
        return [f"requested {d} exceeds envelope cap {cap:.3f}: change `iris.throat_open_radius`"]
    return []


def check_icd(params):
    """P6: every ICD field present and non-empty."""
    errs = []
    try:
        if get(params, "icd.keepout_radius") < get(params, "drill.r_face") - 1e-9:
            errs.append("icd.keepout_radius below drill.r_face")
    except KeyError:
        pass
    for k in ICD_FIELDS:
        try:
            v = get(params, k)
        except KeyError:
            errs.append(f"missing {k}")
            continue
        if v is None or (isinstance(v, str) and not v.strip()) or v == []:
            errs.append(f"empty {k}")
    return errs


# ---------------------------------------------------------------- 30-6060 profile
# Measured section (8020-30-6060 X 1540.step): a hollow 2 x 2 module of 30 mm cells.
#   material = outer - T-slot cavities - void - cell bores - corner holes
#   void     = inner square (outer wall thickness) - (slot bodies U cell tubes)
# slot body = the slot cavity plus its lining (side lining, 45 degree web); cell tube = square block around each bore.
# All primitives are convex polygons or circles, so the area is an exact scanline integral (pure python)
# and the same primitives build the FreeCAD faces.
_ARC_SEGS = 16


def _rot(pts, deg, cx, cy):
    a = math.radians(deg)
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]


class _ArcPoly(list):
    """Corner-rounded convex polygon. As a list it is the chord polygon (_ARC_SEGS chords per corner) the pure-python scanline area model integrates;
    .edges is the true outline for build_profile: ("L", p0, p1) lines and ("A", p0, pmid, p1) three-point arcs of the R corners (Step 8.75.8c, Loftsman finding 4)."""
    edges = ()


def _corner(cx, cy, r, start, n):
    """Chord points and the three-point arc of the corner arc about (cx, cy), from angle start to start + 90 deg."""
    pt = lambda deg: (cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg)))
    return [pt(start + 90.0 * i / n) for i in range(n + 1)], ("A", pt(start), pt(start + 45.0), pt(start + 90.0))


def _loop(items):
    """Closed edge list from ordered items ("P", pt) (a sharp vertex) or an arc tuple; lines join each end to the next start."""
    last = lambda it: it[1] if it[0] == "P" else it[3]
    edges = []
    for i, it in enumerate(items):
        if it[0] == "A":
            edges.append(it)
        nxt = items[(i + 1) % len(items)]
        a, b = last(it), nxt[1]
        if math.dist(a, b) > 1e-9:
            edges.append(("L", a, b))
    return tuple(edges)


def _rounded_square(half, r, n=_ARC_SEGS):
    pts = _ArcPoly()
    items = []
    for (sx, sy), start in (((1, 1), 0), ((-1, 1), 90), ((-1, -1), 180), ((1, -1), 270)):
        chords, arc = _corner(sx * (half - r), sy * (half - r), r, start, n)
        pts += chords
        items.append(arc)
    pts.edges = _loop(items)
    return pts


def _tube(cx, cy, th, kx, ky, r, n=_ARC_SEGS):
    """Square block of half-size th about (cx, cy); the corner toward (kx, ky) is rounded with radius r."""
    pts = _ArcPoly()
    items = []
    for (sx, sy), start in (((1, 1), 0), ((-1, 1), 90), ((-1, -1), 180), ((1, -1), 270)):
        if (sx, sy) == (kx, ky):
            chords, arc = _corner(cx + sx * (th - r), cy + sy * (th - r), r, start, n)
            pts += chords
            items.append(arc)
        else:
            pts.append((cx + sx * th, cy + sy * th))
            items.append(("P", pts[-1]))
    pts.edges = _loop(items)
    return pts


def profile_primitives(params):
    """Return dict of 2D primitives, section in the XY plane centred on the origin."""
    g = lambda k: get(params, "profile." + k)
    w, h = g("width"), g("height")
    assert abs(w - h) < 1e-9, "profile builder assumes a square 2 x 2 module"
    half_cell = g("slot_pitch") / 2.0
    off = g("slot_offset")
    so = g("slot_opening") / 2.0
    nd, cd = g("slot_neck_depth"), g("slot_cavity_depth")
    cw = g("slot_cavity_width") / 2.0
    vd = g("slot_cavity_vertical_depth")
    ang = math.radians(g("slot_flank_angle"))
    lining, web = g("slot_lining"), g("web_thickness")
    wall = g("wall_thickness")
    yf = half_cell                      # face, local frame: v outward from the cell centre
    v_neck = yf - nd
    v_flank0 = v_neck - vd              # flank starts at the cavity half-width
    v_floor = yf - nd - cd              # slot floor = top of the cell tube
    th = v_floor                        # tube half-size equals floor depth (measured 5.835)
    fh = cw - (v_flank0 - v_floor) / math.tan(ang)   # floor half-width
    dx, dv = math.cos(ang), math.sin(ang)            # flank runs (-dx, -dv) from (cw, v_flank0)
    nx, nv = dv, -dx                                 # outward normal of the flank (+u, down)
    p0u, p0v = cw + web * nx, v_flank0 + web * nv

    def v_at(u):                                      # offset flank line, v at u
        return p0v + (u - p0u) * (dv / dx)

    B = cw + lining
    cav_neck = [(-so, yf + 1.0), (so, yf + 1.0), (so, v_neck), (-so, v_neck)]
    cav_main = [(-cw, v_neck), (cw, v_neck), (cw, v_flank0), (fh, v_floor), (-fh, v_floor), (-cw, v_flank0)]
    body = [(-B, yf), (B, yf), (B, v_at(B)), (th, v_at(th)), (-th, v_at(th)), (-B, v_at(B))]
    prim = {"outer": _rounded_square(w / 2.0, g("outer_corner_radius")),
            "inner": [(-(w / 2 - wall), -(h / 2 - wall)), (w / 2 - wall, -(h / 2 - wall)),
                      (w / 2 - wall, h / 2 - wall), (-(w / 2 - wall), h / 2 - wall)],
            "cavities": [], "bodies": [], "tubes": [], "bores": [], "bore_lobes": [],
            "bore_channels": [], "corner_holes": [], "notches": []}
    tr, nw, nd_ = g("tube_corner_radius"), g("notch_half_width"), g("notch_depth")
    rb = g("centre_bore") / 2.0
    lr, ld, lw = g("bore_lobe_radius"), g("bore_lobe_centre_radius"), g("bore_lobe_channel_width")
    chs = g("corner_hole_size") / 2.0
    chi = g("corner_hole_inset")
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * off, sy * off
            prim["tubes"].append(_tube(cx, cy, th, -sx, -sy, tr))
            for deg in (0, 90, 180, 270):   # V-notch in each of the four tube faces
                prim["notches"].append(_rot([(-nw, th), (nw, th), (0.0, th - nd_)], deg, cx, cy))
            prim["bores"].append((cx, cy, rb))
            for k in range(4):
                a = math.radians(45 + 90 * k)
                prim["bore_lobes"].append((cx + ld * math.cos(a), cy + ld * math.sin(a), lr))
                seg = [(rb * 0.5, -lw / 2), (ld, -lw / 2), (ld, lw / 2), (rb * 0.5, lw / 2)]
                prim["bore_channels"].append(_rot(seg, 45 + 90 * k, cx, cy))
            cc = w / 2 - chi - chs
            hx, hy = sx * cc, sy * cc
            prim["corner_holes"].append([(hx - chs, hy - chs), (hx + chs, hy - chs), (hx + chs, hy + chs), (hx - chs, hy + chs)])
            # the two module-boundary faces of this cell (local +v rotated to the outward direction)
            for deg in ((0 if sy > 0 else 180), (90 if sx < 0 else 270)):
                prim["cavities"].append(_rot(cav_neck, deg, cx, cy))
                prim["cavities"].append(_rot(cav_main, deg, cx, cy))
                prim["bodies"].append(_rot(body, deg, cx, cy))
    return prim


def profile_polygons(params):
    """Back-compatible view: (outer, cavities, bore_radius). Cavities are the 16 polygons of the 8 T-slots."""
    prim = profile_primitives(params)
    return prim["outer"], prim["cavities"], get(params, "profile.centre_bore") / 2.0


def polygon_area(pts):
    return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1]
                   for i in range(len(pts)))) / 2.0


def _poly_interval(pts, y):
    """x-interval of a convex polygon on the line Y = y, or None."""
    xs = []
    n = len(pts)
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        if (y0 <= y < y1) or (y1 <= y < y0):
            xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
    return (min(xs), max(xs)) if len(xs) >= 2 else None


def _circle_interval(c, y):
    cx, cy, r = c
    d = r * r - (y - cy) ** 2
    if d <= 0:
        return None
    s = math.sqrt(d)
    return (cx - s, cx + s)


def _union(iv):
    iv = sorted(tuple(i) for i in iv if i)
    out = []
    for a, b in iv:
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def _subtract(base, cut):
    res = []
    for a, b in base:
        cur = a
        for c, d in cut:
            if d <= cur or c >= b:
                continue
            if c > cur:
                res.append([cur, c])
            cur = max(cur, d)
        if cur < b:
            res.append([cur, b])
    return res


def profile_area_model(params, lines=3000):
    """Section area (mm2) by scanline integration of the primitives (no FreeCAD needed)."""
    P = profile_primitives(params)
    w = get(params, "profile.width")
    total = 0.0
    for i in range(lines):
        y = -w / 2 + w * (i + 0.5) / lines
        outer = _union([_poly_interval(P["outer"], y)])
        inner = _union([_poly_interval(P["inner"], y)])
        solid_in_inner = _union([_poly_interval(q, y) for q in P["bodies"] + P["tubes"]])
        void = _subtract(inner, solid_in_inner)
        holes = _union([_poly_interval(q, y) for q in P["cavities"] + P["corner_holes"] + P["bore_channels"] + P["notches"]]
                       + [_circle_interval(c, y) for c in P["bores"] + P["bore_lobes"]] + void)
        total += sum(b - a for a, b in _subtract(outer, holes))
    return total * (w / lines)


def build_profile(length, params=None):
    """Parametric extrusion of the measured 30-6060 section along +Z. Requires FreeCAD (call inside freecadcmd)."""
    import FreeCAD as App
    import Part

    params = params or load_params()
    P = profile_primitives(params)

    def face(pts):
        if getattr(pts, "edges", ()):                       # R corners as true arcs
            vec = lambda q: App.Vector(q[0], q[1], 0)
            es = [Part.makeLine(vec(e[1]), vec(e[2])) if e[0] == "L" else Part.Arc(vec(e[1]), vec(e[2]), vec(e[3])).toShape() for e in pts.edges]
            return Part.Face(Part.Wire(es))
        v = [App.Vector(x, y, 0) for x, y in pts]
        return Part.Face(Part.makePolygon(v + [v[0]]))

    def disc(c):
        return Part.Face(Part.Wire(Part.makeCircle(c[2], App.Vector(c[0], c[1], 0))))

    def fuse(faces):
        acc = faces[0]
        for f in faces[1:]:
            acc = acc.fuse(f)
        return acc.removeSplitter()

    void = face(P["inner"]).cut(fuse([face(q) for q in P["bodies"] + P["tubes"]]))
    cutters = [face(q) for q in P["cavities"] + P["corner_holes"] + P["bore_channels"] + P["notches"]] + \
              [disc(c) for c in P["bores"] + P["bore_lobes"]]
    f = face(P["outer"]).cut(void).cut(fuse(cutters)).removeSplitter()
    return f.extrude(App.Vector(0, 0, length))

"""Step 12.6.3 geometry definition (pure python, no FreeCAD). The functions live in three lane modules:
te_geo_bevel (bevel, race), te_geo_psru (psru), te_geo_backcap (backcap). Each lane writes
results/topend/geometry_samples_<lane>.json with its own top-level keys ("bevel" from the bevel lane, "psru" from the
psru lane) plus its own entries under the shared "members" key (tooth-surface samples per member for TE-B15, member
names unique across lanes); write_samples() merges them into
results/topend/geometry_samples.json, the file tests/test_topend.py reads. Run: python build_parts/te_geometry.py
"""
import importlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "topend"
LANES = ("bevel", "psru", "backcap")


def _lane(name):
    return importlib.import_module(f"build_parts.te_geo_{name}")


def bevel(p, set=None):
    return _lane("bevel").bevel(p, set) if set is not None else _lane("bevel").bevel(p)


def race(p):
    return _lane("bevel").race(p)


def psru(p):
    return _lane("psru").psru(p)


def backcap(p):
    return _lane("backcap").backcap(p)


def write_samples():
    merged = {}
    for lane in LANES:
        f = OUT / f"geometry_samples_{lane}.json"
        if not f.is_file():
            continue
        part = json.loads(f.read_text())
        members = part.pop("members", {})
        dup = set(members) & set(merged.setdefault("members", {}))
        if dup:
            raise SystemExit(f"member name clash between lanes: {sorted(dup)}")
        merged["members"].update(members)
        clash = set(part) & set(merged)
        if clash:
            raise SystemExit(f"top-level key clash between lanes: {sorted(clash)}")
        merged.update(part)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "geometry_samples.json").write_text(json.dumps(merged, indent=1))
    return sorted(merged)


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    print("geometry_samples.json keys:", write_samples())

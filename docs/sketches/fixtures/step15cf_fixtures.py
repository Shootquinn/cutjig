"""Controls registered at the 1.5 (c) fix pass (research/sean/cr_scratch/step1.5_engineer_redfirst_fixes.md): S2-3-B2
(Loftsman 1.5 (c) FIX 1), the S3 branch Bs (Software Engineer FIX 1 t1 to t3, NOTE 2, FIX 4; Systems Engineer FIX 6, 7)
and the duplicate-key lint over every YAML the harness loads (Software Engineer FIX 3). S6 controls are in
s6_fixtures.py."""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import sketch_common as sc  # noqa: E402
from sketch_loader import Params  # noqa: E402


def _builders():
    import builders
    return builders


# ---------------------------------------------------------------- S2-3 (Loftsman 1.5 (c) FIX 1, Designer FIX 3)

def s2_3_b2():
    """S2-3 B2: heel edge drawn on the gear pitch radius (pinion.r_heel = gear.pitch_diameter / 2, the pre-1.5 (c) heel
    convention), drawn faithfully; the heel pitch point then sits the back-cone offset inboard of the gear pitch radius."""
    return _builders()._s2_ctx(values={"pinion.r_heel": Params().get("gear.pitch_diameter") / 2})


# ---------------------------------------------------------------- S3 branch Bs (fork of the 1.5 (c) fix pass)

def _s3():
    import s3_fixtures
    return s3_fixtures


def _case(sp, cid):
    return next(c for c in sp["load_cases"]["cases"] if c["id"] == cid)


def s3_1_b4():
    """S3-1 B (case-flag lint t1): the stall_down segment text names no tension while s3_1 is set."""
    return _s3().s3_ctx(spec_mut=lambda sp: _case(sp, "stall_down").__setitem__("segment_below_nut", "screw below the nut"))


def s3_1_b5():
    """S3-1 B (case-flag lint t2, Systems Engineer FIX 6): lateral couple_per_screw 1 N (below W / 3) with both flags set on
    static_lateral: loads tension_per_screw negative."""
    return _s3().s3_ctx(spec_mut=lambda sp: sp["load_cases"]["lateral"].__setitem__("couple_per_screw", "1"))


def s3_1_b6():
    """S3-1 B (case-flag lint t3): the stall_up segment text names tension while only s3_2 is set."""
    return _s3().s3_ctx(spec_mut=lambda sp: _case(sp, "stall_up").__setitem__("segment_below_nut", "tension"))


def s3_2_b5():
    """S3-2 B (Software Engineer NOTE 2): s3_checks.S3-2 without cap_key while the stall_up case exists."""
    return _s3().s3_ctx(spec_mut=lambda sp: sp["s3_checks"]["S3-2"].pop("cap_key"))


def s3_3_b19():
    """S3-3 B (Software Engineer FIX 4, Systems Engineer FIX 7): s3_checks.S3-3 without form (the retired cross_record
    reader is not a fallback)."""
    s3 = _s3()
    sp = s3._live_specs()
    sp["s3"]["s3_checks"]["S3-3"].pop("form")
    return s3.s3_ctx(spec=sp["s3"], specs=sp)

"""Explained overlaps of the assembly (Step 8.75.18, Loftsman F-4), shared by tests/test_step8_assembly_overlap.py. A pair of links (sorted link labels) whose common
volume is at or above overlap_rules.TOL is listed here with its expected volume in mm3 and the reason; the test holds it to +-BAND of that volume."""
BAND = 0.005     # +-0.5 % of the expected volume (DECLARED, brief 8.75.18t)

EXPLAINED = {
    # the lift motor sits inside its own keep-out prism (motor_keepout is the motor mounting-face envelope, DN 63 (f)); params liftmotor.rear_keepout 95 (42.3 square prism from the mounting face, test W11), motor_keepout.json `not_a_part`; volume MEASURED at 8.75.18t (start pose)
    ("liftmotor_a", "motor_keepout_a"): (84261.563, "motor body inside its own keep-out envelope"),
    ("liftmotor_b", "motor_keepout_b"): (84261.563, "motor body inside its own keep-out envelope"),
    ("liftmotor_c", "motor_keepout_c"): (84261.563, "motor body inside its own keep-out envelope"),
    # the collet in use (core.diameter_nominal, 100.0) is drawn at its free size inside the holder cone; the clamp closes it onto the cone (ASSEMBLY.md relation holder | collet "K cone contact",
    # params collet.clamped_slit 0.584 and collet.c_i 1.0). Declared and bounded by test_step8_parts W12: results/probes/step8_parts.json collet_100p0 datums.holder_contact overlap_mm3 20754.171,
    # depth_max 0.5 (bound (core.tol + collet.c_i - collet.grip_window_hi) / 2 + 0.05), z 118.1391 to 221.05 inside the cone band. Volume MEASURED 8.75.18c (start pose, assembly probe)
    ("collet_100p0", "holder"): (20754.178, "clamp contact of the free-size collet in the holder cone, W12 holder_contact"),
    # three press pads in the nut pocket wall overlap the PTFE washer rim: params nut.retention "three press pads in the nut pocket wall, contact class P", nut.pad_count 3, nut.pad_arc 10,
    # nut.pad_height 0.8, parts_cache/step8/wingnut.json record pad_interference_r 0.1 (radial). 3 x 0.4425 mm3 MEASURED 8.75.18c; the designed 2.40 in params nut.pad_overlap_min/max (2.0 to 2.45)
    # is not reached: each pad is a flat-faced box on a round washer rim (sagitta 0.145 over the 10 mm arc against the 0.1 interference), so the built overlap is 1.327. DN 63 (y) 2 (Sean 2026-12-11): the pads stay as printed and nut.pad_overlap_min / max are 1.3 / 1.36; test_AO5 reads them.
    ("washer", "wingnut"): (1.327, "three press pads in the nut pocket wall on the washer rim (nut.retention, pad_interference_r 0.1)"),
}

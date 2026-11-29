"""Step 12.1a fit numbers: H9-H11 at i 5 (Motor Designer formulas, R4 basis B), H6 rod, H7 cap, z-stack shift."""
import json, math
i, g, eta = 5.0, 1.0, 0.90
Th23, Ir23, Th17 = 1.9, 3.0, 0.59
der = 0.7
po23_flat = 1.33           # MD derated pull-out, flat band
po17 = 0.41
kt23 = Th23 / (math.sqrt(2) * Ir23)
o = {}
o["H9"] = dict(drill_rpm=30.0, motor_rpm=30.0 * i * g, step_hz=30.0 * i * g / 60 * 1600, gearbox=g)
# R4 basis B, MD section 5 cap (dynamic: derated pull-out at drill = 10)
I_md = (10 / (3 * i * eta)) / (der * kt23)
hold_md = 3 * i * g * kt23 * I_md            # T12a-17 formula, holding torque at capped current, no eta
# cap on holding torque (T12a-17 formula 3 T23 i g <= 10)
T23_cap = 10 / (3 * i * g)
I_hold = T23_cap / kt23
cut_usable_hold = 3 * i * g * eta * der * T23_cap * 0.5
cut_usable_md = 5.0
o["H11"] = dict(uncapped_hold=3 * Th23 * i * g, uncapped_pullout=3 * po23_flat * i * g, kt23=kt23,
                I_cap_MD=I_md, drill_hold_at_MD_cap=hold_md, drill_hold_at_MD_cap_eta=hold_md * eta,
                I_cap_hold=I_hold, T23_cap_hold=T23_cap, usable_cut_at_hold_cap=cut_usable_hold,
                per_motor_running_at_5Nm=5 / (3 * i * eta), frac_MDcap=(5 / (3 * i * eta)) / (der * kt23 * I_md))
o["H10"] = dict(rod_hold=3 * Th17 * i * eta, rod_run=3 * po17 * i * eta, out_hold=3 * Th17 * i * eta * 2.25,
                out_run=3 * po17 * i * eta * 2.25, rod_T_T12a12=3 * Th17 * i,
                lost_step_bevel_deg=1.8 / i, lost_step_out_deg=1.8 / (2.25 * i), slip4_bevel=4 * 1.8 / i)
# rod (T12a-12)
T = 3 * Th17 * i * 1000.0   # N mm
sy = {"4140 pre-hardened": 655.0, "1045 cold drawn": 530.0, "S235": 235.0}
rod = {}
for k, s in sy.items():
    ta = 0.577 * s / 2
    rod[k] = dict(sigma_y=s, tau_allow=ta, d_min=(16 * T / (math.pi * ta)) ** (1 / 3))
d = 8.0
rod["chosen"] = dict(d=d, tau=16 * T / (math.pi * d ** 3), sf_4140=0.577 * 655 / (16 * T / (math.pi * d ** 3)),
                     control_d4_tau=16 * T / (math.pi * 4 ** 3))
o["H6_rod"] = rod
# z stack: ring relative to the drill
drill_len, ring_pos, ring_t = 800.0, 130.0, 12.0
zF0_above_tip = drill_len + 6.35       # brim underside on the tube top end
ring_top_above_tip_new = zF0_above_tip - 94.0
ring_top_above_tip_s2 = ring_pos + ring_t
o["zstack"] = dict(ring_top_above_tip_s2=ring_top_above_tip_s2, ring_top_above_tip_new=ring_top_above_tip_new,
                   delta=ring_top_above_tip_new - ring_top_above_tip_s2,
                   position_above_tip_new=ring_top_above_tip_new - ring_t)
tip_park_zS = 1019.84
ring_top_park = tip_park_zS + ring_top_above_tip_new
o["zstack"].update(ring_top_park_zS=ring_top_park, iris_pinion_top_park=ring_top_park + 78.86 + 94,
                   tie_top_park=1285 + o["zstack"]["delta"] + 107.75,
                   screw_len_new=900 + 107.75)
# cap
o["H7"] = dict(od=220 + 2 * 8, len=99.7 + 2 * 12 + 2 * 2, od_margin=236 - 220, len_margin=99.7 + 28 - 99.7)
json.dump(o, open("numbers.json", "w"), indent=1)
print(json.dumps(o, indent=1))
print("SENTINEL numbers done")

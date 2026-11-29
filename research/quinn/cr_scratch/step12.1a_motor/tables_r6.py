"""Step 12.1a Motor Designer re-check at R6/R7: bevel i 6 (REC), alternates 3 and 8. g = 1.
Pull-out with driver current cap: same phasor model as pullout.py, current clipped at I_cap."""
import json, sys, math
from pullout import MOTORS, NR, MOD
DER = 0.7; ETA = 0.90; N = 30; MS = 1600; TCORE = 10.0; VS = 48
def po(m, rpm, Icap):
    p = MOTORS[m]; w = rpm*2*math.pi/60; we = NR*w
    kt = p["Th"]/(math.sqrt(2)*p["Ir"]); E = kt*w; V = MOD*VS
    Z2 = p["R"]**2 + (we*p["L"])**2
    disc = (p["R"]*E)**2 - Z2*(E*E - V*V)
    if disc < 0: return 0.0
    I = (-p["R"]*E + math.sqrt(disc))/Z2
    return kt*max(0.0, min(I, Icap))
def knee(m, Icap):
    r = 0
    while po(m, r+1, Icap) >= 0.999*po(m, 0, Icap): r += 1
    return r
K23 = 1.9/(math.sqrt(2)*3.0); K17 = 0.59/(math.sqrt(2)*2.0)
I23F = math.sqrt(2)*3.0; I17F = math.sqrt(2)*2.0   # 4.24, 2.83 A pk
rows = []
for i, set_ in [(6,"REC 16/96 m3.5"),(3,"ALT-3 18/54 m6"),(8,"ALT-8 14/112 m3")]:
    m = N*i; f = m/60*MS
    Icap_hold = TCORE/(3*i*K23)                 # eta 1, standstill k_t I
    Icap_dyn = TCORE/(3*i*ETA)/(DER*K23)        # first-pass dynamic cap
    stall_at_dyn = 3*i*K23*Icap_dyn             # holding torque at drill if dyn cap set
    p23c = DER*po("23HS30-3004S", m, Icap_hold)
    drill_po = 3*i*ETA*p23c                     # running pull-out at drill under hold cap
    cut_left = 0.5*drill_po
    p23f = DER*po("23HS30-3004S", m, I23F)
    fracA = TCORE/(3*i*ETA)/p23f
    p17 = DER*po("17HS19-2004S1", m, I17F)
    rod_hold_g = 3*0.59*i; rod_run_g = 3*p17*i  # eta 1 (rod strength)
    rod_hold = rod_hold_g*ETA; rod_run = rod_run_g*ETA  # available at rod
    r = dict(set=set_, i=i, n23_rpm=m, step_hz=round(f), knee23_capped_rpm=knee("23HS30-3004S", Icap_hold),
             knee23_full_rpm=knee("23HS30-3004S", I23F),
             fracA_full_current=round(fracA,3),
             Icap_hold_A=round(Icap_hold,3), Icap_dyn_A=round(Icap_dyn,3), drill_stall_at_dyn_cap=round(stall_at_dyn,2),
             drill_pullout_capped=round(drill_po,2), cut_left_0p5=round(cut_left,2),
             rod_hold_eta1=round(rod_hold_g,2), rod_run_eta1=round(rod_run_g,2),
             rod_hold=round(rod_hold,2), rod_run=round(rod_run,2),
             ib_hold_6=round(rod_hold*6,1), ib_run_6=round(rod_run*6,1),
             ib_hold_225=round(rod_hold*2.25,1), ib_run_225=round(rod_run*2.25,1),
             brake_rod=round(rod_hold_g,2), brake_ib_6=round(rod_hold_g*6,1), brake_ib_225=round(rod_hold_g*2.25,1),
             step_bevel_deg=round(1.8/i,3), step_ib6_deg=round(1.8/i/6,4), step_ib225_deg=round(1.8/i/2.25,4),
             slip4_bevel_deg=round(7.2/i,3), slip4_ib6_deg=round(7.2/i/6,3), slip4_ib225_deg=round(7.2/i/2.25,3),
             core_worst_both_sets=round(TCORE + rod_hold_g,2),
             sync_n17_rpm=-m)
    rows.append(r); print(r)
# controls
assert abs(3*6*K23*rows[0]["Icap_hold_A"] - 10) < 0.02   # cap returns 10 N m at i 6
assert rows[0]["drill_stall_at_dyn_cap"] > 10              # dynamic cap fails R4 (known-bad)
json.dump(rows, open(sys.argv[1],"w"), indent=1)
print("SENTINEL tables_r6.py done")

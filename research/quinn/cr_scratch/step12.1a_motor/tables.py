"""Step 12.1a Motor Designer: H9-H11 tables over bevel ratio i (g = 1, n_d = 30 rpm, 48 V, 1/8 step)."""
import json, sys, math
from pullout import pullout
DER = 0.7; ETA = 0.90; N = 30; MS = 1600; T = 10.0; OUT = 2.25
rows = []
for i in [3,4,5,6,7,8]:
    m = N*i; f = m/60*MS
    p23 = DER*pullout("23HS30-3004S", m, 48); p17 = DER*pullout("17HS19-2004S1", m, 48)
    load23 = T/(3*i*ETA)
    r = dict(i=i, motor_rpm=m, step_hz=round(f), po23=round(p23,3), load23_10Nm=round(load23,3),
             frac23=round(load23/p23,3), i_min_g1=round(T/(3*ETA*0.5*p23),2),
             H11_hold=round(3*1.9*i,1), H11_po=round(3*p23*i,1),
             I_pk_cap10=round((T/(3*i*ETA))/(DER*1.9/(math.sqrt(2)*3.0)),2),
             iris_hold=round(3*0.59*i*ETA,2), iris_run=round(3*p17*i*ETA,2),
             iris_out_hold=round(3*0.59*i*ETA*OUT,1), iris_out_run=round(3*p17*i*ETA*OUT,1),
             lost_fullstep_bevel_deg=round(1.8/i,3), lost_fullstep_out_deg=round(1.8/i/OUT,3),
             one_tooth_mismatch_Zp13=round(1/(13*i),5))
    rows.append(r); print(r)
json.dump(rows, open(sys.argv[1],"w"), indent=1)
print("SENTINEL tables.py done")

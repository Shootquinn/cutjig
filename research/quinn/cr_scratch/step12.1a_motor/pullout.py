"""Step 12.1a Motor Designer: stepper pull-out model and drill-speed sweep.
Equivalent circuit per phase (Steinmetz phasor form): V^2 = (I R + E)^2 + (I w_e L)^2,
E = k_e w, k_e = k_t = T_h / (sqrt2 I_r), w_e = Nr w. Torque amplitude T = k_t min(I, sqrt2 I_r).
"""
import math, json, sys
NR = 50
MOTORS = {
 "23HS30-3004S": dict(Th=1.9, Ir=3.0, R=1.12, L=4.8e-3),
 "17HS19-2004S1": dict(Th=0.59, Ir=2.0, R=1.4, L=3.0e-3),
}
MOD = 0.9  # usable sine amplitude / supply (DECLARED)
def pullout(m, rpm, Vs):
    p = MOTORS[m]; w = rpm*2*math.pi/60; we = NR*w
    kt = p["Th"]/(math.sqrt(2)*p["Ir"]); E = kt*w; V = MOD*Vs
    Z2 = p["R"]**2 + (we*p["L"])**2
    disc = (p["R"]*E)**2 - Z2*(E*E - V*V)
    if disc < 0: return 0.0
    I = (-p["R"]*E + math.sqrt(disc))/Z2
    I = max(0.0, min(I, math.sqrt(2)*p["Ir"]))
    return kt*I
if __name__ == "__main__":
    out = {}
    for m, Vs in [("23HS30-3004S",48),("23HS30-3004S",24),("17HS19-2004S1",48),("17HS19-2004S1",24)]:
        row = {r: round(pullout(m,r,Vs),3) for r in [0,30,60,100,150,200,240,300,400,500,600,800]}
        out[f"{m}@{Vs}V"] = row
        print(m, Vs, row)
    # control: past the knee must read far below holding
    assert pullout("23HS30-3004S", 2000, 48) < 0.5*1.9
    eta = 0.90; T = 10.0
    print("\nsweep i (g=1), drill rpm n: NEMA23 load/pullout, NEMA17 rpm")
    sweep = []
    for i in [3,4,5,6,7,8]:
        for n in [10,20,30,40,50,60]:
            load = T/(3*i*eta); po = pullout("23HS30-3004S", n*i, 48)
            sweep.append(dict(i=i, n=n, motor_rpm=n*i, load=round(load,3), pullout=round(po,3), ratio=round(load/po,3) if po else None))
    for s in sweep: print(s)
    out["sweep"] = sweep
    json.dump(out, open(sys.argv[1], "w"), indent=1)
    print("SENTINEL pullout.py done")

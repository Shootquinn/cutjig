import sys, io, contextlib, pathlib, math, os
import numpy as np
HERE = pathlib.Path(r"C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step12.4_layout")
sys.path.insert(0, str(HERE)); os.chdir(HERE)
src = (HERE/"floor_base.py").read_text(encoding="utf-8")
cut = src.index("# ---------------------------------------------------------------- 1. the R2-7")
G = {"__name__":"x","__file__":str(HERE/"floor_base.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src[:cut],"floor_base.py","exec"),G)
build, gravity, pair, contact_solve = G["build"], G["gravity"], G["pair"], G["contact_solve"]
for kind, band in (("ring","nom"),("ring","lo")):
    m = build(kind, "top_stop", band)
    used = {n_ for _, n_, t_, _ in m["SUP"] if t_ == "v"}
    X = m["fe"].X
    extra = [i for i, p in enumerate(X) if abs(p[2]-30.0) < 1e-6 and i not in used and math.hypot(p[0], p[1]) < 400]
    # dedupe co-located joint nodes
    seen = set(); ex2 = []
    for i in extra:
        key = (round(X[i][0], 2), round(X[i][1], 2))
        if key in seen: continue
        seen.add(key); ex2.append(i)
    K = m["K"].copy()
    for i in ex2:
        K[6*i+2, 6*i+2] += m["kv"]; m["SUP"].append(("hub" if math.hypot(X[i][0], X[i][1]) < 120 else "arm", i, "v", 0.0))
    m["K"] = K
    Fg = gravity(m); ug, *_ = contact_solve(m, Fg)
    SN, Bn = m["SN"], m["Bn"]
    for Lc in (0.0, 300.0, 500.0):
        worst = None
        for th in range(0, 360, 15):
            ux, uy = math.cos(math.radians(th)), math.sin(math.radians(th))
            P = pair(m, th); P[6*SN+3] += Lc*uy; P[6*SN+4] += -Lc*ux
            u, act, r, vs, sl = contact_solve(m, Fg + 100.0*P)
            d = u - ug
            b = np.array([d[6*Bn], d[6*Bn+1]]); sn = np.array([d[6*SN], d[6*SN+1]])
            tip = sn + np.array([d[6*SN+4]*Lc, -d[6*SN+3]*Lc]); e = np.array([ux, uy])
            kt = 100.0/(e@(b-tip))/1000
            if worst is None or kt < worst[0]: worst = (kt, th)
        print(kind, band, "full-arm floor contact (", len(ex2), "extra points ) Lc", Lc, "k(core tip) %.4f at %d" % worst)

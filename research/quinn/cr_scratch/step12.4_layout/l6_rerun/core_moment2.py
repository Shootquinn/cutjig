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
ZSN = 30.0
for kind, band, pose in [("ring","nom",p) for p in ("load","start","capture_end")]:
    m = build(kind, pose, band)
    Fg = gravity(m); ug, *_ = contact_solve(m, Fg)
    SN, Bn = m["SN"], m["Bn"]
    for Lc in (300.0, 500.0):
        worst = None; least = None
        for th in range(0, 360, 15):
            ux, uy = math.cos(math.radians(th)), math.sin(math.radians(th))
            P = pair(m, th)
            P[6*SN+3] += Lc*uy; P[6*SN+4] += -Lc*ux
            u, act, r, vs, sl = contact_solve(m, Fg + 100.0*P)
            d = u - ug
            b = np.array([d[6*Bn], d[6*Bn+1]])
            sn = np.array([d[6*SN], d[6*SN+1]])
            tip = sn + np.array([d[6*SN+4]*Lc, -d[6*SN+3]*Lc])
            e = np.array([ux, uy])
            k_sn = 100.0/(e@(b-sn))/1000; k_tip = 100.0/(e@(b-tip))/1000
            feet = {}
            for (k_, n_, d_), rr in zip(vs, r): feet[k_] = feet.get(k_, 0)+rr
            fm = min(feet.values())
            if worst is None or k_tip < worst[1]: worst = (k_sn, k_tip, th)
            if least is None or fm < least: least = fm
        print(pose, kind, band, "Lc", Lc, "worst k(SN transl) %.4f  k(core tip) %.4f at %d deg; least foot %.1f N" % (worst[0], worst[1], worst[2], least))

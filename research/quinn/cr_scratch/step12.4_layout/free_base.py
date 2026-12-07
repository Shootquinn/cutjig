"""Step 12.4 Amendment: free-standing (user ruling 2026-12-07: no floor anchors, the jig is free-standing).

3D frame FE of the whole jig: three steel columns, rigid top tie with the plate rotation spring, the bracket chain
(KB, from r2_layout.py) between the ring / stabilizer body and each column, the column feet on the base, the base
members as 3D beams, and the reference held at ONE point: the stand node on member C under the drill axis. No floor
term: nothing in the model touches the floor. Path stiffness = 1 / compliance of the ring (stabilizer) body in x and y,
worst of the two, worst pose.

Writes free_base.json, patches overlay_keys_R2.yaml and design_rows_R2.yaml (anchors out, base -> welded steel SHS
star, column-foot printed gussets, stand node pad). Run from this folder: python free_base.py
"""
import io, json, math, contextlib, pathlib, sys
import numpy as np
import yaml

HERE = pathlib.Path(__file__).resolve().parent
OUT = {}
def say(*a):
    print(*a, flush=True)

# ---------------------------------------------------------------- r2_layout context (KB, poses, geometry)
_src = (HERE / "r2_layout.py").read_text(encoding="utf-8")
_cut = _src.index("# ---------------------------------------------------------------- 5b.")
g = {"__file__": str(HERE / "r2_layout.py"), "__name__": "free_base"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(_src[:_cut], "r2_layout.py", "exec"), g)
KB = g["KB"]
g["R_Q"] = g["R"] - g["HALF"] - g["RH"] / 2
R = g["R"]

# ---------------------------------------------------------------- 3D beam FE
def beam_k(E, G, A, Iy, Iz, J, L):
    k = np.zeros((12, 12))
    a = E * A / L; t = G * J / L
    k[0, 0] = k[6, 6] = a; k[0, 6] = k[6, 0] = -a
    k[3, 3] = k[9, 9] = t; k[3, 9] = k[9, 3] = -t
    for (I, v, r, sg) in ((Iz, 1, 5, 1), (Iy, 2, 4, -1)):
        c = E * I / L ** 3
        idx = [v, r, v + 6, r + 6]
        m = c * np.array([[12, 6 * L * sg, -12, 6 * L * sg], [6 * L * sg, 4 * L * L, -6 * L * sg, 2 * L * L],
                          [-12, -6 * L * sg, 12, -6 * L * sg], [6 * L * sg, 2 * L * L, -6 * L * sg, 4 * L * L]])
        for i in range(4):
            for j in range(4):
                k[idx[i], idx[j]] += m[i, j]
    return k

def rot3(p0, p1, up=None):
    ex = np.subtract(p1, p0); ex = ex / np.linalg.norm(ex)
    ref = np.array([0, 0, 1.0]) if abs(ex[2]) < 0.9 else np.array([1.0, 0, 0])
    ey = np.cross(ref, ex); ey /= np.linalg.norm(ey); ez = np.cross(ex, ey)
    return np.array([ex, ey, ez])

class FE:
    def __init__(self):
        self.X = []; self.el = []; self.springs = []
    def node(self, p):
        self.X.append(np.array(p, float)); return len(self.X) - 1
    def beam(self, p0, p1, n, E, G, A, Iy, Iz, J, n0=None, n1=None):
        """n segments; returns node list."""
        ids = []
        for i in range(n + 1):
            if i == 0 and n0 is not None: ids.append(n0); continue
            if i == n and n1 is not None: ids.append(n1); continue
            ids.append(self.node(np.add(p0, np.subtract(p1, p0) * i / n)))
        for i in range(n):
            self.el.append((ids[i], ids[i + 1], E, G, A, Iy, Iz, J))
        return ids
    def assemble(self):
        N = 6 * len(self.X); K = np.zeros((N, N))
        for a, b, E, G, A, Iy, Iz, J in self.el:
            L = np.linalg.norm(self.X[b] - self.X[a]); R = rot3(self.X[a], self.X[b])
            T = np.zeros((12, 12))
            for q in range(4): T[3 * q:3 * q + 3, 3 * q:3 * q + 3] = R
            kg = T.T @ beam_k(E, G, A, Iy, Iz, J, L) @ T
            d = [6 * a + i for i in range(6)] + [6 * b + i for i in range(6)]
            K[np.ix_(d, d)] += kg
        for v, k in self.springs:
            vv = np.zeros(N)
            for dof, c in v: vv[dof] += c
            K += k * np.outer(vv, vv)
        return K
    # constraint helpers (penalty springs)
    def link_rigid(self, a, b, kpen=1e11, dofs=range(6)):
        """node b rigidly offset from a: u_b = u_a + w_a x (xb - xa); w_b = w_a."""
        o = self.X[b] - self.X[a]
        for i in dofs:
            if i < 3:
                v = [(6 * b + i, 1.0), (6 * a + i, -1.0)]
                e = np.zeros(3); e[i] = 1
                # (w x o)_i = sum_j w_j * (e_j x o)_i
                for j in range(3):
                    ej = np.zeros(3); ej[j] = 1
                    c = np.cross(ej, o)[i]
                    if abs(c) > 0: v.append((6 * a + 3 + j, -c))
            else:
                v = [(6 * b + i, 1.0), (6 * a + i, -1.0)]
            self.springs.append((v, kpen))
    def rot_spring(self, a, b, axis, k):
        v = [(6 * b + 3 + j, axis[j]) for j in range(3)] + [(6 * a + 3 + j, -axis[j]) for j in range(3)]
        self.springs.append((v, k))
    def ground(self, a, dofs=range(6), k=1e13):
        for i in dofs: self.springs.append(([(6 * a + i, 1.0)], k))

# ---------------------------------------------------------------- jig model
E_AL, G_AL, A_AL, I_AL, J_AL = 69000.0, 26000.0, 1400.0, 3.0e5, 1.0e5
E_ST, G_ST = 200000.0, 77000.0
A_COL, J_COL = 896.0, 7.0e5
Z_M = 30.0
def unit(th): return np.array([math.cos(math.radians(th)), math.sin(math.radians(th)), 0.0])

def jig_k(g, base, kind, pose, kb, tie_z=True, band=None):
    """base: dict members {id: (p0xy, p1xy, mult)}, joints [(name, [(mid, s)], kj, kjz)], feet {col: ('plate', name) | ('mem', mid, s)},
    clamp (mid, s), braces [(p0xyz, p1xyz, E, A, I, J)] optional; or None = rigid feet."""
    band = band or {}
    fe = FE()
    R = g['R']; Zb, Zt = g['Z_BASE'], g['Z_TIE']
    if kind == 'stab': h, lever = g['TIP'][pose] + g['SP_'] - g['B'], -g['B']
    else: h, lever = g['TIP'][pose] + g['RING_POS'] + g['RING_T'] / 2 - g['A'], -g['A']
    T = fe.node((0, 0, Zt)); Bn = fe.node((0, 0, h))
    I_C = g['I_COL']
    cols = {}
    for k, i in g['COL'].items():
        th = g['ANG'][i]; er = unit(th); et = g['SIDE'][i] * np.array([-math.sin(math.radians(th)), math.cos(math.radians(th)), 0])
        p = R * er
        zs = sorted(set(list(np.linspace(Zb, Zt, 25)) + [h] + [z for z in (base or {}).get('kz', [])]))
        ids = [fe.node((p[0], p[1], z)) for z in zs]
        for a_, b_ in zip(ids[:-1], ids[1:]):
            fe.el.append((a_, b_, E_ST, G_ST, A_COL, I_C, I_C, J_COL))
        top = ids[-1]
        fe.link_rigid(T, top, dofs=(0, 1, 2) if tie_z else (0, 1))
        for ax in (er, et):
            fe.rot_spring(T, top, np.cross([0, 0, 1.0], ax), g['K_TOPROT'])
        fe.rot_spring(T, top, np.array([0, 0, 1.0]), g['K_TOPROT'])
        hn = ids[zs.index(h)]
        q = g['R_Q'] * er
        o = q - fe.X[Bn]
        v = [(6 * Bn + j, et[j]) for j in range(3)]
        wxo = [np.cross(np.eye(3)[j], o) @ et for j in range(3)]
        v += [(6 * Bn + 3 + j, wxo[j]) for j in range(3)]
        v += [(6 * hn + j, -et[j]) for j in range(3)]
        sl = np.cross([0, 0, 1.0], et)
        v += [(6 * hn + 3 + j, lever * sl[j]) for j in range(3)]
        fe.springs.append((v, kb))
        cols[k] = (ids[0], er, et, p, dict(zip(zs, ids)))
    fe.ground(Bn, dofs=(2, 3, 4))
    if base is None:
        for k, (n0, er, et, p, _) in cols.items(): fe.ground(n0)
    else:
        mnodes = {}
        Jb = band.get('J', 1.0); jb = band.get('joint', 1.0)
        for mid, (p0, p1, mult) in base['members'].items():
            p0 = np.array([p0[0], p0[1], Z_M]); p1 = np.array([p1[0], p1[1], Z_M])
            Lm = np.linalg.norm(p1 - p0); e = (p1 - p0) / Lm
            ss = set(np.linspace(0, Lm, 16).round(4))
            for (nm, conns, kj, kjz) in base['joints']:
                for m_, s_ in conns:
                    if m_ == mid: ss.add(round(s_, 4))
            for k, f in base['feet'].items():
                if f[0] == 'mem' and f[1] == mid:
                    ss |= {round(f[2] + d, 4) for d in (-90, 0, 90)}
            if base['clamp'][0] == mid: ss.add(round(base['clamp'][1], 4))
            for kn in base.get('knees', []):
                if kn[2] == mid: ss.add(round(kn[3], 4))
            ss = sorted(s for s in ss if -1e-6 <= s <= Lm + 1e-6)
            ids = [fe.node(p0 + s * e) for s in ss]
            mnodes[mid] = dict(zip(ss, ids))
            stiff = base.get('stiff_spans', {}).get(mid, [])
            for (s0, a_), (s1, b_) in zip(list(mnodes[mid].items())[:-1], list(mnodes[mid].items())[1:]):
                mu = mult * max([1.0] + [fac for lo, hi, *f_ in [tuple(x) + (10.0,) for x in stiff] for fac in [f_[0]] if lo - 1e-6 <= 0.5 * (s0 + s1) <= hi + 1e-6])
                fe.el.append((a_, b_, E_AL, G_AL, A_AL * mu, I_AL * mu, I_AL * mu * base.get('Iz_fac', 1.0), J_AL * Jb * mu))
        jn = {}
        for (nm, conns, kj, kjz) in base['joints']:
            m0, s0 = conns[0]
            pn = fe.node(fe.X[mnodes[m0][round(s0, 4)]])
            jn[nm] = pn
            for m_, s_ in conns:
                n_ = mnodes[m_][round(s_, 4)]
                fe.link_rigid(pn, n_, dofs=(0, 1, 2))
                for ax, kk in ((np.array([1.0, 0, 0]), kj * jb), (np.array([0, 1.0, 0]), kj * jb), (np.array([0, 0, 1.0]), kjz * jb)):
                    fe.rot_spring(pn, n_, ax, kk)
        for k, f in base['feet'].items():
            n0 = cols[k][0]
            tgt = jn[f[1]] if f[0] == 'plate' else mnodes[f[1]][round(f[2], 4)]
            if base.get('kfoot'):
                fe.link_rigid(tgt, n0, dofs=(0, 1, 2)); fe.rot_spring(tgt, n0, np.array([0, 0, 1.0]), 1e12)
                for ax in (np.array([1.0, 0, 0]), np.array([0, 1.0, 0])): fe.rot_spring(tgt, n0, ax, base['kfoot'] * jb)
            else:
                fe.link_rigid(tgt, n0)
        for (col, zk, mid, sb, kbr) in base.get('knees', []):
            a_ = cols[col][4][zk]; b_ = mnodes[mid][round(sb, 4)]
            dvec = fe.X[b_] - fe.X[a_]; dvec = dvec / np.linalg.norm(dvec)
            fe.springs.append(([(6 * b_ + j, dvec[j]) for j in range(3)] + [(6 * a_ + j, -dvec[j]) for j in range(3)], kbr * jb))
        for (pa, pb, E_, A_, I_, J_, attach) in base.get('braces', []):
            ids = fe.beam(pa, pb, 6, E_, E_ / 2.6, A_, I_, I_, J_)
            for end, spec in zip((ids[0], ids[-1]), attach):
                if spec[0] == 'col':
                    cn = cols[spec[1]]
                    # nearest column node
                    best = min(range(len(fe.X)), key=lambda q: np.linalg.norm(fe.X[q] - fe.X[end]) if q != end and q not in ids else 1e18)
                    fe.link_rigid(best, end, dofs=(0, 1, 2))
                elif spec[0] == 'mem':
                    fe.link_rigid(mnodes[spec[1]][round(spec[2], 4)], end, dofs=(0, 1, 2))
        cm, cs = base['clamp']
        fe.ground(mnodes[cm][round(cs, 4)])
    K = fe.assemble()
    out = []
    for f in (0, 1):
        F = np.zeros(K.shape[0]); F[6 * Bn + f] = 1.0
        u = np.linalg.solve(K, F)
        out.append(1.0 / u[6 * Bn + f])
        if False:
            import fe3d as _f
            en = {}
            for (a_, b_, E_, G_, A_, Iy_, Iz_, J_) in fe.el:
                L_ = np.linalg.norm(fe.X[b_] - fe.X[a_]); Rm = _f.rot3(fe.X[a_], fe.X[b_]); T_ = np.zeros((12, 12))
                for q in range(4): T_[3*q:3*q+3, 3*q:3*q+3] = Rm
                d_ = [6*a_+i for i in range(6)] + [6*b_+i for i in range(6)]
                ul = T_ @ u[d_]
                kl = _f.beam_k(E_, G_, A_, Iy_, Iz_, J_, L_)
                tag = 'col' if E_ == E_ST and abs(fe.X[a_][2] - fe.X[b_][2]) > 1 else ('base' if abs(fe.X[a_][2]-30)<1 else 'other')
                for nm, idx in (('ax', [0, 6]), ('tor', [3, 9]), ('bend', [1, 2, 4, 5, 7, 8, 10, 11])):
                    sub = np.ix_(idx, idx); en[tag+'_'+nm] = en.get(tag+'_'+nm, 0) + 0.5 * ul[idx] @ kl[sub] @ ul[idx]
            for i_, (v_, k_) in enumerate(fe.springs):
                val = sum(c * u[dd] for dd, c in v_)
                en['spring%d' % min(i_ // 50, 9)] = en.get('spring%d' % min(i_//50, 9), 0) + 0.5 * k_ * val * val
            tot = 0.5 * u[6 * Bn + f]
            print('dir', f, {k: round(v / tot, 3) for k, v in en.items() if v / tot > 0.01})
            print('feet u', [np.round(u[6*cols[k][0]:6*cols[k][0]+6]*1e6, 2) for k in cols])
    return min(out)

def worst(base, kind, kb, band=None):
    ks = {p: jig_k(g, base, kind, p, kb, band=band) / 1000 for p in g["POSES"]}
    w = min(ks, key=ks.get)
    return round(ks[w], 4), w, {p: round(v, 4) for p, v in ks.items()}

def U(th):
    return np.array([math.cos(math.radians(th)), math.sin(math.radians(th))])

BACK = 164.961524                                                    # base.node_member_back (R2-7 geometry, unchanged)
S_AX = 34.641                                                         # A, B centreline start (mitre on C's side face)
MEND = 395.0                                                          # base.member_end_r

def star(kjn, kjnz, kfoot=None):
    """STAR plan (R2-7): C through the node, A and B on the a, b radials; joints at the node; feet on the members."""
    m = {"C": ((0.0, BACK), (0.0, -MEND), 1.0), "A": (tuple(S_AX * U(150)), tuple(MEND * U(150)), 1.0),
         "B": (tuple(S_AX * U(30)), tuple(MEND * U(30)), 1.0)}
    ya = S_AX * U(150)[1]
    j = [("na", [("A", 0.0), ("C", BACK - ya)], kjn, kjnz), ("nb", [("B", 0.0), ("C", BACK - ya)], kjn, kjnz)]
    feet = {"a": ("mem", "A", R - S_AX), "b": ("mem", "B", R - S_AX), "c": ("mem", "C", BACK + R)}
    b = {"members": m, "joints": j, "feet": feet, "clamp": ("C", BACK),
         "stiff_spans": {"A": [(R - S_AX - 105, R - S_AX + 105)], "B": [(R - S_AX - 105, R - S_AX + 105)], "C": [(BACK + R - 105, BACK + R + 105)]}}
    if kfoot:
        b["kfoot"] = kfoot
    return b

def section(kind):
    global E_AL, G_AL, A_AL, I_AL, J_AL
    if kind == "6060":
        E_AL, G_AL, A_AL, I_AL, J_AL = 69000.0, 26000.0, 1400.0, 3.0e5, 1.0e5     # base_layout.py values (ASSUMED)
    else:
        b_, t_ = 60.0, 5.0                                                         # steel SHS 60 x 60 x 5, DERIVED
        E_AL, G_AL = 200000.0, 77000.0
        A_AL = b_ * b_ - (b_ - 2 * t_) ** 2
        I_AL = (b_ ** 4 - (b_ - 2 * t_) ** 4) / 12
        J_AL = 4 * ((b_ - t_) ** 2) ** 2 * t_ / (4 * (b_ - t_))                    # Bredt, thin wall
    return {"E": E_AL, "G": G_AL, "A": A_AL, "I": I_AL, "J": J_AL}

# ---------------------------------------------------------------- 1. why the R2-7 base fails free-standing (one line each)
section("6060")
from base_layout import K_JPR
ev = {}
ev["star_6060_printed_nodes"] = worst(star(K_JPR, 10 * K_JPR), "ring", KB["ring"][0])[:2]
ev["star_6060_rigid_nodes"] = worst(star(1e12, 1e12), "ring", KB["ring"][0])[:2]
say("R2-7 STAR, 30-6060, no anchors: ring nom", ev["star_6060_printed_nodes"], "; same with rigid node joints", ev["star_6060_rigid_nodes"])

# ---------------------------------------------------------------- 2. the free-standing base: welded steel SHS star
SEC = section("SHS")
FL_T, FL_B, FL_L, BOLT_T = 10.0, 210.0, 75.0, 67.5           # foot flange bar thickness, length, width; bolt line
K_FL = 3 * 200000.0 * (FL_B * FL_T ** 3 / 12) / (FL_L / 2) ** 3   # flange bar cantilever to the bolt line, per side
KFOOT = 2 * K_FL * BOLT_T ** 2                               # column-foot rocking, bolts at +-BOLT_T (DERIVED, band x0.5)
say(f"SHS 60x60x5: A {SEC['A']:.0f} I {SEC['I']:.4g} J {SEC['J']:.4g}; foot flange {K_FL:.4g} N/mm per side, k_foot {KFOOT:.4g} N mm/rad")
res = {}
for kind in ("ring", "stab"):
    for band, kbi, kf, E_, G_ in (("nom", 0, KFOOT, 200000.0, 77000.0), ("lo", 1, 0.5 * KFOOT, 180000.0, 69300.0)):
        E_AL, G_AL = E_, G_
        res[(kind, band)] = worst(star(1e12, 1e12, kf), kind, KB[kind][kbi])
        say(kind, band, res[(kind, band)])
E_AL, G_AL = 200000.0, 77000.0
REQ = 0.143
ok = all(res[(k, "lo")][0] >= REQ for k in ("ring", "stab"))
say("low band >= 0.143 on both paths:", ok)
assert ok

# closing ties between the feet from the 30 x 30 spares (8020 30-3030 class, ASSUMED A 360): truss springs foot to foot
def ties(bs, k_tie):
    sp = {"a": ("A", R - S_AX), "b": ("B", R - S_AX), "c": ("C", BACK + R)}
    bs["kz"] = [g["Z_BASE"]]
    bs["knees"] = [(p, g["Z_BASE"], sp[q][0], sp[q][1], k_tie) for p, q in (("a", "b"), ("b", "c"), ("c", "a"))]
    return bs
K_TIE = 1 / (300.0 / (69000.0 * 360.0) + 2 / (4 * 5000.0))
tie = round(jig_k(g, ties(star(1e12, 1e12, KFOOT), K_TIE), "ring", res[("ring", "nom")][1], KB["ring"][0]) / 1000, 4)
say("with 30x30 closing ties a-b-c (k_tie %.0f N/mm): ring nom %.4f vs %.4f" % (K_TIE, tie, res[("ring", "nom")][0]))

OUT = {"evidence_R2_7": ev, "section": SEC, "k_flange": K_FL, "k_foot": KFOOT,
       "paths": {f"{k}_{b}": v for (k, b), v in res.items()}, "ties_30x30_ring_nom": tie, "requirement": REQ,
       "floor_term": None, "reference": "stand node on member C under the drill axis, 6 dof held; nothing else held"}
(HERE / "free_base.json").write_text(json.dumps(OUT, indent=1, default=float), encoding="utf-8")

# ---------------------------------------------------------------- 3. patch the candidate files (overlay keys, design rows)
SRC = ("research/quinn/cr_scratch/step12.4_engineer_layout.md Amendment: free-standing (2026-12-07) "
       "(research/quinn/cr_scratch/step12.4_layout/free_base.py)")
OVL_F, ROWS_F = HERE / "overlay_keys_R2.yaml", HERE / "design_rows_R2.yaml"
ovl_txt = OVL_F.read_text(encoding="utf-8")
if "Amendment: free-standing" in ovl_txt:
    sys.exit("free_base.py: candidate files already patched; re-run r2_layout.py first")
head_ovl = "".join(l for l in ovl_txt.splitlines(True) if l.startswith("#"))
O = yaml.safe_load(ovl_txt)
COLS = {"a": 1, "b": 0, "c": 2}
ANG = [30, 150, 270]

def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, np.generic):
        return o.item()
    return o

def leaf(value, unit, source, status, expr=None):
    d = {"value": value, "unit": unit, "source": source, "status": status}
    if expr:
        d["expr"] = expr
    return d

def chain_of(expr_val, k_frame):
    """bracket-chain term X of value = 1 / (1 / X + 1 / k_frame) / 1000 (N/mm)."""
    return 1 / (1 / (1000 * float(expr_val)) - 1 / float(k_frame))

guide = O["guide"]
X_r = chain_of(0.263241, 284.7)                   # R2 values (3a2): chain term of the ring expr, fixed by the bracket keys
X_s = chain_of(0.386308, 556.5)
ring_n, ring_lo = res[("ring", "nom")][0], res[("ring", "lo")][0]
stab_n, stab_lo = res[("stab", "nom")][0], res[("stab", "lo")][0]
kfr = 1 / (1 / (1000 * ring_n) - 1 / X_r)
kfs = 1 / (1 / (1000 * stab_n) - 1 / X_s)
guide["k_frame_ring"] = leaf(round(kfr, 2), "N/mm",
    f"series-equivalent of the free-standing frame at the lift carriage: the 3D jig FE (stand node held, no floor term) gives ring-to-frame {ring_n} N/um at "
    f"{res[('ring', 'nom')][1]} with the bracket chain {X_r:.1f} N/mm in it; k = 1 / (1 / {1000 * ring_n:.1f} - 1 / {X_r:.1f}); " + SRC, "DERIVED")
guide["k_frame_stab"] = leaf(round(kfs, 2), "N/mm",
    f"as k_frame_ring at the stabilizer carriage: 3D FE {stab_n} N/um at {res[('stab', 'nom')][1]}, chain {X_s:.1f} N/mm; " + SRC, "DERIVED")
for k, n, lo, w in (("stiffness_ring_frame", ring_n, ring_lo, res[("ring", "nom")][1]), ("stiffness_stabilizer_frame", stab_n, stab_lo, res[("stab", "nom")][1])):
    guide[k]["value"] = n
    guide[k]["source"] = (f"{'ring' if 'ring' in k else 'stabilizer'}-to-frame, free-standing (no floor term), printed bracket, worst pose {w}; "
                          f"low band {lo} (bracket chain low, steel E and G x0.9, foot joint x0.5); requirement stabilizer.stiffness_min 0.143; " + SRC)

fu = O["frame_upper"]
for k in [k for k in fu if k.startswith("foot_anchor")]:
    del fu[k]
fu["foot"] = leaf("all three columns on identical feet: the column's welded steel foot plate frame_upper.foot_plate_y (along) x frame_upper.foot_plate_x "
                  "(across) x 10 sits on the base arm top and on two steel flange bars (base.foot_flange) welded to the arm sides flush with its top; "
                  "8 x M8 8.8 through the plate and the flange bars at +-60, +-90 along on the bolt lines +-base.foot_bolt_line, nuts under the bars; "
                  "two printed CF-PC gussets (base.foot_gusset) on the column side faces; no floor anchors", "", SRC, "DECLARED")
fu["foot_plate_x"]["source"] = "across the arm: covers the two flange bars (60 arm + 2 x 75); " + SRC
fu["foot_bolt_slot_x"]["source"] = "NO ROLE since Amendment: free-standing (steel arm, no slots; bolt lines base.foot_bolt_line); " + str(fu["foot_bolt_slot_x"]["source"])
fu["foot_krot"] = leaf({"nom": round(KFOOT, -5), "lo": round(0.5 * KFOOT, -5)}, "N mm/rad",
    f"column foot plate on the arm and flange bars, rocking about either axis: 2 x k_flange x base.foot_bolt_line^2, k_flange = 3 E (210 x 10^3 / 12) / 37.5^3 "
    f"= {K_FL:.4g} N/mm per side (flange bar cantilever from the arm wall to the bolt line); band x0.5; feeds the 3D FE; " + SRC, "DERIVED")
for c, i in COLS.items():
    th = math.radians(ANG[i]); er = np.array([math.cos(th), math.sin(th)]); et = np.array([-math.sin(th), math.cos(th)])
    pts = [[round(float(v), 3) for v in (R + a) * er + t * et] for a in (-90, -60, 60, 90) for t in (-BOLT_T, BOLT_T)]
    fu[f"foot_bolts_{c}"] = leaf(pts, "mm", f"column {c} foot bolts, world (x, y): +-60, +-90 along the radial about the column centre (R 290), "
                                 f"+-base.foot_bolt_line across; " + SRC, "DERIVED")

O["base"] = {
    "layout": leaf("welded steel star: arms SHS 60 x 60 x 5 on the R2-7 plan (C along column c's radial from base.node_member_back beyond the drill axis out "
                   "to base.member_end_r, continuous through the node; A and B on the a, b radials, mitred 30 deg and fully welded to C's side faces); "
                   "column feet on the arm tops at R 290 on welded flange bars; stand node pad welded on the node; rests on the floor under its own weight, "
                   "no floor fixings", "", SRC, "DECLARED"),
    "member_section": leaf("steel SHS 60 x 60 x 5 (S355 class), same outline as 30-6060", "", "free-standing: the R2-7 30-6060 star gives ring-to-frame "
                           f"{ev['star_6060_printed_nodes'][0]} N/um with printed node brackets and {ev['star_6060_rigid_nodes'][0]} N/um with rigid nodes; "
                           "the overturning moment crosses the node in member bending and torsion; " + SRC, "DECLARED"),
    "member_E": leaf(200000, "MPa", "steel; band x0.9 low", "ASSUMED"),
    "member_G": leaf(77000, "MPa", "steel; band x0.9 low", "ASSUMED"),
    "member_area": leaf(round(SEC["A"], 1), "mm2", "60^2 - 50^2, corner radii not counted", "DERIVED"),
    "member_I": leaf(round(SEC["I"], 0), "mm4", "(60^4 - 50^4) / 12, corner radii not counted", "DERIVED"),
    "member_J": leaf(round(SEC["J"], 0), "mm4", "Bredt thin wall 4 A_m^2 t / p, A_m 55^2, p 4 x 55, t 5", "DERIVED"),
    "member_end_r": O["base"]["member_end_r"],
    "node_bracket_leg": {**O["base"]["node_bracket_leg"], "source": "geometry basis for base.node_member_back (R2-7 C length kept); the printed node brackets are replaced by the welded node, " + SRC},
    "node_member_back": O["base"]["node_member_back"],
    "node_joint": leaf("A and B mitred 30 deg against C's side faces, full-perimeter fillet welds; the stand node pad welded across the three tops",
                       "", SRC, "DECLARED"),
    "foot_flange": leaf("two steel flat bars 210 (along) x 75 (across) x 10 per foot, welded to the arm side faces with their tops flush with the arm top, "
                        "centred on the column", "", SRC, "DECLARED"),
    "foot_flange_width": leaf(75.0, "mm", "frame_upper.foot_plate_x / 2 - profile.width / 2", "DERIVED", "frame_upper.foot_plate_x / 2 - profile.width / 2"),
    "foot_flange_thickness": leaf(10.0, "mm", SRC, "DECLARED"),
    "foot_bolt_line": leaf(BOLT_T, "mm", "bolt lines across the arm at the flange bar middles: profile.width / 2 + base.foot_flange_width / 2", "DERIVED",
                           "profile.width / 2 + base.foot_flange_width / 2"),
    "foot_gusset": leaf("two printed CF-PC gussets per column, one on each side face of the column tube: vertical leg 2 x M8 through the tube (one bolt "
                        "clamps both gussets), horizontal leg on the foot plate on the two outer foot bolts, triangular web; s from the column inboard face "
                        "to R + 100, 50 across, 100 tall", "", "user direction 2026-12-07 (gusseted CF-PC brackets at every column foot); not counted in "
                        "the stiffness; " + SRC, "DECLARED"),
    "foot_gusset_material": leaf("printed.material", "", "CF-PC (human: brackets in CF-PC)", "DECLARED"),
    "foot_gusset_print_orientation": leaf("web face on the bed: the 100 tall leg and the 130 long leg lie in the layer plane, the 50 width along printer Z",
                                          "", SRC, "DECLARED"),
    "foot_gusset_s": leaf([260.0, 390.0], "mm", "radial s of the gusset envelope: column inboard face frame_upper.radius - profile.width / 2 to frame_upper.radius + 100", "DECLARED"),
    "foot_gusset_t": leaf([30.0, 80.0], "mm", "|t| of the gusset envelope from the column side face, 50 across", "DECLARED"),
    "foot_gusset_height": leaf(100.0, "mm", "above the foot plate top", "DECLARED"),
    "stand_node": leaf("steel pad 120 x 120 x 8 welded on the node tops under the drill axis; the collet stand (Sean, placeholder) bolts to it with 4 x M8 "
                       "tapped", "", SRC, "DECLARED"),
    "stand_node_size": leaf([120.0, 120.0, 8.0], "mm", SRC, "DECLARED"),
    "stand_node_tol": leaf(1.0, "mm", "pad centre on the drill axis", "DECLARED"),
    "footprint_tip_edge": leaf(round(MEND * math.cos(math.radians(60)), 2), "mm",
                               "least distance from the drill axis to the hull edge of the three arm ends (r base.member_end_r at 120 deg): free-standing, "
                               "tipping about the arm-end hull; " + SRC, "DERIVED", "base.member_end_r * cosd(60)"),
    "spare_extrusion": leaf("not used: the 30 x 30 spares (1 x 600, 5 x 455, DECLARED) as closing ties a-b-c raise ring-to-frame "
                            f"{res[('ring', 'nom')][0]} to {tie} N/um (8020 30-3030 class A 360 mm2, ASSUMED, with printed end brackets)", "", SRC, "DECLARED"),
}
O["bolt_down"] = {"method": leaf("free-standing: the jig rests on the floor under its own weight; no floor anchors, spacer tubes or bolt-down feet; "
                                 "the cutting load closes through the frame, the base and the stand node", "", "user ruling 2026-12-07 (jig cannot bolt to "
                                 "the floor); " + SRC, "DECLARED"),
                  "count": leaf(0, "", "no floor fixings", "DECLARED")}
OVL_F.write_text(head_ovl.rstrip("\n") + "; Amendment: free-standing 2026-12-07 (free_base.py)\n"
                 + yaml.safe_dump(clean(O), sort_keys=False, width=200, allow_unicode=True), encoding="utf-8")

# ---- rows
rtxt = ROWS_F.read_text(encoding="utf-8")
if "id: stand_node" in rtxt or "Amendment: free-standing" in ovl_txt:
    sys.exit("free_base.py: candidate files already patched; re-run r2_layout.py first")
head_rows = "".join(l for l in rtxt.splitlines(True) if l.startswith("#"))
Dr = yaml.safe_load(rtxt)
rows = [r for r in Dr["rows"] if r.get("role") not in ("foot_anchor",) and not r["id"].startswith("node_bracket_")]

def rot(s, t, i):
    return [f"({s}) * cosd(jackscrew.angle[{i}]) - ({t}) * sind(jackscrew.angle[{i}])", f"({s}) * sind(jackscrew.angle[{i}]) + ({t}) * cosd(jackscrew.angle[{i}])"]

def rect(s0, s1, t0, t1, i):
    return [[rot(s0, t0, i), rot(s1, t0, i), rot(s1, t1, i), rot(s0, t1, i)]]

def nb(i, cls, why, gm=0):
    return {"id": i, "class": cls, "g_min": gm, "source": f"design 12.4 free-standing: {why}"}

def common(i, role, name, shape, keys):
    return {"id": i, "sketch": "s2", "role": role, "name": name, "shape": shape, "kind": "prism", "axis": None, "projection": "rectangle", "keys": keys,
            "moves": False, "chain": ["lateral"], "label": None, "sense": [], "revision": "12.4", "source": SRC, "status": "DECLARED"}

out_rows = []
for r in rows:
    if r.get("role") == "base_member":
        x = r["id"][-1]; i = COLS[x]
        r["name"] = f"base arm {x.upper()} (steel SHS 60 x 60 x 5)"
        r["shape"] = ("steel SHS 60 x 60 x 5 along column c's radial, continuous through the node under the drill axis; welded node; column c foot on it"
                      if x == "c" else f"steel SHS 60 x 60 x 5 on column {x}'s radial, 30 deg mitre fully welded to C's side face, out to base.member_end_r; "
                      f"column {x} foot on it")
        r["source"] = SRC
        r["keys"] = sorted(set(r["keys"]) | {"base.member_section", "base.foot_bolt_line"})
        r["neighbours"] = [n for n in r["neighbours"] if not str(n["id"]).startswith("node_bracket")]
        r["neighbours"] += [nb(f"foot_flange_{x}", "C", "flange bars welded to the arm sides"), nb("stand_node", "C", "pad welded on the node")] if x == "c" \
            else [nb(f"foot_flange_{x}", "C", "flange bars welded to the arm sides")]
        if x in "ab":
            r["neighbours"].append(nb("stand_node", "C", "pad welded across the node tops"))
        s0 = "0 - base.node_member_back" if x == "c" else str(S_AX)
        r["ends"] = [rot(s0, "0", i), rot("base.member_end_r", "0", i)]
        r["bolt_line"] = "base.foot_bolt_line"
        out_rows.append(r)
    elif r.get("role") == "foot_plate":
        x = r["id"][-1]; i = COLS[x]
        r["role"] = "column_foot"
        r["col"] = x
        r["bolts"] = f"frame_upper.foot_bolts_{x}"
        r["name"] = f"column {x} foot plate (identical)"
        r["shape"] = ("steel 210 x 210 x 10 welded to the column tube, on the arm top and the flange bars, 8 x M8 8.8 through the plate and the bars at "
                      "+-60, +-90 along on the bolt lines +-base.foot_bolt_line; no floor anchors")
        r["source"] = SRC
        r["keys"] = sorted(set(r["keys"]) | {"base.foot_bolt_line", f"frame_upper.foot_bolts_{x}"})
        r["neighbours"] = [n for n in r["neighbours"] if not str(n["id"]).startswith("foot_anchor")] + [nb(f"foot_flange_{x}", "C", "plate on the flange bars"),
                           nb(f"foot_gusset_l_{x}", "C", "gusset leg on the plate"), nb(f"foot_gusset_r_{x}", "C", "gusset leg on the plate")]
        out_rows.append(r)
        # flange bars (one solid, two bodies)
        f = common(f"foot_flange_{x}", "other", f"column {x} foot flange bars (welded)", "two steel flat bars 210 x 75 x 10 welded to the arm side faces, "
                   "tops flush with the arm top (base.foot_flange)", ["frame_upper.radius", "frame_upper.foot_plate_y", "profile.width", "base.foot_flange_width",
                   "base.foot_flange_thickness", "jackscrew.angle"])
        f["neighbours"] = [nb(f"base_member_{x}", "C", "welded to the arm sides"), nb(f"foot_plate_{x}", "C", "foot plate on the bars")]
        f["bodies"] = [{"part": side, "plan_poly": rect("frame_upper.radius - frame_upper.foot_plate_y / 2", "frame_upper.radius + frame_upper.foot_plate_y / 2",
                                                         t0, t1, i), "z_rule": {"z_min": "0 - base.foot_flange_thickness", "z_max": "0"}}
                       for side, t0, t1 in (("bar, -t", "0 - profile.width / 2 - base.foot_flange_width", "0 - profile.width / 2"),
                                            ("bar, +t", "profile.width / 2", "profile.width / 2 + base.foot_flange_width"))]
        out_rows.append(f)
        for side, sg in (("l", -1), ("r", 1)):
            t0, t1 = ("base.foot_gusset_t[0]", "base.foot_gusset_t[1]") if sg > 0 else ("0 - base.foot_gusset_t[1]", "0 - base.foot_gusset_t[0]")
            gu = common(f"foot_gusset_{side}_{x}", "base_bracket", "printed column-foot gusset (CF-PC)",
                        f"printed CF-PC gusset on the column {x} tube {'-t' if sg < 0 else '+t'} side face, leg up the tube, leg on the foot plate, web between "
                        "(base.foot_gusset); envelope 130 x 50 x 100", ["base.foot_gusset_s", "base.foot_gusset_t", "base.foot_gusset_height",
                        "frame_upper.foot_plate_thickness", "jackscrew.angle"])
            gu["neighbours"] = [nb(f"frame_upper_{x}", "C", "leg on the tube side face"), nb(f"foot_plate_{x}", "C", "leg on the foot plate")]
            gu["z_rule"] = {"z_min": "frame_upper.foot_plate_thickness", "z_max": "frame_upper.foot_plate_thickness + base.foot_gusset_height"}
            gu["plan_poly"] = rect("base.foot_gusset_s[0]", "base.foot_gusset_s[1]", t0, t1, i)
            gu["printed"] = True
            gu["material"] = "base.foot_gusset_material"
            gu["print_orientation"] = "base.foot_gusset_print_orientation"
            out_rows.append(gu)
    else:
        out_rows.append(r)
sn = common("stand_node", "stand_node", "stand node pad (welded)", "steel pad 120 x 120 x 8 welded across the node tops under the drill axis (base.stand_node); "
            "the collet stand bolts to it", ["base.stand_node_size", "base.stand_node_tol"])
sn["tol"] = "base.stand_node_tol"
sn["neighbours"] = [nb("base_member_c", "C", "welded on C's top"), nb("base_member_a", "C", "welded on A's top"), nb("base_member_b", "C", "welded on B's top"),
                    nb("receiver", "N", "placeholder (Sean): collet stand on the pad"), nb("receiver_shoulder", "N", "placeholder (Sean)")]
sn["z_rule"] = {"z_min": "0", "z_max": "base.stand_node_size[2]"}
sn["plan_poly"] = [[["0 - base.stand_node_size[0] / 2", "0 - base.stand_node_size[1] / 2"], ["base.stand_node_size[0] / 2", "0 - base.stand_node_size[1] / 2"],
                    ["base.stand_node_size[0] / 2", "base.stand_node_size[1] / 2"], ["0 - base.stand_node_size[0] / 2", "base.stand_node_size[1] / 2"]]]
out_rows.append(sn)
Dr["rows"] = out_rows
Dr["delete"] = [d for d in Dr["delete"]]
for d in Dr["delete"]:
    if d["reason"] != "superseded, Detail 12.4 R2":
        d["reason"] = "deleted, Design Notes 28" if d["id"].startswith("receiver_") else "superseded, Detail 12.4 R2"
ROWS_F.write_text(head_rows.rstrip("\n") + " Amendment: free-standing 2026-12-07 (free_base.py): base arms steel SHS welded star, column_foot rows with "
                  "bolts keys, foot flange bars, printed foot gussets, stand node pad; floor anchors and printed node brackets removed.\n"
                  + yaml.safe_dump(clean(Dr), sort_keys=False, width=200, allow_unicode=True), encoding="utf-8")
say("patched", OVL_F.name, ROWS_F.name, len(out_rows), "rows")

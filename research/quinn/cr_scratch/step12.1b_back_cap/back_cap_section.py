"""Step 12.1b sub-step 3c: back cap concept, member table, C1 retention, 2D section.

Frame: z_F = 0 at the back cap aft face, +Z aft (up), tip at z_F -928.5.
Section plane: YZ, through the drill axis. +r = theta 90 (motor azimuth),
-r = theta 270 (jack screw azimuth). Vertices are (r, z_F), r signed.

Importable data: MEMBERS (member table), INTERFACES (named overlapping pairs),
c1_retention(), member_table(). build_figure() returns (fig, registry) and
does not save. Run as a script to save PNG and JSON and run the self checks.
Scope (R14): the project ends at the output spider; below its lower face is
another developer's work and is drawn as a reference outline only.
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OFF = -100.5349  # STEP z -> z_F (DERIVED, fit r6 H7)

# ---------------------------------------------------------------- geometry
def R(r0, r1, z0, z1):
    return [(r0, z0), (r1, z0), (r1, z1), (r0, z1)]

def neg(poly):
    return [(-r, z) for r, z in poly]

M = []  # member list

def add(name, kind, polys, *, cat, mat, face, tag, src, label, mirror=True,
        external=False, circles=None, groove=None, tooth_face=None):
    """polys: list of (kind, vertices) drawn on +r (or given sign); mirrored to -r when mirror."""
    pl = []
    for k, v in polys:
        pl.append((k, v))
        if mirror:
            pl.append((k, neg(v)))
    cl = []
    for c in (circles or []):
        cl.append(c)
        if mirror:
            cl.append(((-c[0][0], c[0][1]), c[1]))
    M.append(dict(member=name, kind=kind, polys=pl, circles=cl, category=cat,
                  material=mat, face=face, tag=tag, source=src, label=label,
                  external=external, mirror=mirror, tooth_face=tooth_face,
                  groove=groove))

# ---- key values
Z_AFT, Z_UND = 0.0, -128.5             # R8 DECLARED
WALL = 12.0                            # R8 DECLARED
CORE = (-114.30, -14.20)               # fit r6 H7 (MEASURED core 100.10 + offset)
R_CAP, R_BORE, R_SHOULDER = 118.0, 110.0, 103.0
# output stage (STEP z + OFF)
O_HUB = (-0.765 + OFF, 12.23 + OFF)    # -101.30 to -88.30
O_TEETH = (12.235 + OFF, 28.235 + OFF) # -88.30 to -72.30
I_TEETH = (44.335 + OFF, 60.335 + OFF) # -56.20 to -40.20
I_HUB = (60.335 + OFF, 73.335 + OFF)   # -40.20 to -27.20
r2 = lambda x: round(x, 2)
O_HUB = tuple(map(r2, O_HUB)); O_TEETH = tuple(map(r2, O_TEETH))
I_TEETH = tuple(map(r2, I_TEETH)); I_HUB = tuple(map(r2, I_HUB))

MAT_AL = "6061-T6 Al (ASSUMED, fit r6 densities)"
MAT_CF = "CF-PC print (DECLARED, standing fact)"
MAT_BR = "sintered bronze (ASSUMED)"
MAT_ST = "steel (ASSUMED)"
MAT_PTFE = "PTFE (DECLARED, fit r6 H7)"

# ---- cap
add("Back cap cup", "tube", [
        ("tube", R(R_BORE, R_CAP, Z_UND, I_TEETH[1])),         # side wall, bore 220
        ("tube", R(R_SHOULDER, R_CAP, I_TEETH[1], -WALL)),     # side wall, bore 206, shoulder at -40.20
        ("plate", R(6.0, R_CAP, -WALL, Z_AFT)),                # aft end wall, rod bore 12
    ],
    cat=["cap", "grounded"], mat=MAT_AL,
    face="aft face z_F 0 on flange underside; shoulder z_F -40.20 on input ring top; bore Ø220 on ring ODs",
    tag="DECLARED (R8 OD 236 x 128.5, walls 12); DERIVED (shoulder)", src="R8; this file",
    label="Back cap cup OD 236, bore Ø220 / Ø206, aft wall 12")
add("Bottom plate (socket plate)", "plate", [
        ("plate", R(70.5, R_BORE, -118.5, -116.5)),            # socket floor
        ("plate", R(76.3, R_BORE, Z_UND, -118.5)),             # socket wall
    ],
    cat=["cap"], mat=MAT_AL,
    face="spigot OD Ø220 in cup bore; top face z_F -116.5 under PTFE washer and lower spacer",
    tag="DECLARED (12 thick = R8 end wall)", src="R8; fit r6 H7",
    label="Bottom plate 12 thick, bore Ø141")
add("Outer barrel socket bond", "socket", [("socket", R(76.20, 76.30, Z_UND, -118.5))],
    cat=["socket"], mat="structural epoxy (ASSUMED)",
    face="barrel OD on socket bore; barrel top end on floor underside z_F -118.5",
    tag="DECLARED", src="handoff Joints row; R12",
    label="Socket Ø152.60 x 10, bonded")
add("Socket dowels 6 x Ø4", "bolt", [("bolt", R(73.5, R_CAP, -125.5, -121.5))],
    cat=["socket", "cap"], mat=MAT_ST,
    face="dowel shank in cup wall, bottom plate and outer barrel wall at z_F -123.5",
    tag="DECLARED", src="handoff Joints row (6 x Ø4 at z_F -123.5)",
    label="Dowels 6 x Ø4 at z -123.5")
add("Outer barrel", "tube", [("tube", R(73.025, 76.20, -150.0, -118.5))],
    cat=["socket"], mat="Al tube (ASSUMED, R7)",
    face="top end on socket floor underside z_F -118.5; OD on socket bore",
    tag="DECLARED (R7 152.40 / 146.05)", src="R7; handoff Barrels",
    label="Outer barrel 152.40 / 146.05")
add("PTFE sleeve", "sleeve", [("sleeve", R(69.85, 73.025, -150.0, -118.5))],
    cat=["ptfe_sleeve_end"], mat="PTFE (DECLARED, R7)",
    face="top end face z_F -118.5 on socket floor underside, r 70.5 to 73.03; bonded in outer barrel",
    tag="DECLARED (R7 1/8 wall)", src="R7",
    label="PTFE sleeve 3.175 wall, top end z -118.5")

# ---- PSRU core
add("Output spider", "plate", [
        ("plate", R(10.0, 84.0, CORE[0], -102.30)),
        ("plate", R(0.0, 10.0, CORE[0], -113.30)),
    ],
    cat=["spider_out", "spider_barrel_joint", "iris_output_path"], mat=MAT_CF,
    face="lower face z_F -114.30: interface: other developer (R14); r 70.5 to 84 on bottom shim",
    tag="DECLARED (disc Ø168 x 12, new part)", src="intake (Ø168 MEASURED); R14",
    label="Output spider Ø168 x 12; lower face: interface: other developer")
add("Bottom shim", "washer", [("washer", R(70.5, 84.0, -114.50, CORE[0]))],
    cat=["thrust_washer", "sun_stop"], mat=MAT_ST,
    face="spider underside z_F -114.30 on shim; shim on PTFE washer",
    tag="DECLARED (0.20, ground at assembly)", src="Topologist ruling (float <= 0.05)",
    label="Bottom shim 0.20")
add("Bottom PTFE thrust washer", "washer", [("washer", R(70.5, 84.0, -116.5, -114.5))],
    cat=["thrust_washer", "sun_stop"], mat=MAT_PTFE,
    face="washer underside on bottom plate top z_F -116.5",
    tag="DECLARED", src="fit r6 H7, chain (ii)", label="PTFE washer 2.0, r 70.5-84")
add("Sun shaft lower bushing", "bushing", [("bushing", R(7.4, 10.0, -113.30, -102.30))],
    cat=["bearing"], mat=MAT_BR,
    face="bore Ø14.8 on sun shaft journal; OD Ø20 pressed in output spider",
    tag="DECLARED", src="this file", label="Bushing Ø14.8 / Ø20 x 11")
add("Sun thrust washer 1.0", "washer", [("washer", R(7.5, 16.0, -102.30, -101.30))],
    cat=["thrust_washer", "sun_stop"], mat=MAT_BR,
    face="output sun hub bottom z_F -101.30 on washer; washer on output spider top z_F -102.30 (sun -Z stop)",
    tag="DECLARED", src="Loftsman r6 5a; R8 integration", label="Sun washer 1.0, r 7.5-16")
add("Sun shaft (COMPOUND001)", "shaft", [
        ("shaft", R(0.0, 7.4, -113.25, -63.0)),
        ("shaft", R(0.0, 12.4, -63.0, -36.20)),
        ("shaft", R(4.0, 12.4, -36.20, I_HUB[1])),
        ("shaft", R(4.0, 7.4, I_HUB[1], -19.20)),
    ],
    cat=["sun_shaft"], mat="steel 4140 (ASSUMED)",
    face="Ø14.8 journals in two bushings; hex socket 8 A/F x 17, floor z_F -36.20",
    tag="MEASURED (Ø14.8 / Ø24.8, z -113.25 to -19.20)", src="carrier_profile.json COMPOUND001; fit r6 H7",
    label="Sun shaft Ø14.8 / Ø24.8, top z -19.20")
add("Rod hex (slip joint)", "rod", [("rod", R(0.0, 4.0, -34.20, -19.20))],
    cat=["slip_joint"], mat="4140 (DECLARED, R9)",
    face="hex flats on socket flats, 8 A/F, axially free, floor gap 2.0",
    tag="DECLARED", src="R9; fit r6 H6", label="Hex 8 A/F x 15 in socket x 17")
add("Rod", "rod", [("rod", R(0.0, 4.0, -19.20, 31.91))],
    cat=["iris_input"], mat="4140 (DECLARED, R9)",
    face="Ø12 clear bores, 2.0 radial; Ø8 H7 seat in iris flange hub",
    tag="DECLARED (Ø8, 66.11 overall)", src="R9; fit r6 H6", label="Rod Ø8, top z 31.91")
add("Output sun 20T", "gear", [
        ("gear", R(7.5, 16.0, O_HUB[0], O_HUB[1])),
        ("gear", R(7.5, 22.0, O_TEETH[0], O_TEETH[1])),
    ],
    cat=["sun_out"], mat=MAT_CF,
    face="bore Ø15 on shaft (bonded + Ø3 cross pin, ASSUMED); hub bottom on 1.0 washer",
    tag="MEASURED", src="psru_gears.json", label="Output sun 20T, tip Ø44, face 16")
op = 60.0  # output planet centre radius, theta 270 -> drawn at -r
add("Output planet 40T (theta 270)", "gear", [
        ("gear", neg(R(op - 29.4, op - 9.8, O_HUB[0], O_HUB[1]))),
        ("gear", neg(R(op + 9.8, op + 29.4, O_HUB[0], O_HUB[1]))),
        ("gear", neg(R(op - 41.16, op - 9.8, O_TEETH[0], O_TEETH[1]))),
        ("gear", neg(R(op + 9.8, op + 41.16, O_TEETH[0], O_TEETH[1]))),
    ], mirror=False,
    cat=["planet_out"], mat=MAT_CF,
    face="bore Ø19.6 on pin journal; hub bottom on lower washer; top face on upper washer",
    tag="MEASURED", src="psru_gears.json", label="Output planet 40T x3, tip Ø82.3, r 60")
add("Output ring 100T", "gear", [("gear", R(97.5, R_BORE, O_TEETH[0], O_TEETH[1]))],
    cat=["ring_out", "grounded"], mat=MAT_CF,
    face="OD Ø220 in cup bore; top on mid spacer; bottom on lower spacer",
    tag="MEASURED", src="psru_gears.json", label="Output ring 100T, OD 220, face 16")
add("Lower ring spacer", "tube", [("tube", R(R_SHOULDER, R_BORE, -116.5, O_TEETH[0]))],
    cat=["ring_axial"], mat=MAT_AL,
    face="bottom on bottom plate top z_F -116.5; top on output ring bottom z_F -88.30",
    tag="DECLARED", src="this file", label="Lower spacer r 103-110 x 28.2")
add("Mid ring spacer", "tube", [("tube", R(R_SHOULDER, R_BORE, I_TEETH[0], O_TEETH[1]))],
    cat=["ring_axial"], mat=MAT_AL,
    face="between output ring top z_F -72.30 and input ring bottom z_F -56.20",
    tag="DECLARED", src="this file", label="Mid spacer r 103-110 x 16.1")
add("Ring pins 2 x 3 x Ø4 (theta 90/210/330)", "bolt", [
        ("bolt", R(106.0, R_CAP, -82.30, -78.30)),
        ("bolt", R(106.0, R_CAP, -50.20, -46.20)),
    ], mirror=False,
    cat=["ring_antirotation"], mat=MAT_ST,
    face="radial pin through cup wall, 4 deep into ring OD, mid-face of each ring",
    tag="DECLARED", src="this file", label="Ring pins Ø4, 3 per ring")
add("Input sun 60T", "gear", [
        ("gear", R(12.5, 32.5, I_HUB[0], I_HUB[1])),
        ("gear", R(12.5, 62.0, I_TEETH[0], I_TEETH[1])),
    ],
    cat=["sun_in"], mat=MAT_CF,
    face="bore Ø25 on shaft Ø24.8 (bonded, ASSUMED); hub top on bushing flange z_F -27.20",
    tag="MEASURED", src="psru_gears.json", label="Input sun 60T, tip Ø124")
ip = 80.0  # input planet centre radius, theta 90 -> +r
add("Input planet 20T (theta 90)", "gear", [
        ("gear", R(ip - 15.52, ip - 7.275, I_HUB[0], I_HUB[1])),
        ("gear", R(ip + 7.275, ip + 15.52, I_HUB[0], I_HUB[1])),
        ("gear", R(ip - 21.34, ip - 7.275, I_TEETH[0], I_TEETH[1])),
        ("gear", R(ip + 7.275, ip + 21.34, I_TEETH[0], I_TEETH[1])),
    ], mirror=False,
    cat=["planet_in"], mat=MAT_CF,
    face="bore Ø14.55 on pin journal; hub top on upper washer; bottom face on lower washer",
    tag="MEASURED", src="psru_gears.json", label="Input planet 20T x5, tip Ø42.7, r 80")
add("Input ring 100T", "gear", [("gear", R(97.5, R_BORE, I_TEETH[0], I_TEETH[1]))],
    cat=["ring_in", "grounded"], mat=MAT_CF,
    face="OD Ø220 in cup bore; top z_F -40.20 on cup shoulder; bottom on mid spacer",
    tag="MEASURED", src="psru_gears.json", label="Input ring 100T, OD 220, face 16")
add("Input spider", "plate", [
        ("plate", R(9.0, 96.0, -26.20, CORE[1])),
        ("plate", R(6.0, 9.0, -18.70, CORE[1])),
    ],
    cat=["spider_in"], mat=MAT_CF,
    face="counterbore Ø18 on bushing; top z_F -14.20 on aft PTFE washer; Ø12 rod bore",
    tag="DECLARED (disc Ø192 x 12, new part)", src="intake (Ø192 MEASURED)",
    label="Input spider Ø192 x 12 (free carrier)")
add("Input spider bushing (flanged)", "bushing", [
        ("bushing", R(7.4, 9.0, -26.20, -19.20)),
        ("bushing", R(7.4, 20.0, I_HUB[1], -26.20)),
    ],
    cat=["bearing", "sun_stop"], mat=MAT_BR,
    face="flange underside on input sun hub top z_F -27.20 (sun +Z stop); bore on Ø14.8 journal",
    tag="DECLARED", src="fit r6 chain (iv)", label="Flanged bushing Ø14.8 / Ø18, flange Ø40 x 1")
add("Aft PTFE thrust washer", "washer", [("washer", R(8.0, 30.0, CORE[1], -12.20))],
    cat=["thrust_washer", "sun_stop"], mat=MAT_PTFE,
    face="input spider top z_F -14.20 on washer", tag="DECLARED",
    src="fit r6 H7; Loftsman r6 5a", label="PTFE washer 2.0, r 8-30")
add("Aft shim", "washer", [("washer", R(8.0, 30.0, -12.20, -12.05))],
    cat=["thrust_washer", "sun_stop"], mat=MAT_ST,
    face="shim on PTFE; 0.05 float to aft wall underside z_F -12.00",
    tag="DECLARED (0.15, ground at assembly)", src="Topologist ruling (float <= 0.05)",
    label="Aft shim 0.15, float 0.05")

# ---- output planet pin and retention (theta 270, -r)
def ring_rects(c, ri, ro, z0, z1):
    return [R(c - ro, c - ri, z0, z1), R(c + ri, c + ro, z0, z1)]
add("Output planet pin", "shaft", [
        ("shaft", neg(R(op - 8.0, op + 8.0, -112.30, -102.30))),
        ("shaft", neg(R(op - 9.8, op + 9.8, -102.30, -71.10))),
    ], mirror=False,
    cat=["planet_retention_out"], mat=MAT_ST,
    face="shank Ø16 H7/p6 in spider; journal Ø19.6 g6 in planet bore H7",
    tag="DECLARED", src="this file (C1)", label="Pin Ø19.6 g6 / Ø16 p6")
add("Output planet lower thrust washer", "washer",
    [("washer", neg(v)) for v in ring_rects(op, 9.9, 20.0, -102.30, O_HUB[0])], mirror=False,
    cat=["thrust_washer", "planet_retention_out"], mat=MAT_BR,
    face="-Z: planet hub bottom z_F -101.30 on washer; washer on spider top z_F -102.30",
    tag="DECLARED", src="this file (C1)", label="Planet washer Ø40 / Ø19.8 x 1.0")
add("Output planet upper thrust washer", "washer",
    [("washer", neg(v)) for v in ring_rects(op, 9.9, 14.0, O_TEETH[1], -71.30)], mirror=False,
    cat=["thrust_washer", "planet_retention_out"], mat=MAT_BR,
    face="+Z: planet top face z_F -72.30 on washer; washer on retainer underside z_F -71.10",
    tag="DECLARED", src="this file (C1)", label="Planet washer Ø28 / Ø19.8 x 1.0")
add("Output planet retainer + M5", "bolt", [
        ("washer", neg(R(op - 14.0, op + 14.0, -71.10, -69.10))),
        ("bolt", neg(R(op - 4.25, op + 4.25, -69.10, -64.10))),
        ("bolt", neg(R(op - 2.5, op + 2.5, -79.10, -71.10))),
    ], mirror=False,
    cat=["planet_retention_out"], mat=MAT_ST,
    face="retainer Ø28 x 2 clamped on pin top z_F -71.10 by M5 SHCS",
    tag="DECLARED", src="this file (C1)", label="Retainer Ø28 x 2 + M5")

# ---- input planet pin and retention (theta 90, +r)
add("Input planet pin", "shaft", [
        ("shaft", R(ip - 6.0, ip + 6.0, -26.20, -16.20)),
        ("shaft", R(ip - 7.275, ip + 7.275, -57.40, -26.20)),
    ], mirror=False,
    cat=["planet_retention_in"], mat=MAT_ST,
    face="shank Ø12 H7/p6 in input spider; journal Ø14.55 g6 in planet bore H7",
    tag="DECLARED", src="this file (C1)", label="Pin Ø14.55 g6 / Ø12 p6")
add("Input planet upper thrust washer", "washer",
    [("washer", v) for v in ring_rects(ip, 7.4, 15.0, I_HUB[1], -26.20)], mirror=False,
    cat=["thrust_washer", "planet_retention_in"], mat=MAT_BR,
    face="+Z: planet hub top z_F -27.20 on washer; washer on spider underside z_F -26.20",
    tag="DECLARED", src="this file (C1)", label="Planet washer Ø30 / Ø14.8 x 1.0")
add("Input planet lower thrust washer", "washer",
    [("washer", v) for v in ring_rects(ip, 7.4, 11.0, -57.20, I_TEETH[0])], mirror=False,
    cat=["thrust_washer", "planet_retention_in"], mat=MAT_BR,
    face="-Z: planet bottom face z_F -56.20 on washer; washer on retainer top z_F -57.40",
    tag="DECLARED", src="this file (C1)", label="Planet washer Ø22 / Ø14.8 x 1.0")
add("Input planet retainer + M4", "bolt", [
        ("washer", R(ip - 11.0, ip + 11.0, -59.40, -57.40)),
        ("bolt", R(ip - 3.5, ip + 3.5, -63.40, -59.40)),
        ("bolt", R(ip - 2.0, ip + 2.0, -57.40, -49.40)),
    ], mirror=False,
    cat=["planet_retention_in"], mat=MAT_ST,
    face="retainer Ø22 x 2 clamped on pin bottom z_F -57.40 by M4 SHCS",
    tag="DECLARED", src="this file (C1)", label="Retainer Ø22 x 2 + M4")

# ---- flange, bolts, bevels, race, iris flange
add("Drill flange + drill bevel 96T (teeth down)", "bevel", [
        ("plate", R(6.0, 168.32, 0.0, 12.0)),
        ("plate", R(118.0, 124.0, -4.0, 0.0)),
        ("bevel", [(138.67, 0.0), (168.32, 0.0), (168.32, -5.91), (138.67, -10.50)]),
    ],
    cat=["flange", "cap_flange_joint"], mat="6061-T6 Al (ASSUMED; Loftsman 3d names it)",
    face="underside z_F 0 on cap aft face; pilot Ø236 H7 x 4 on cap OD; back face z_F 12 V groove",
    tag="DERIVED (Loftsman r6 s3)", src="handoff H1, H8", label="Drill flange + bevel 96T m3.5 OD 337.15",
    groove=[(143.5, 12.0), (151.0, 4.5), (158.5, 12.0)],
    tooth_face=((138.67, -10.50), (168.32, -5.91)))
add("Flange bolts 12 x M6 SHCS", "bolt", [
        ("bolt", R(71.005 - 5.0, 71.005 + 5.0, 12.0, 18.0)),
        ("bolt", R(71.005 - 3.0, 71.005 + 3.0, -10.0, 12.0)),
    ],
    cat=["cap_flange_joint"], mat="steel 12.9 (ASSUMED)",
    face="head underside on flange top z_F 12; thread in cap aft wall, 10 deep",
    tag="DECLARED", src="handoff H8 (PCD 142.01, 0 + 30n deg)", label="12 x M6 on PCD 142.01")
add("Race balls 74 x 12.7", "ball", [], circles=[((151.0, 13.48), 6.35)],
    cat=["bearing", "iris_input"], mat="steel balls (DECLARED, H5)",
    face="V flanks on drill bevel back; R 6.40 arc on iris bevel underside",
    tag="DECLARED; DERIVED", src="handoff H5", label="Race 74 x Ø12.7 on Ø302")
add("Iris bevel 96T (teeth up)", "bevel", [
        ("plate", R(137.0, 168.32, 15.91, 27.91)),
        ("plate", R(114.0, 137.0, 15.91, 23.91)),
        ("bevel", [(138.67, 27.91), (168.32, 27.91), (168.32, 33.82), (138.67, 38.41)]),
    ],
    cat=["iris_input"], mat="6061-T6 Al (ASSUMED; Loftsman 3d names it)",
    face="underside z_F 15.91 arc groove on balls; ledge top z_F 23.91 under iris flange",
    tag="DERIVED (Loftsman r6 s3)", src="handoff H2", label="Iris bevel 96T m3.5 OD 337.15",
    groove=None, tooth_face=((168.32, 33.82), (138.67, 38.41)))
add("Iris flange", "plate", [
        ("plate", R(4.0, 126.0, 23.91, 31.91)),
        ("plate", R(4.0, 15.0, 15.91, 23.91)),
    ],
    cat=["iris_input"], mat=MAT_AL,
    face="disc underside on iris bevel ledge r 114-126; hub bore Ø8 H7 on rod",
    tag="DERIVED (Loftsman r6 s3); DECLARED hub", src="handoff H2, H6", label="Iris flange Ø252 x 8, hub Ø30")
add("Rod cross pin Ø3", "bolt", [("bolt", R(-15.0, 15.0, 18.41, 21.41))], mirror=False,
    cat=["iris_input"], mat="hardened steel dowel (DECLARED)",
    face="pin through hub boss and rod at z_F 19.91", tag="DECLARED", src="handoff H6",
    label="Cross pin Ø3 at z 19.91")

# ---- external: pinions, box, motors, ring, screw (theta 90 at +r, theta 270 at -r)
def pinion(zc):
    return [(137.72, zc - 27.19), (168.83, zc - 33.0), (168.83, zc + 33.0), (137.72, zc + 27.19)]
for nm, zc, lab in (("Drill pinion 16T", -32.0, "Drill pinion 16T m3.5, axis z -32"),
                    ("Iris pinion 16T", 59.91, "Iris pinion 16T m3.5, axis z 59.91")):
    add(nm, "pinion", [("pinion", pinion(zc)), ("tube", R(168.83, 177.33, zc - 15, zc + 15))],
        mirror=False, external=True, cat=["external"], mat="steel (ASSUMED)",
        face="hub face r 177.33 on inner bushing flange", tag="DERIVED", src="handoff H3; fit r6 (A)",
        label=lab)
    add(nm.split()[0] + " stub shaft Ø12", "shaft", [("shaft", R(137.72, 230.83, zc - 6, zc + 6))],
        mirror=False, external=True, cat=["external"], mat=MAT_ST,
        face="journals in two bushings", tag="DECLARED", src="fit r6 (A) item 2",
        label=nm.split()[0] + " stub shaft Ø12")
    for bn, rc, fl in (("inner", 183.83, (177.33, 178.83)), ("outer", 213.83, (207.33, 208.83))):
        add(f"{nm.split()[0]} {bn} bushing", "bushing", [
                ("bushing", R(rc - 5, rc + 5, zc + 6, zc + 8)),
                ("bushing", R(rc - 5, rc + 5, zc - 8, zc - 6)),
                ("bushing", R(fl[0], fl[1], zc + 6, zc + 11)),
                ("bushing", R(fl[0], fl[1], zc - 11, zc - 6)),
            ], mirror=False, external=True, cat=["external", "bearing"], mat=MAT_BR,
            face="bore Ø12 on stub shaft; OD Ø16 in plate", tag="DECLARED", src="fit r6 (A) item 2",
            label=f"{nm.split()[0]} {bn} bushing Ø12/Ø16 x 10")
    add(nm.split()[0] + " jaw coupling", "shaft", [("shaft", R(220.83, 250.83, zc - 12.5, zc + 12.5))],
        mirror=False, external=True, cat=["external"], mat="Al / elastomer (ASSUMED)",
        face="stub shaft to motor shaft", tag="DECLARED", src="fit r6 (A) item 2",
        label=nm.split()[0] + " coupling Ø25 x 30")

def split_plate(r0, r1, z0, z1, holes):
    out, z = [], z0
    for a, b in sorted(holes):
        out.append(R(r0, r1, z, a)); z = b
    out.append(R(r0, r1, z, z1))
    return out
for nm, r0, r1, holes, lab in (
        ("Inner bushing plate", 178.83, 188.83, [(-40.0, -24.0), (51.91, 67.91)], "Inner bushing plate 10"),
        ("Outer bushing plate", 208.83, 218.83, [(-40.0, -24.0), (51.91, 67.91)], "Outer bushing plate 10"),
        ("Motor plate", 251.83, 257.83, [(-51.05, -12.95), (48.91, 70.91)], "Motor plate 6, face r 257.83")):
    add(nm, "plate", [("plate", v) for v in split_plate(r0, r1, -76.0, 84.06, holes)],
        mirror=False, external=True, cat=["external"], mat=MAT_AL,
        face="bottom on ring lobe top z_F -76; side plates at x ±30 (beyond plane)",
        tag="DECLARED", src="fit r6 (A) item 2", label=lab)
add("NEMA 23 body", "motor", [("motor", R(257.83, 333.83, -60.6, -3.4))], mirror=False, external=True,
    cat=["external"], mat="motor", face="face on motor plate", tag="DECLARED (R5)", src="handoff H4",
    label="NEMA 23 57.2 sq x 76")
add("NEMA 17 body", "motor", [("motor", R(257.83, 305.83, 38.76, 81.06))], mirror=False, external=True,
    cat=["external"], mat="motor", face="face on motor plate", tag="DECLARED (R5)", src="handoff H4",
    label="NEMA 17 42.3 sq x 48")
add("Lift ring + lobe", "plate", [("plate", R(130.0, 262.0, -88.0, -76.0)),
                                  ("plate", neg(R(130.0, 230.0, -88.0, -76.0)))],
    mirror=False, external=True, cat=["external"], mat=MAT_AL,
    face="lobe top z_F -76 under support box", tag="DECLARED", src="fit r6 H4, (A)",
    label="Lift ring 12, lobe to r 262")
add("Nut housing Ø50 (theta 270)", "tube", [("tube", neg(R(180.0, 230.0, -97.0, -67.0)))],
    mirror=False, external=True, cat=["external"], mat=MAT_AL, face="in ring nut lobe",
    tag="DECLARED", src="fit r6 H4", label="Nut housing Ø50 at r 205")
add("Jack screw Tr12 (theta 270)", "rod", [("rod", neg(R(199.0, 211.0, -150.0, 100.0)))],
    mirror=False, external=True, cat=["external"], mat=MAT_ST, face="nut in housing",
    tag="DECLARED", src="handoff H4", label="Jack screw Tr12 at r 205")

# Named interfaces: pairs allowed to overlap in r-z (contact, mesh, press, pass-through)
INTERFACES = {
    frozenset(p): f for p, f in [
        (("Socket dowels 6 x Ø4", "Back cap cup"), "dowel in cup wall"),
        (("Socket dowels 6 x Ø4", "Bottom plate (socket plate)"), "dowel in plate"),
        (("Socket dowels 6 x Ø4", "Outer barrel"), "dowel in barrel wall"),
        (("Socket dowels 6 x Ø4", "Outer barrel socket bond"), "dowel through bond line"),
        (("Flange bolts 12 x M6 SHCS", "Drill flange + drill bevel 96T (teeth down)"), "shank in Ø6.3"),
        (("Flange bolts 12 x M6 SHCS", "Back cap cup"), "M6 thread in aft wall"),
        (("Output sun 20T", "Output planet 40T (theta 270)"), "mesh"),
        (("Output ring 100T", "Output planet 40T (theta 270)"), "mesh"),
        (("Input sun 60T", "Input planet 20T (theta 90)"), "mesh"),
        (("Input ring 100T", "Input planet 20T (theta 90)"), "mesh"),
        (("Ring pins 2 x 3 x Ø4 (theta 90/210/330)", "Back cap cup"), "pin in cup wall"),
        (("Ring pins 2 x 3 x Ø4 (theta 90/210/330)", "Output ring 100T"), "pin in ring OD"),
        (("Ring pins 2 x 3 x Ø4 (theta 90/210/330)", "Input ring 100T"), "pin in ring OD"),
        (("Output planet pin", "Output spider"), "press shank"),
        (("Output planet retainer + M5", "Output planet pin"), "M5 in pin"),
        (("Input planet pin", "Input spider"), "press shank"),
        (("Input planet retainer + M4", "Input planet pin"), "M4 in pin"),
        (("Rod cross pin Ø3", "Iris flange"), "pin in hub"),
        (("Rod cross pin Ø3", "Rod"), "pin in rod"),
        (("Drill pinion 16T", "Drill flange + drill bevel 96T (teeth down)"), "drill mesh"),
        (("Iris pinion 16T", "Iris bevel 96T (teeth up)"), "iris mesh"),
        (("Drill pinion 16T", "Drill stub shaft Ø12"), "pinion on shaft"),
        (("Iris pinion 16T", "Iris stub shaft Ø12"), "pinion on shaft"),
        (("Drill stub shaft Ø12", "Drill jaw coupling"), "shaft in coupling"),
        (("Iris stub shaft Ø12", "Iris jaw coupling"), "shaft in coupling"),
        (("Lift ring + lobe", "Nut housing Ø50 (theta 270)"), "housing in lobe"),
        (("Jack screw Tr12 (theta 270)", "Nut housing Ø50 (theta 270)"), "screw through nut"),
        (("Jack screw Tr12 (theta 270)", "Lift ring + lobe"), "screw through lobe bore"),
        (("Race balls 74 x 12.7", "Drill flange + drill bevel 96T (teeth down)"), "ball in V groove (groove cut drawn)"),
        (("Race balls 74 x 12.7", "Iris bevel 96T (teeth up)"), "ball in arc groove"),
    ]}

# Reference outline below the spider face (R14): not a member, not checked
REFERENCE = dict(name="Inner barrel and iris drive: other developer (R14)",
                 poly=R(-69.85, 69.85, -150.0, CORE[0]))

# ---------------------------------------------------------------- table
def member_table():
    rows = []
    for m in M:
        vs = [p for _, v in m["polys"] for p in v] + \
             [(c[0][0] + s * c[1], c[0][1] + t * c[1]) for c in m["circles"] for s in (-1, 1) for t in (-1, 1)]
        zs = [z for _, z in vs]
        if m["mirror"]:
            rs = [abs(r) for r, _ in vs if r >= 0]
        else:
            rs = [abs(r) for r, _ in vs]
        if any(min(p[0] for p in v) < 0 < max(p[0] for p in v) for _, v in m["polys"]):
            rs.append(0.0)  # polygon crosses the axis
        rows.append(dict(member=m["member"], category=m["category"], external=m["external"],
                         z_band=[round(min(zs), 2), round(max(zs), 2)],
                         r_band=[round(min(rs), 2), round(max(rs), 2)],
                         material=m["material"], face=m["face"], tag=m["tag"], source=m["source"],
                         label=m["label"]))
    return rows

# ---------------------------------------------------------------- C1
def c1_retention(Fa_out=68.7, allow=None):
    """Planet retention faces, both directions. Minimum-material areas (ISO 286 H11/h11 on washers)."""
    allow = allow if allow is not None else 30.0  # MPa, CF-PC bearing (ASSUMED until Loftsman 3d)
    def ann(od_min, id_max):
        return math.pi / 4 * (od_min ** 2 - id_max ** 2)
    # washer ID 19.8 H11 (+0.13), OD 28 / 40 h11 (-0.13 / -0.16); planet bore 19.6
    rows = []
    for d, F, face, od, idm in (
        ("+Z", Fa_out, "planet top face z_F -72.30 / upper washer Ø28 / retainer underside z_F -71.10", 28.0 - 0.13, 19.8 + 0.13),
        ("-Z", Fa_out, "planet hub bottom z_F -101.30 / lower washer Ø40 / spider top z_F -102.30", min(40.0 - 0.16, 58.8), 19.8 + 0.13)):
        A = ann(od, idm)
        rows.append(dict(stage="output", planets=3, dir=d, F=Fa_out, face=face, A=round(A, 1),
                         p=round(F / A, 4), allow=allow, ok=F / A <= allow))
    # input: free carrier. Axial = gravity + mesh drag (per-mesh, net 0 on planet)
    m_in = 23691.8e-9 * 1250  # kg, CF-PC 1250 (ASSUMED, fit r6)
    g = 9.81
    T_c = 0.10 * 206.0 * (2 / 3) * (0.030 ** 3 - 0.008 ** 3) / (0.030 ** 2 - 0.008 ** 2)  # PTFE mu 0.1 ASSUMED
    Ft = T_c / (5 * 2 * 0.080)
    Fa_mesh = Ft * math.tan(math.radians(21.5))
    F_in = m_in * g + Fa_mesh
    for d, face, od, idm in (
        ("+Z", "planet hub top z_F -27.20 / upper washer Ø30 / spider underside z_F -26.20", 30.0 - 0.13, 14.8 + 0.11),
        ("-Z", "planet bottom face z_F -56.20 / lower washer Ø22 / retainer top z_F -57.40", 22.0 - 0.13, 14.8 + 0.11)):
        A = ann(od, idm)
        rows.append(dict(stage="input", planets=5, dir=d, F=round(F_in, 3), face=face, A=round(A, 1),
                         p=round(F_in / A, 5), allow=allow, ok=F_in / A <= allow))
    # planet couple from equal and opposite per-mesh axial forces, output
    couple = Fa_out * 0.080
    extra = dict(m_in_kg=round(m_in, 4), T_c_drag_Nm=round(T_c, 3), Ft_in_N=round(Ft, 3),
                 Fa_in_mesh_N=round(Fa_mesh, 3), F_in_N=round(F_in, 3),
                 out_planet_couple_Nm=round(couple, 3), couple_pin_pair_N=round(couple / 0.029, 1),
                 out_pin_radial_N=round(2 * 10.62 / (0.020 * 3), 1),
                 out_bore_p_MPa=round(2 * 10.62 / (0.020 * 3) / (19.6 * 29.0), 3),
                 ring_axial_N=round(10.62 * 5 / 0.100 * math.tan(math.radians(21.5)), 1),
                 ring_torque_Nm=round(10.62 * 5, 2),
                 ring_pin_shear_N=round(10.62 * 5 / 0.110 / 3, 1),
                 ring_pin_tau_MPa=round(10.62 * 5 / 0.110 / 3 / (math.pi * 4), 2),
                 ring_pin_bearing_MPa=round(10.62 * 5 / 0.110 / 3 / 16.0, 2),
                 spacer_p_MPa=round(10.62 * 5 / 0.100 * math.tan(math.radians(21.5)) / (math.pi * (110 ** 2 - 103 ** 2)), 4),
                 pv_out_MPa_m_s=None)
    # PV, output planet upper face, actuation: sun rel cap -15 rpm, spider -2.5 rpm (Motor Designer)
    n_rel = (15.0 - 2.5) * 20 / 40  # rpm planet rel spider
    v = n_rel * 2 * math.pi / 60 * 0.012
    extra["planet_rel_rpm"] = n_rel
    extra["pv_out_MPa_m_s"] = round(rows[0]["p"] * v, 6)
    return rows, extra

# ---------------------------------------------------------------- figure
COL = dict(tube="#9fb4c7", plate="#8fa8bf", socket="#c97a2b", bolt="#555555", sleeve="#e7d36f",
           shaft="#6e6e8a", rod="#3d3d55", washer="#d9a441", bushing="#b5651d", gear="#7fb77e",
           motor="#a3a3a3", spigot="#7fb77e", bevel="#c0504d", pinion="#d98c3f", ball="#ffffff")

def _label_columns(ax, items, x_left, x_right, z_lo, z_hi, fs):
    for side, x in ((-1, x_left), (1, x_right)):
        its = sorted([it for it in items if (it[1][0] >= 0) == (side > 0)], key=lambda it: it[1][1])
        n = len(its)
        if not n:
            continue
        gap = min((z_hi - z_lo) / n, 7.0 if fs < 8 and (z_hi - z_lo) < 200 else (z_hi - z_lo) / n)
        ys = [min(max(it[1][1], z_lo), z_hi) for it in its]
        for _ in range(200):  # push apart to min spacing, keep inside range
            for i in range(1, n):
                if ys[i] - ys[i - 1] < gap:
                    ys[i] = ys[i - 1] + gap
            if ys[-1] > z_hi:
                ys[-1] = z_hi
                for i in range(n - 2, -1, -1):
                    if ys[i + 1] - ys[i] < gap:
                        ys[i] = ys[i + 1] - gap
            if ys[0] >= z_lo - 1e-9:
                break
            ys[0] = z_lo
        for i, (text, (ax_r, ax_z), member) in enumerate(its):
            ty = ys[i]
            t = ax.annotate(text, xy=(ax_r, ax_z), xytext=(x, ty), fontsize=fs, annotation_clip=False,
                            ha="left" if side > 0 else "right", va="center",
                            arrowprops=dict(arrowstyle="-", lw=0.4, color="#333333"))
            t.member = member

MIRRORED = set()
def _balance(items):
    """Flip anchors of mirrored members to -r so both label columns carry about half."""
    items = sorted(items, key=lambda it: it[1][1])
    out = []; nl = sum(1 for it in items if it[1][0] < 0); nr = len(items) - nl
    for text, (r, z), member in items:
        if member in MIRRORED and r > 0 and nl < nr:
            out.append((text, (-r, z), member)); nl += 1; nr -= 1
        else:
            out.append((text, (r, z), member))
    return out

def _anchor(m):
    # anchor on the first polygon's centroid; mirrored members anchor on +r unless planet at -r
    k, v = m["polys"][0] if m["polys"] else (None, None)
    if v is None:
        c = m["circles"][0]
        return c[0]
    if m["member"].startswith("Back cap cup"):
        v = m["polys"][2][1]  # aft wall
        return (90.0, -6.0)
    if m["member"] == "Output spider":
        return (40.0, -114.30)
    r = sum(p[0] for p in v) / len(v); z = sum(p[1] for p in v) / len(v)
    return (r, z)

def build_figure():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon, Circle, Rectangle
    fig = plt.figure(figsize=(20, 13))
    axF = fig.add_axes([0.04, 0.60, 0.92, 0.34])
    axZ = fig.add_axes([0.31, 0.04, 0.38, 0.50])
    registry = []
    for ax, panel in ((axF, "full"), (axZ, "zoom")):
        for m in M:
            for k, v in m["polys"]:
                axis_aligned = len(v) == 4 and all(
                    (abs(v[i][0] - v[(i + 1) % 4][0]) < 1e-9) or (abs(v[i][1] - v[(i + 1) % 4][1]) < 1e-9) for i in range(4))
                if axis_aligned:
                    rs = [p[0] for p in v]; zs = [p[1] for p in v]
                    patch = Rectangle((min(rs), min(zs)), max(rs) - min(rs), max(zs) - min(zs),
                                      fc=COL.get(k, "#bbbbbb"), ec="black", lw=0.5, zorder=3)
                else:
                    patch = Polygon(v, closed=True, fc=COL.get(k, "#bbbbbb"), ec="black", lw=0.5, zorder=3)
                ax.add_patch(patch)
                registry.append(dict(member=m["member"], kind=k, patch=patch, vertices=[tuple(p) for p in v],
                                     panel=panel, tooth_face=m["tooth_face"] if k == "bevel" else None))
            for c, rad in m["circles"]:
                patch = Circle(c, rad, fc="white", ec="black", lw=0.6, zorder=5)
                ax.add_patch(patch)
                registry.append(dict(member=m["member"], kind="ball", patch=patch, vertices=[tuple(c)],
                                     radius=rad, panel=panel, tooth_face=None))
            if m["groove"]:
                for s in (1, -1):
                    g = [(s * r, z) for r, z in m["groove"]]
                    p = Polygon(g, closed=True, fc="white", ec="black", lw=0.5, zorder=4)
                    ax.add_patch(p)
                    registry.append(dict(member=m["member"], kind="groove", patch=p, vertices=g,
                                         panel=panel, tooth_face=None))
        # iris arc groove (R 6.40 centre z 13.43, cut above 15.91)
        for s in (1, -1):
            th = [math.radians(a) for a in range(0, 181, 10)]
            pts = [(s * (151.0 + 6.40 * math.cos(t)), 13.43 + 6.40 * math.sin(t)) for t in th
                   if 13.43 + 6.40 * math.sin(t) >= 15.91]
            pts = [(s * 151.0 + s * math.sqrt(6.40 ** 2 - (15.91 - 13.43) ** 2), 15.91)] + pts + \
                  [(s * 151.0 - s * math.sqrt(6.40 ** 2 - (15.91 - 13.43) ** 2), 15.91)]
            p = Polygon(pts, closed=True, fc="white", ec="black", lw=0.5, zorder=4)
            ax.add_patch(p)
            registry.append(dict(member="Iris bevel 96T (teeth up)", kind="groove", patch=p,
                                 vertices=pts, panel=panel, tooth_face=None))
        # reference outline (R14)
        ref = Polygon(REFERENCE["poly"], closed=True, fill=False, ec="#888888", ls="--", lw=0.8, zorder=2,
                      hatch="//")
        ax.add_patch(ref)
        # pitch lines, dashed
        for r, z0, z1 in ((20, *O_TEETH), (100, *O_TEETH), (60, *I_TEETH), (100, *I_TEETH)):
            for s in (1, -1):
                ax.plot([s * r] * 2, [z0, z1], ls="--", lw=0.6, color="black", zorder=6)
        for r in (-op + 40, -op - 40):
            ax.plot([r] * 2, list(O_TEETH), ls="--", lw=0.6, color="blue", zorder=6)
        for r in (ip - 20, ip + 20):
            ax.plot([r] * 2, list(I_TEETH), ls="--", lw=0.6, color="blue", zorder=6)
        # axis
        ax.axvline(0, color="black", ls="-.", lw=0.6, zorder=1)
        ax.set_aspect("equal")
        ax.grid(True, which="major", lw=0.3); ax.minorticks_on(); ax.grid(True, which="minor", lw=0.15)
        ax.set_ylabel("z_F (mm), 0 = back cap aft face")
        ax.set_xlabel("r (mm): +r theta 90 (motor azimuth) | -r theta 270 (jack screw azimuth)")
    axF.set_xlim(-560, 600); axF.set_ylim(-155, 100)
    axZ.set_xlim(-128, 128); axZ.set_ylim(-152, 42)
    yt = list(range(-150, 101, 25))
    axF.set_yticks(yt); axF.set_yticklabels([f"{v}" for v in yt])
    yz = list(range(-150, 41, 10))
    axZ.set_yticks(yz); axZ.set_yticklabels([f"{v}" for v in yz])
    for ax, top, bot in ((axF, 92, -147), (axZ, 37, -148)):
        ax.text(0, top, "AFT / UP  (+Z)", ha="center", va="top", fontsize=10, weight="bold",
                bbox=dict(fc="white", ec="black", lw=0.5), zorder=10)
        ax.text(0, bot, "TIP / DOWN  (tip at z_F -928.5)", ha="center", va="bottom", fontsize=10,
                weight="bold", bbox=dict(fc="white", ec="black", lw=0.5), zorder=10)
    axF.set_title("Axial Cross-Section R vs Z, YZ plane through theta 90 / 270: back cap, flange, bevels, "
                  "support box (A). Full view", fontsize=12)
    axZ.set_title("Axial Cross-Section R vs Z, YZ plane through theta 90 / 270: back cap interior (zoom). "
                  "Dashed: gear pitch lines; hatched: other developer (R14)", fontsize=12)
    # labels
    zoom_items, full_items = [], []
    MIRRORED.clear(); MIRRORED.update(m["member"] for m in M if m["mirror"])
    for m in M:
        a = _anchor(m)
        it = (m["label"], a, m["member"])
        interior = all(abs(p[0]) <= 125 and p[1] <= 40 for _, v in m["polys"] for p in v) and not m["external"]
        if m["member"].startswith("Drill flange") or m["member"].startswith("Iris bevel") or m["member"].startswith("Race"):
            interior = False
        (zoom_items if interior else full_items).append(it)
    zoom_items = _balance(zoom_items); full_items = _balance(full_items)
    _label_columns(axZ, zoom_items, -150, 134, -150, 38, 7.5)
    _label_columns(axF, full_items, -345, 345, -150, 95, 7.6)
    axZ.set_ylabel("")
    t = axZ.annotate("other developer (R14)", xy=(-20, -130), xytext=(-25, -138), fontsize=7.5, ha="right",
                     arrowprops=dict(arrowstyle="-", lw=0.4))
    t.member = None
    fig.section_plane = "YZ, theta 90 / 270"
    fig.text(0.5, 0.995, "Section plane: YZ, theta 90 (+r) / 270 (-r). Frame z_F = 0 at back cap aft face, +Z aft.",
             ha="center", va="top", fontsize=11)
    return fig, registry

# ---------------------------------------------------------------- checks
def _poly_of(entry):
    from shapely.geometry import Polygon as SP, Point
    if entry["kind"] == "ball":
        return Point(entry["vertices"][0]).buffer(entry["radius"], 64)
    return SP(entry["vertices"])

CYL = {"tube", "shaft", "rod", "bushing", "sleeve", "socket", "spigot", "washer", "plate", "gear", "motor", "bolt"}

def check_T12b_10(fig, registry, drop_label=None):
    from matplotlib.patches import Rectangle, Circle, Polygon
    res = {}
    ok_i = True
    for e in registry:
        p = e["patch"]
        if e["kind"] in CYL:
            if isinstance(p, Rectangle):
                continue
            v = e["vertices"]
            if not (len(v) == 4 and all(abs(v[i][0] - v[(i + 1) % 4][0]) < 1e-9 or abs(v[i][1] - v[(i + 1) % 4][1]) < 1e-9 for i in range(4))):
                ok_i = False
            if isinstance(p, Circle):
                ok_i = False
        elif e["kind"] == "ball":
            ok_i &= isinstance(p, Circle)
        elif e["kind"] in ("bevel", "pinion"):
            v = e["vertices"]
            rect = all(abs(v[i][0] - v[(i + 1) % 4][0]) < 1e-9 or abs(v[i][1] - v[(i + 1) % 4][1]) < 1e-9 for i in range(4))
            ok_i &= (len(v) == 4 and not rect)
    res["i"] = ok_i
    axes = fig.axes
    res["ii"] = all(ax.get_aspect() == 1.0 for ax in axes)
    ok_iii = True
    for ax in axes:
        y0, y1 = ax.get_ylim(); ok_iii &= y1 > y0
        ups = [t for t in ax.texts if t.get_text().startswith("AFT / UP")]
        dns = [t for t in ax.texts if t.get_text().startswith("TIP / DOWN")]
        ok_iii &= bool(ups and dns) and ups[0].get_position()[1] > dns[0].get_position()[1]
    cap_min = min(p[1] for e in registry if e["member"] == "Back cap cup" for p in e["vertices"])
    bar_top = max(p[1] for e in registry if e["member"] == "Outer barrel" for p in e["vertices"])
    ok_iii &= bar_top < -116.5 and bar_top <= max(p[1] for e in registry if e["member"].startswith("Bottom plate") for p in e["vertices"])
    res["iii"] = ok_iii
    ok_iv = True
    for e in registry:
        if e["kind"] == "bevel" and e["tooth_face"] and e["vertices"][0][0] > 0:
            (a, b) = e["tooth_face"]
            from shapely.geometry import Polygon as SP, Point
            P = SP(e["vertices"])
            mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            dx, dz = b[0] - a[0], b[1] - a[1]
            n = (dz, -dx); L = math.hypot(*n); n = (n[0] / L, n[1] / L)
            if P.contains(Point(mid[0] + 0.01 * n[0], mid[1] + 0.01 * n[1])):
                n = (-n[0], -n[1])
            want = -1 if e["member"].startswith("Drill") else 1
            ok_iv &= (n[1] * want > 0)
    res["iv"] = ok_iv
    texts = [t for ax in fig.axes for t in ax.texts if getattr(t, "member", None)]
    if drop_label:
        texts = [t for t in texts if t.member != drop_label]
    ok_v = all(any(t.member == m["member"] and re.search(r"\d", t.get_text()) and
                   m["label"].split()[0] in t.get_text() for t in texts) for m in M)
    res["v"] = ok_v
    table = {r["member"]: r for r in member_table()}
    ok_vi = True
    for name, row in table.items():
        vs = [p for e in registry if e["member"] == name and e["panel"] == "full" and e["kind"] != "groove"
              for p in (e["vertices"] if e["kind"] != "ball" else
                        [(e["vertices"][0][0] + s * e["radius"], e["vertices"][0][1] + t * e["radius"]) for s in (-1, 1) for t in (-1, 1)])]
        zs = [p[1] for p in vs]
        ok_vi &= abs(min(zs) - row["z_band"][0]) <= 0.01 and abs(max(zs) - row["z_band"][1]) <= 0.01
        m = next(mm for mm in M if mm["member"] == name)
        if m["mirror"]:
            pos = sorted(round(p[0], 6) for p in vs if p[0] > 0)
            negs = sorted(round(-p[0], 6) for p in vs if p[0] < 0)
            ok_vi &= pos == negs
    ok_vi &= getattr(fig, "section_plane", "") == "YZ, theta 90 / 270"
    res["vi"] = ok_vi
    return res

def check_T12b_9(rows=None, drop_cat=None, blank_face=None):
    rows = rows if rows is not None else member_table()
    need = ["sun_out", "planet_out", "ring_out", "spider_out", "sun_in", "planet_in", "ring_in", "spider_in",
            "grounded", "sun_shaft", "sun_stop", "slip_joint", "bearing", "thrust_washer", "ring_antirotation",
            "planet_retention_out", "planet_retention_in", "cap_flange_joint", "socket",
            "spider_barrel_joint", "ptfe_sleeve_end", "iris_output_path", "ring_axial"]
    cats = set()
    for r in rows:
        if drop_cat and drop_cat in r["category"]:
            continue
        cats |= set(r["category"])
    ok_cat = all(c in cats for c in need)
    ok_fields = all(all(str(r[k]).strip() for k in ("material", "face", "tag", "source")) and
                    r["member"] != blank_face for r in rows)
    ok_band = all((-128.5 - 1e-9 <= r["z_band"][0] and r["z_band"][1] <= 0 + 1e-9) or r["external"] or
                  r["member"] in EXTERNAL_NAMED for r in rows)
    # r-z overlaps
    from shapely.ops import unary_union
    from shapely.geometry import Polygon as SP, Point
    geo = {}
    for m in M:
        gs = [SP(v) for _, v in m["polys"]] + [Point(c).buffer(rad, 64) for c, rad in m["circles"]]
        if m["groove"]:
            for s in (1, -1):
                gs_cut = SP([(s * r, z) for r, z in m["groove"]])
                gs = [g.difference(gs_cut) for g in gs]
        geo[m["member"]] = unary_union(gs)
    # iris arc groove cut
    th = [math.radians(a) for a in range(0, 361, 5)]
    for s in (1, -1):
        geo["Iris bevel 96T (teeth up)"] = geo["Iris bevel 96T (teeth up)"].difference(Point(s * 151.0, 13.43).buffer(6.40, 64))
    bad = []
    names = list(geo)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a = geo[names[i]].intersection(geo[names[j]]).area
            if a > 1e-3 and frozenset((names[i], names[j])) not in INTERFACES:
                bad.append((names[i], names[j], round(a, 3)))
    return dict(categories=ok_cat, fields=ok_fields, bands=ok_band, overlaps_unnamed=bad,
                missing=[c for c in need if c not in cats],
                passed=ok_cat and ok_fields and ok_band and not bad)

EXTERNAL_NAMED = {"Outer barrel", "PTFE sleeve", "Drill flange + drill bevel 96T (teeth down)",
                  "Flange bolts 12 x M6 SHCS", "Race balls 74 x 12.7", "Iris bevel 96T (teeth up)",
                  "Iris flange", "Rod cross pin Ø3", "Rod"}

def check_T12b_11(rows=None, drop=None, area_scale=None):
    rows = [dict(r) for r in (rows or c1_retention()[0])]
    if drop:
        rows = [r for r in rows if not (r["stage"] == drop[0] and r["dir"] == drop[1])]
    if area_scale:
        for r in rows:
            r["A"] = area_scale * r["F"] / r["allow"]; r["p"] = r["F"] / r["A"]
    ok = True
    for st in ("output", "input"):
        for d in ("+Z", "-Z"):
            ok &= any(r["stage"] == st and r["dir"] == d and r["face"] for r in rows)
    ok &= all(r["p"] <= r["allow"] for r in rows)
    return ok

def check_T12a_13(L=128.5, OD=236.0, bore=220.0, walls=(12.0, 12.0), gaps=(2.2, 2.2), core=100.10, tol=0.01):
    dL = L - (walls[0] + walls[1] + 2.0 + 2.0 + core)
    return dict(dia_margin=OD - bore, dia_pass=OD - bore >= 2 * 8.0, dL=round(dL, 3),
                dL_minus_tol=round(dL - tol, 3), len_pass=dL - tol >= 0,
                gaps=round(L - sum(walls) - core, 3), float_after_shims=round(dL - 0.20 - 0.15, 3))

def run_checks():
    import matplotlib.pyplot as plt
    out = {}
    fig, reg = build_figure()
    out["T12b-10"] = check_T12b_10(fig, reg)
    # controls
    from matplotlib.patches import Circle
    reg_a = [dict(e) for e in reg]
    k = next(i for i, e in enumerate(reg_a) if e["kind"] == "shaft")
    reg_a[k]["patch"] = Circle((0, 0), 1); reg_a[k]["vertices"] = [(0, 0)]
    out["T12b-10 ctrl (a) cylinder as Circle, (i)"] = check_T12b_10(fig, reg_a)["i"]
    reg_b = [dict(e, vertices=[(p[0], -p[1]) for p in e["vertices"]],
                  tooth_face=tuple((p[0], -p[1]) for p in e["tooth_face"]) if e["tooth_face"] else None) for e in reg]
    rb = check_T12b_10(fig, reg_b)
    out["T12b-10 ctrl (b) z negated, (iii), (iv)"] = (rb["iii"], rb["iv"])
    out["T12b-10 ctrl (c) one label removed, (v)"] = check_T12b_10(fig, reg, drop_label="Rod")["v"]
    plt.close(fig)
    out["T12b-9"] = check_T12b_9()
    out["T12b-9 ctrl (a) planet retention deleted"] = check_T12b_9(drop_cat="planet_retention_out")["passed"]
    rows = member_table(); rows[3] = dict(rows[3], face="")
    out["T12b-9 ctrl (b) empty face"] = check_T12b_9(rows=rows)["passed"]
    out["T12b-11"] = check_T12b_11()
    out["T12b-11 ctrl (a) +Z face removed, output"] = check_T12b_11(drop=("output", "+Z"))
    out["T12b-11 ctrl (b) A = 0.99 F/p_allow"] = check_T12b_11(area_scale=0.99)
    out["T12a-13"] = check_T12a_13()
    out["T12a-13 ctrl core +0.5 (100.60)"] = check_T12a_13(core=100.60)["len_pass"]
    return out

if __name__ == "__main__":
    import matplotlib.pyplot as plt
    fig, reg = build_figure()
    png = os.path.join(HERE, "back_cap_section.png")
    fig.savefig(png, dpi=150)
    plt.close(fig)
    rows = member_table()
    c1, c1x = c1_retention()
    checks = run_checks()
    data = dict(frame="z_F = 0 back cap aft face, +Z aft; r signed: +r theta 90, -r theta 270",
                plane="YZ, theta 90 / 270",
                members=[dict(member=m["member"], kind=m["kind"], mirror=m["mirror"], external=m["external"],
                              polys=[dict(kind=k, vertices=v) for k, v in m["polys"]],
                              circles=[dict(centre=c, radius=r) for c, r in m["circles"]],
                              groove=m["groove"], tooth_face=m["tooth_face"]) for m in M],
                reference=REFERENCE,
                interfaces=[dict(pair=sorted(k), face=v) for k, v in INTERFACES.items()],
                table=rows, c1=c1, c1_extra=c1x, checks=checks)
    with open(os.path.join(HERE, "back_cap_section.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, default=str)
    print(json.dumps(checks, indent=1, default=str))
    print(json.dumps(c1, indent=1)); print(json.dumps(c1x, indent=1))
    print("SENTINEL back_cap_section done")

"""Step 8.75 batch B3b helper (candidate for step8pd): saw-cut walls.
A primitive part clipped to an axis-aligned world box (lift_stack.env_clip) loses material beyond up to four vertical world planes. In a column-frame Body each
cutting plane is a rotated half-space. `saw_walls` finds the planes that remove material; `saw_cut` draws one as a Pocket from a rectangle whose sketch frame is
spun so the wall is a sketch horizontal: the wall distance n from the sketch origin (the screw axis) is the named handle of the rectangle."""
import math

WALLS = (("xmin", (-1.0, 0.0)), ("xmax", (1.0, 0.0)), ("ymin", (0.0, -1.0)), ("ymax", (0.0, 1.0)))


def saw_walls(col_deg, axis_st, bb_world, outline_st, eps=1e-9):
    """Walls of the world box bb_world = [xmin, ymin, zmin, xmax, ymax, zmax] that remove material from a prism with plan outline `outline_st` (column frame (s, t)).
    Returns [(name, spin_deg, dist)]: spin = sketch rotation (degrees about +z, sketch y = outward wall normal), dist = distance from the axis point `axis_st`
    (s, t) to the wall along the outward normal (positive when the axis is inside the box). A wall that does not touch the outline is omitted."""
    th = math.radians(col_deg)
    ex, ey = (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))      # column s and t unit vectors in world
    w = lambda s, t: (s * ex[0] + t * ey[0], s * ex[1] + t * ey[1])
    ax = w(*axis_st)
    pts = [w(s, t) for s, t in outline_st]
    c_of = {"xmin": -bb_world[0], "xmax": bb_world[3], "ymin": -bb_world[1], "ymax": bb_world[4]}
    out = []
    for name, n in WALLS:
        c = c_of[name]
        if max(n[0] * x + n[1] * y for x, y in pts) - c > eps:
            psi = math.degrees(math.atan2(n[0] * ey[0] + n[1] * ey[1], n[0] * ex[0] + n[1] * ex[1]))      # outward normal angle in the column frame
            out.append((name, psi - 90.0, c - (n[0] * ax[0] + n[1] * ax[1])))
    return out


def saw_cut(pb, pd, body, name, axis_st, spin, dist, z_top, depth, half_w=150.0, reach=100.0):
    """Pocket `SawCut_<name>` from a rectangle on the XY plane at z_top: sketch origin on the axis point axis_st = (s, t), sketch spun by `spin`, rectangle from the
    wall (n = dist) outward by `reach` and `half_w` each side along the wall. Cuts `depth` downward. Vertices are pinned and named <name>0..3_w / _n."""
    sk = pb.sketch(body, "SawCut_" + name + "_Sketch", "XY", pd.off(axis_st[0], axis_st[1], z_top, spin))
    pb.poly(sk, [(-half_w, dist), (half_w, dist), (half_w, dist + reach), (-half_w, dist + reach)], name, ("w", "n"))
    sk.Label2 = f"Saw cut: wall {name} at n = {name}0_n (= {name}1_n) from the screw axis; w along the wall, n outward; edit the four n values together."
    return pb.pocket(body, sk, depth, "SawCut_" + name)

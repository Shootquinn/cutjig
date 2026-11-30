"""S6 stub for the red-first run (gameplan detail 1 common (c), detail 1.5): loads params, calls setup_figure with the
spec view (section_yz) and the spec insets (section_full, inset_plan), draws the drill axis only (row drill_axis, a
reference chain line on u = 0 in the main Axes). One figure at the spec section_figure pose (capture_end)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sketch_common as sc  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402


def build(P, spec, stack):
    pid = (spec.get("section_figure") or {}).get("pose") or spec["poses"][0]["id"]
    fig, ax = sc.setup_figure(spec["view"], title=f"S6 stub, section C-C at pose {pid}", insets=spec.get("insets"))
    f = stack["poses"][pid]["features"]["drill_axis"]
    sc.draw("drill_axis", Line2D([0, 0], [f["z_min"], f["z_max"]]), ax)
    sc.finish_axes(ax)
    return {pid: fig}

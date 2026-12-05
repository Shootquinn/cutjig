"""S5 stub for the red-first run (gameplan detail 1 common (c), detail 1.6): loads params, calls setup_figure with the
spec view (stock) and the spec insets (bought_table), draws the first on-hand bar outline only (the first bar row of the
spec, at its stock.on_hand length and profile.height). One figure, keyed by the spec stock_figure name."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sketch_common as sc  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402


def build(P, spec, stack):
    fig, ax = sc.setup_figure(spec["view"], title="S5 stub, on-hand 30-6060 stock map", insets=spec.get("insets"), layout=spec["sketch"])   # H-S5-2: FIGURE_LAYOUTS s5
    row = next(r for r in spec["features"] if r.get("kind") == "bar")
    length = P.get("stock.on_hand")[row["bar"]["entry"]]["length"]
    sc.draw(row["id"], Rectangle((0, 0), length, P.get("profile.height"), fill=False), ax)
    sc.finish_axes(ax)
    return {spec["stock_figure"]["name"]: fig}

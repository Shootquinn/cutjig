"""fastener_heads_mov (rides with the ring group fastener proxies) as Part::Feature compounds, no Body (Step 8.75 B7; supplements/llm_plm_cad.md 2.5 case 1, frozen proxy solids,
manager table B7). One Part::Feature per instance, Label = instance id of parts_cache/step8/fastener_heads_mov.json, solids from step8_heads.heads(params).
Run: freecadcmd build_parts/pd_fastener_heads_mov.py from the repo root. Sentinel STEP8_PD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402


def main():
    p = L.params()
    H = pd.load_module("step8_heads")
    lst = H.heads(p)[1]
    pd.proxy_part("fastener_heads_mov", [(i, s) for i, s, _ in lst], "build_parts/step8_heads.py heads()")


pd.run(main)

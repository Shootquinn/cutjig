"""Shared tower cap bolt positions (column frame): read by tower.py and lift_stack.py without running either module."""
CAP_S = (255.0, 276.0)
CAP_T = 15.0
CAP_DEPTH = (8.0, 12.0)   # insert bore depth per CAP_S row: the head underside rises 31.4 over s 240 to 281, so at s 255 the material is 8.42 thick at the inboard bore edge (11.49 at the axis); 8.0 keeps the bore closed (DN 63 (p) cap_bolts: 8 insert depth)
ROD_S = 326.0        # M8 tie-down rods: two, in the outboard cell bores of the 30-6060 (s 326, t +-15; the section has no centre bore, Step 8.6.4 close)
ROD_T = 15.0

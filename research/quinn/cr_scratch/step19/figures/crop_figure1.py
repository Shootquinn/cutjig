# Crop the white bands around figure1_jig.png (output of figure1_jig.FCMacro) to the content box plus an 80 px margin.
# Idempotent: run after each macro run. python -X utf8 crop_figure1.py
import pathlib
import numpy as np
from PIL import Image

P = pathlib.Path(__file__).with_name("figure1_jig.png")
M = 80
im = Image.open(P).convert("RGB")
a = np.asarray(im.convert("L"))
r = np.where((a < 250).any(1))[0]
c = np.where((a < 250).any(0))[0]
box = (max(c.min() - M, 0), max(r.min() - M, 0), min(c.max() + M + 1, im.width), min(r.max() + M + 1, im.height))
out = im.crop(box)
out.save(P, "PNG", optimize=True)
g = np.asarray(out.convert("L"), float)
print("CROP_FIGURE1_OK from %dx%d box %s to %dx%d variance %.1f" % (im.width, im.height, box, out.width, out.height, g.var()))

# Step 22.7 Engineer: join FreeCAD frames into GIFs (Pillow), caption strip, done-test numbers.
import os, re, sys, glob, math
from PIL import Image, ImageDraw, ImageFont, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/') + '/'
ROOT = os.path.abspath(HERE + '../../../../..').replace('\\', '/') + '/'
LOGF = open(HERE + 'make_gifs_log.txt', 'w')
def log(s): LOGF.write(s + '\n'); LOGF.flush(); print(s)
CFG = {
 'g1_input_stage': dict(out='gearbox_input_stage_2.667to1.gif', ratio=8.0 / 3.0, title='Input stage, 2.667 : 1', sub='sun 60 in, ring 100 fixed, cage out',
                        inn='input sun', outn='input cage'),
 'g2_series': dict(out='gearbox_series_16to1.gif', ratio=16.0, title='Two stages in series, 16 : 1', sub='2.667 x 6. Rod and input sun in, output spider out',
                   inn='rod, input sun', outn='output spider'),
 'g3_psru': dict(out='gearbox_psru_mode_2.25to1.gif', ratio=2.25, title='PSRU drive mode, 2.25 : 1', sub='input cage in, both suns one shaft (2.667), output spider out',
                 inn='input cage', outn='output spider'),
}
RED = (230, 0, 0); BLUE = (0, 90, 255); INK = (20, 20, 20)
F1 = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 26); F2 = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 19); F3 = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 22)
WOUT = 900; STRIP = 96; MS = 70; HOLD = 1800; COLORS = int(os.environ.get('GIF_COLORS', '80'))
rows = {}
for line in open(HERE + 'gif_frames_run_log.txt'):
    m = re.match(r'FRAME (\S+) (\d+) in ([\d.\-]+) out ([\d.\-]+) \| mark_in ([\d.\-]+) mark_out ([\d.\-]+)', line)
    if m: rows.setdefault(m.group(1), {})[int(m.group(2))] = tuple(float(m.group(i)) for i in (3, 4, 5, 6))
for name, C in CFG.items():
    files = sorted(glob.glob(HERE + name + '/f*.png')); R = rows[name]; n = len(files)
    assert n == len(R), (n, len(R))
    ims = [Image.open(f).convert('RGB') for f in files]
    box = None; white = Image.new('RGB', ims[0].size, (255, 255, 255))
    for im in ims:
        b = ImageChops.difference(im, white).getbbox()
        box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
    pad = 14; box = (max(0, box[0] - pad), max(0, box[1] - pad), min(ims[0].size[0], box[2] + pad), min(ims[0].size[1], box[3] + pad))
    hh = int(round((box[3] - box[1]) * WOUT / float(box[2] - box[0])))
    out = []
    for i, im in enumerate(ims):
        th_in, th_out = R[i][0], R[i][1]
        fr = Image.new('RGB', (WOUT, hh + STRIP), (255, 255, 255))
        fr.paste(im.crop(box).resize((WOUT, hh), Image.LANCZOS), (0, STRIP))
        d = ImageDraw.Draw(fr)
        d.rectangle([0, 0, WOUT, STRIP - 1], fill=(244, 244, 246)); d.line([0, STRIP - 1, WOUT, STRIP - 1], fill=(170, 170, 175))
        d.text((14, 6), C['title'], font=F1, fill=INK); d.text((14, 38), C['sub'], font=F2, fill=(70, 70, 70))
        d.rectangle([14, 68, 32, 86], fill=RED); d.text((40, 64), 'IN  %s: %.2f turns' % (C['inn'], th_in / 360.0), font=F3, fill=RED)
        d.rectangle([470, 68, 488, 86], fill=BLUE); d.text((496, 64), 'OUT  %s: %.3f turns' % (C['outn'], th_out / 360.0), font=F3, fill=BLUE)
        out.append(fr)
    w0, h0 = out[0].size; sheet = Image.new('RGB', (w0 * 2, h0 * 2 + 160), (255, 255, 255))      # palette from four frames and two mark swatches
    for j, i in enumerate((0, n // 4, n // 2, (3 * n) // 4)): sheet.paste(out[i], ((j % 2) * w0, (j // 2) * h0))
    ds = ImageDraw.Draw(sheet); ds.rectangle([0, h0 * 2, w0, h0 * 2 + 160], fill=RED); ds.rectangle([w0, h0 * 2, w0 * 2, h0 * 2 + 160], fill=BLUE)
    pal = sheet.quantize(colors=COLORS, method=Image.MEDIANCUT, dither=Image.NONE)
    q = [f.quantize(palette=pal, dither=Image.NONE) for f in out]
    dur = [MS] * (n - 1) + [HOLD]
    dst = ROOT + C['out']
    q[0].save(dst, save_all=True, append_images=q[1:], duration=dur, loop=0, optimize=False, disposal=1)
    g = Image.open(dst); nf = g.n_frames; size = os.path.getsize(dst)
    log('GIF %s | %d frames | %d x %d | %d bytes (%.2f MB) | %d ms a frame, last frame %d ms | crop %s' % (C['out'], nf, g.size[0], g.size[1], size, size / 1e6, MS, HOLD, box))
    # done test: mark angles from the placements in the frames log
    worst = 0.0; a_in0, a_out0 = R[0][2], R[0][3]
    for i in range(n):
        th_in, th_out, a_in, a_out = R[i]
        e1 = abs(((a_in - a_in0 - th_in) + 180) % 360 - 180); e2 = abs(((a_out - a_out0 - th_in / C['ratio']) + 180) % 360 - 180)
        worst = max(worst, e1, e2)
    last = n - 1
    log('DONE_TEST %s | input mark turned %.4f deg (%.4f turns) | output mark turned %.4f deg (%.4f turns) | input / ratio = %.4f deg | worst error over %d frames %.6f deg | %s' % (
        C['out'], R[last][0], R[last][0] / 360.0, R[last][1], R[last][1] / 360.0, R[last][0] / C['ratio'], n, worst,
        'PASS' if worst < 1e-3 and 60 <= nf <= 120 and size < 15e6 else 'FAIL'))
    for i in (0, n // 2, n - 1):
        g.seek(i); g.convert('RGB').save(HERE + '%s_look_f%03d.png' % (name, i))
log('SENTINEL_GIFS OK')

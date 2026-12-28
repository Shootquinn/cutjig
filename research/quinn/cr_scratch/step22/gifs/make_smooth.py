# Step 22.7b Engineer: smooth MP4 (ffmpeg, H.264) and short smooth GIF (Pillow) from FreeCAD frames; done test; tooth pitch a frame.
import os, re, sys, glob, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/') + '/'
ROOT = os.path.abspath(HERE + '../../../../..').replace('\\', '/') + '/'
FR = sys.argv[1].replace('\\', '/').rstrip('/') + '/'
LOGF = open(HERE + 'make_smooth_log.txt', 'w')
def log(s): LOGF.write(s + '\n'); LOGF.flush(); print(s)
CFG = {
 'g1s_input_stage': dict(base='gearbox_input_stage_2.667to1', ratio=8.0 / 3.0, title='Input stage, 2.667 : 1', sub='sun 60 in, ring 100 fixed, cage out',
                         inn='input sun', outn='input cage', log='gif_frames_smooth1_log.txt', gif_n=128),
 'g2s_series': dict(base='gearbox_series_16to1', ratio=16.0, title='Two stages in series, 16 : 1', sub='2.667 x 6. Rod and input sun in, output spider out',
                    inn='rod, input sun', outn='output spider', log='gif_frames_smooth2_log.txt', gif_n=int(os.environ.get('GIF2_N', '112'))),
}
RED = (230, 0, 0); BLUE = (0, 90, 255); INK = (20, 20, 20)
F1 = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 26); F2 = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 19); F3 = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 22)
WOUT = 900; STRIP = 96; FPS = 30; HOLD_S = 1.5; GIF_MS = 40; COLORS = 80
PITCH = dict(s1=6.0, p1=18.0, s2=18.0, p2=9.0, ring=3.6)
for name, C in CFG.items():
    R = {}; G = {}
    for line in open(HERE + C['log']):
        m = re.match(r'FRAME (\S+) (\d+) in ([\d.\-]+) out ([\d.\-]+) \| mark_in ([\d.\-]+) mark_out ([\d.\-]+) \| (.*?) \|', line)
        if m and m.group(1) == name:
            R[int(m.group(2))] = tuple(float(m.group(i)) for i in (3, 4, 5, 6))
            t = m.group(7).split(); G[int(m.group(2))] = {t[j]: float(t[j + 1]) for j in range(0, len(t), 2)}
    files = sorted(glob.glob(FR + name + '/f*.png')); n = len(files); assert n == len(R), (n, len(R))
    white = None; box = None
    for f in files[::4] + [files[-1]]:
        im = Image.open(f).convert('RGB')
        if white is None: white = Image.new('RGB', im.size, (255, 255, 255))
        b = ImageChops.difference(im, white).getbbox()
        box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
    pad = 14; box = (max(0, box[0] - pad), max(0, box[1] - pad), min(white.size[0], box[2] + pad), min(white.size[1], box[3] + pad))
    hh = int(round((box[3] - box[1]) * WOUT / float(box[2] - box[0]))); hh += (hh + STRIP) % 2
    def frame(i):
        im = Image.open(files[i]).convert('RGB'); th_in, th_out = R[i][0], R[i][1]
        fr = Image.new('RGB', (WOUT, hh + STRIP), (255, 255, 255))
        fr.paste(im.crop(box).resize((WOUT, hh), Image.LANCZOS), (0, STRIP))
        d = ImageDraw.Draw(fr)
        d.rectangle([0, 0, WOUT, STRIP - 1], fill=(244, 244, 246)); d.line([0, STRIP - 1, WOUT, STRIP - 1], fill=(170, 170, 175))
        d.text((14, 6), C['title'], font=F1, fill=INK); d.text((14, 38), C['sub'], font=F2, fill=(70, 70, 70))
        d.rectangle([14, 68, 32, 86], fill=RED); d.text((40, 64), 'IN  %s: %.2f turns' % (C['inn'], th_in / 360.0), font=F3, fill=RED)
        d.rectangle([470, 68, 488, 86], fill=BLUE); d.text((496, 64), 'OUT  %s: %.3f turns' % (C['outn'], th_out / 360.0), font=F3, fill=BLUE)
        return fr
    # MP4
    mp4 = ROOT + C['base'] + '.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (WOUT, hh + STRIP), '-r', str(FPS), '-i', '-',
           '-vf', 'tpad=stop_mode=clone:stop_duration=%.1f' % HOLD_S, '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', mp4]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    gif_frames = []
    for i in range(n):
        fr = frame(i); pr.stdin.write(fr.tobytes())
        if i <= C['gif_n']: gif_frames.append(fr)
    pr.stdin.close(); rc = pr.wait(); assert rc == 0, rc
    pb = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_frames', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_read_frames,duration', '-of', 'default=nw=1', mp4], capture_output=True, text=True).stdout.split()
    log('MP4 %s | %d bytes (%.2f MB) | %d model frames + %.1f s hold | %s' % (C['base'] + '.mp4', os.path.getsize(mp4), os.path.getsize(mp4) / 1e6, n, HOLD_S, ' '.join(pb)))
    # GIF
    w0, h0 = gif_frames[0].size; sheet = Image.new('RGB', (w0 * 2, h0 * 2 + 160), (255, 255, 255)); ng = len(gif_frames)
    for j, i in enumerate((0, ng // 4, ng // 2, (3 * ng) // 4)): sheet.paste(gif_frames[i], ((j % 2) * w0, (j // 2) * h0))
    ds = ImageDraw.Draw(sheet); ds.rectangle([0, h0 * 2, w0, h0 * 2 + 160], fill=RED); ds.rectangle([w0, h0 * 2, w0 * 2, h0 * 2 + 160], fill=BLUE)
    pal = sheet.quantize(colors=COLORS, method=Image.MEDIANCUT, dither=Image.NONE)
    q = [f.quantize(palette=pal, dither=Image.NONE) for f in gif_frames]
    gif = ROOT + C['base'] + '_smooth.gif'
    q[0].save(gif, save_all=True, append_images=q[1:], duration=[GIF_MS] * (ng - 1) + [1500], loop=0, optimize=False, disposal=1)
    g = Image.open(gif); gs = os.path.getsize(gif)
    log('GIF %s | %d frames | %d x %d | %d bytes (%.2f MB) | %d ms a frame, last frame 1500 ms | input %.2f deg, output %.3f deg | %s' % (
        C['base'] + '_smooth.gif', g.n_frames, g.size[0], g.size[1], gs, gs / 1e6, GIF_MS, R[ng - 1][0], R[ng - 1][1], 'PASS' if gs < 15e6 else 'FAIL size'))
    for i in (0, ng // 2, ng - 1): g.seek(i); g.convert('RGB').save(HERE + '%s_gif_look_f%04d.png' % (name, i))
    for i in (0, n // 2, n - 1): frame(i).save(HERE + '%s_mp4_look_f%04d.png' % (name, i))
    # tooth pitch a frame
    g1 = G[1]; two = 's2' in g1
    rows = [('input sun teeth, fixed frame', g1['s1'] / PITCH['s1']), ('input planet teeth about own axis, fixed frame', abs(g1['p1']) / PITCH['p1']),
            ('input sun-planet mesh and planet-ring mesh (cage frame)', g1['c1'] / PITCH['ring'])]
    if two: rows += [('output sun teeth, fixed frame', g1['s2'] / PITCH['s2']), ('output planet teeth about own axis, fixed frame', abs(g1['p2']) / PITCH['p2']),
                     ('output sun-planet mesh and planet-ring mesh (spider frame)', g1['c2'] / PITCH['ring'])]
    for k, v in rows: log('PITCH %s | %s | %.5f tooth pitch a frame | %s' % (name, k, v, 'OK' if v <= 0.25 + 1e-9 else 'OVER'))
    worst = 0.0; a_in0, a_out0 = R[0][2], R[0][3]
    for i in range(n):
        th_in, th_out, a_in, a_out = R[i]
        worst = max(worst, abs(((a_in - a_in0 - th_in) + 180) % 360 - 180), abs(((a_out - a_out0 - th_in / C['ratio']) + 180) % 360 - 180))
    L = n - 1
    log('DONE_TEST %s | input mark turned %.4f deg (%.4f turns) | output mark turned %.4f deg (%.4f turns) | input / ratio = %.4f deg | worst error over %d frames %.6f deg | %s' % (
        C['base'], R[L][0], R[L][0] / 360.0, R[L][1], R[L][1] / 360.0, R[L][0] / C['ratio'], n, worst, 'PASS' if worst < 1e-3 and all(v <= 0.25 + 1e-9 for _, v in rows) else 'FAIL'))
log('SENTINEL_SMOOTH OK')

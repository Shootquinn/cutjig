# Step 22.7 Engineer: tooth overlap at frame 0 and at turned positions, one planet per stage against its sun and ring (freecadcmd).
import time, FreeCAD as App, Part
V = App.Vector; Z = V(0, 0, 1); O = V(0, 0, 0)
HERE = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step22/gifs/'
f = open(HERE + 'phase_check_log.txt', 'w')
def log(s): f.write(s + '\n'); f.flush()
t0 = time.time()
try:
    d = App.openDocument(HERE + '../production/gearbox_R_production.FCStd')
    S = {o.Label: o.Shape.copy() for o in d.Objects if o.TypeId == 'Part::Feature'}
    slab = {1: Part.makeBox(400, 400, 12, V(-200, -200, 1784)), 2: Part.makeBox(400, 400, 12, V(-200, -200, 1740))}
    worst = 0.0
    for st, sun, pl, Sn, Pn, Rn in ((1, 'te_sun_in', 'te_planet_in_090', 60, 20, 100), (2, 'te_sun_out', 'te_planet_out_270', 20, 40, 100)):
        sun0 = S[sun].common(slab[st]); pl0 = S[pl].common(slab[st]); ring0 = S['SOLID010'].common(slab[st])
        c = S[pl].BoundBox.Center; c = V(c.x, c.y, 0)
        for thc in (0.0, 1.3, 4.8, 37.7, 123.4, 360.0):          # carrier angle, deg
            ths = thc * (Sn + Rn) / float(Sn); thp = thc * (1.0 - float(Rn) / Pn)
            a = sun0.copy(); a.rotate(O, Z, ths)
            b = pl0.copy(); b.rotate(c, Z, thp - thc); b.rotate(O, Z, thc)
            v1 = a.common(b).Volume; v2 = b.common(ring0).Volume; worst = max(worst, v1, v2)
            log('STAGE %d carrier %.1f sun %.3f planet %.3f | sun-planet overlap %.6f mm3 | planet-ring overlap %.6f mm3' % (st, thc, ths, thp, v1, v2))
        # control: wrong planet sign must overlap
        a = sun0.copy(); a.rotate(O, Z, 4.8 * (Sn + Rn) / float(Sn)); b = pl0.copy(); b.rotate(c, Z, +4.8 * (float(Rn) / Pn)); b.rotate(O, Z, 4.8)
        log('CONTROL stage %d wrong planet sign: sun-planet overlap %.3f mm3' % (st, a.common(b).Volume))
    log('SENTINEL_PHASE worst overlap %.6f mm3, %.1f s' % (worst, time.time() - t0))
except Exception:
    import traceback; log('ERROR\n' + traceback.format_exc())
f.close()

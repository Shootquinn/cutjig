"""Import Quinn's two Foot Saddle STEPs (BREP), report and save a scratch FCStd of each. Sentinel IMPORT_OK / IMPORT_FAIL."""
import os, time, traceback
R="C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
D=R+"research/quinn/cr_scratch/foot_saddle/"
out=open(D+"import_step.txt","w")
def log(s): out.write(s+"\n"); out.flush()
try:
    import FreeCAD as App, Part
    for fn,key in [("Foot Saddle.step","c"),("Foot Saddle AB.step","ab")]:
        t=time.time(); s=Part.Shape(); s.read(R+fn)
        log("%s read %.0f s type %s solids %d shells %d faces %d"%(fn,time.time()-t,s.ShapeType,len(s.Solids),len(s.Shells),len(s.Faces)))
        b=s.BoundBox
        log("  bbox %.3f %.3f %.3f | %.3f %.3f %.3f vol %.1f"%(b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax,s.Volume))
        t=time.time(); log("  isValid %s (%.0f s)"%(s.isValid(),time.time()-t))
        if s.Solids:
            so=s.Solids[0]; log("  solid0 vol %.1f com %s"%(so.Volume,so.CenterOfMass))
        s.exportBrep(D+"saddle_%s.brep"%key)
        log("  brep saved %.1f MB"%(os.path.getsize(D+"saddle_%s.brep"%key)/1e6))
    log("IMPORT_OK")
except Exception:
    log(traceback.format_exc()); log("IMPORT_FAIL")
out.close(); os._exit(0)

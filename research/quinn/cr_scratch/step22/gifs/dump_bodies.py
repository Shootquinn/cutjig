import FreeCAD as App
HERE='C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step22/'
d=App.openDocument(HERE+'production/gearbox_R_production.FCStd')
f=open(HERE+'gifs/dump_bodies_log.txt','w')
for o in d.Objects:
    if o.TypeId!='Part::Feature': continue
    b=o.Shape.BoundBox; c=o.Shape.BoundBox.Center
    vo=''
    f.write('%-28s x %8.2f %8.2f y %8.2f %8.2f z %8.2f %8.2f com %8.3f %8.3f %8.2f faces %d pl %s\n'%(o.Label,b.XMin,b.XMax,b.YMin,b.YMax,b.ZMin,b.ZMax,c.x,c.y,c.z,len(o.Shape.Faces),o.Placement))
f.write('DONE\n'); f.close()

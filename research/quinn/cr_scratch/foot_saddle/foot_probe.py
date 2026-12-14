import os, math, traceback
R="C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
out=open(R+"research/quinn/cr_scratch/foot_saddle/foot_probe.txt","w")
try:
    import Mesh
    for fn in ["Foot Saddle.stl","Foot Saddle AB.stl"]:
        m=Mesh.Mesh(R+fn)
        A=Sx=Sy=Sxx=Syy=Sxy=0.0
        for f in m.Facets:
            if f.Normal.z< -0.99 and abs(f.Points[0][2]-81.05)<0.05:
                a=f.Area; c=[sum(p[i] for p in f.Points)/3 for i in range(2)]
                x=c[0]-311; y=c[1]
                A+=a; Sx+=a*x; Sy+=a*y; Sxx+=a*x*x; Syy+=a*y*y; Sxy+=a*x*y
        cx,cy=Sx/A,Sy/A
        ixx=Sxx/A-cx*cx; iyy=Syy/A-cy*cy; ixy=Sxy/A-cx*cy
        ang=0.5*math.degrees(math.atan2(2*ixy,ixx-iyy))
        out.write("%s bottom area %.0f centroid (col frame, rel centre) %.2f %.2f  principal axis %.2f deg  ixx %.0f iyy %.0f ixy %.0f\n"%(fn,A,cx,cy,ang,ixx,iyy,ixy))
        # slice outline at z 83 and z 150 extents
        for z in (82.0, 90.0, 120.0, 150.0, 200.0, 210.0):
            secs=m.crossSections([((0,0,z),(0,0,1))],0.01)[0]
            pts=[p for poly in secs for p in poly]
            if pts:
                xs=[p.x for p in pts]; ys=[p.y for p in pts]
                out.write("  z %.0f loops %d x %.1f..%.1f y %.1f..%.1f\n"%(z,len(secs),min(xs),max(xs),min(ys),max(ys)))
    out.write("FOOT_PROBE_OK\n")
except Exception:
    out.write(traceback.format_exc()+"FOOT_PROBE_FAIL\n")
out.close(); os._exit(0)

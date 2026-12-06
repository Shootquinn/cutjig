import sys, math
sys.path.insert(0, sys.argv[1])
import loads as Ld
from loads import *
T_run=3.15/18
tv=term_values()
e_rot_s=tv["bevel_axial_runout"]["tip"]*(-840.0-Z_TIP)/LEVER+0.010
def solve(L,k_s,k_r):
    k_m0=1.5*(ST["k_t23"]*math.sqrt(max(0,1-(T_run/T_CAP)**2))+ST["k_t17"])
    k_m = 0.0 if k_r==0 else (1/(1/k_m0+1/k_r) if k_r!=math.inf else k_m0)
    kth=ST["k_theta"]; zr=-840.0; d=Z_MESH-zr
    A=[[k_s+k_m,k_m*d],[k_m*d,kth+k_m*d*d]]; b=[L,L*(Z_TIP-zr)]
    det=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    u=(b[0]*A[1][1]-A[0][1]*b[1])/det; th=(A[0][0]*b[1]-A[1][0]*b[0])/det
    tip=u+th*(Z_TIP-zr); H=k_m*(u+th*d)
    E,Ib=ALLOW["al_E"][0],math.pi/64*(152.4**4-146.05**4); bend=L*(zr-Z_TIP)**3/(3*E*Ib)
    eb=0.5+2*(e_rot_s+0.0057)+abs(tip)+bend
    ring_disp = H/k_r if k_r not in (0,math.inf) else (float('nan'))
    return dict(eb=eb,tip=abs(tip)+bend,R=L-H,H=H,u=u,ring=ring_disp,km=k_m)
def kreq(k_r,L=100.0):
    lo,hi=1.0,1e6
    for _ in range(200):
        m=(lo+hi)/2
        if solve(L,m,k_r)["eb"]>1.29: lo=m
        else: hi=m
    return hi
print("Z_MESH",Z_MESH,"Z_TIP",Z_TIP,"e_rot_s",e_rot_s)
for kr in (math.inf,1000.0,300.0,134.0,50.0,10.0,0.0):
    k=kreq(kr); s=solve(100.0,k,kr)
    print(f"k_r {kr/1000 if kr!=math.inf else 'inf'} N/um -> k_s_req {k/1000:.4f} N/um R {s['R']:.1f} H {s['H']:.2f} u {s['u']:.4f} ring {s['ring']:.4f} tip {s['tip']:.4f}")
for kr in (0.0,):
    k=kreq(kr,41.3); print("41.3N k_r0",k/1000)
k=kreq(math.inf,41.3); print("41.3N inf",k/1000)
for kr in (math.inf,134.0,0.0):
    k=kreq(kr); s=solve(100.0,k,kr); print(kr,round(k/1000,4),round(s['R'],1),round(s['u'],4),round(s['tip'],4), s['ring'])
k=kreq(0.0,41.3); s=solve(41.3,k,0.0); print("41.3",round(k/1000,4),round(s['R'],1),round(s['u'],4))
# ring path: tip effect of ring translation, stabilizer fixed
print("lever", 88.5/896.5)
k=kreq(0.0); 
for kr in (134.0,):
    s=solve(100.0,k,kr); print("at ks bound with kr .134: eb",s['eb'],"H",s['H'],"ring",s['ring'])

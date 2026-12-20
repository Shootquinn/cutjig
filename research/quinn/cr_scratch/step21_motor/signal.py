"""Step 21.2 Motor Designer: DM556 supply power, signal size, split, INA228 and load-cell margins."""
import json, math
pi = math.pi
# Motors and driver settings
N23 = dict(Th=2.4, Ir=4.0, R=0.65, L=2.6e-3, Ipk=5.6)   # Th, Ir, R DECLARED bom; L ASSUMED; Ipk DM556 SW1-3 ON (5.6 pk / 4.0 rms)
N17 = dict(Th=0.59, Ir=2.0, R=1.4, L=3.0e-3, Ipk=2.7)   # 17HS19-2004S1 ASSUMED for iris; Ipk DM556 2.7 pk / 1.9 rms
n = 3
nd_rpm = 30.0; i_bev = 6.0; eta = 0.9; derate = 0.7; margin = 0.5
wd = nd_rpm * 2 * pi / 60; wm = wd * i_bev; fe = 50 * wm / (2 * pi)
out = {}
for k, m in (("N23", N23), ("N17", N17)):
    kt = m["Th"] / (math.sqrt(2) * m["Ir"])
    pcu = m["Ipk"] ** 2 * m["R"]                       # two phases x (Ipk/sqrt2)^2 R
    E = kt * wm; IR = m["Ipk"] * m["R"]; XL = 50 * wm * m["L"] * m["Ipk"]
    V = math.hypot(IR + E, XL)
    out[k] = dict(kt=kt, pcu_motor=pcu, pcu_group=n * pcu, pcu_group_hot60=n * pcu * (1 + 0.0039 * 60),
                  dP_per_K=n * pcu * 0.0039, Vreq=V, Vavail=0.9 * 36, Tpo=derate * kt * m["Ipk"])
    out[k]["pcu_if_4A_rms_seed"] = 2 * 4.0 ** 2 * m["R"] if k == "N23" else None
# Baselines (ASSUMED losses: driver 3 W / 2 W, core 1.5 / 0.7 W per motor, drill train idle 1.0 N m at drill, iris T_run 12.1b)
base_d = out["N23"]["pcu_group"] + n * 3.0 + n * 1.5 + 1.0 * wd
base_i = out["N17"]["pcu_group"] + n * 2.0 + n * 0.7 + n * 0.0146 * wm
out["baseline"] = dict(drill=base_d, iris=base_i, total=base_d + base_i, amps=(base_d + base_i) / 36)
# Capacities at drill axis
P_drive = n * margin * out["N23"]["Tpo"] * wm * eta
T_pullout_drill = n * out["N23"]["Tpo"] * i_bev * eta
P_hold = 10.0 * wd                                       # loads.torque_design core hold
I_cap = 10.0 / (n * i_bev * eta * derate * out["N23"]["kt"])
out["capacity"] = dict(P_drive_usable=P_drive, T_drill_pullout=T_pullout_drill, P_core_hold=P_hold, I_pk_for_10Nm=I_cap)
# Signal: SE = UCS (Teale minimum, ASSUMED lower bound), kerf 3 mm ASSUMED
A = pi * 100 ** 2 / 4; w = 3.0; Vk = A * w
Pmax = min(P_drive, P_hold)
E = {u: u * 1e-3 * Vk for u in (10, 60)}
t_c2 = 62 / (2.5 * 6)                                   # 12.1b C2: inner barrel 2.5 rpm = 15 deg/s
t_fix = E[60] / Pmax
sig = {}
for u, e in E.items():
    P = e / t_fix
    sig[u] = dict(E=e, P_c2=e / t_c2, P_fixed=P, P_motor=P / eta, T_holder=P / wd, ratio_total=P / eta / out["baseline"]["total"],
                  ratio_drill=P / eta / base_d)
out["signal"] = dict(A=A, Vk=Vk, t_c2=t_c2, t_fixed=t_fix, Pmax=Pmax, cases=sig)
# Recirculation and feed term (A = inner-barrel actuation torque, bound 20.1 N m running, 12.1b)
phid = math.radians(62) / t_fix
Aact = 20.1
wsun = wd - 6 * phid
out["split"] = dict(phidot=phid, P_recirc_drill=Aact * wd / 6, P_absorb_iris=Aact * wsun / 6,
                    P_feed=Aact * phid, feed_frac_10=Aact * phid / sig[10]["P_fixed"], feed_frac_60=Aact * phid / sig[60]["P_fixed"])
# INA228 (SLYS021A): 10 mOhm, Imax 10 A, ADCRANGE 0
Rs = 0.010; Imax = 10.0
clsb = Imax / 2 ** 19
var_W = out["N23"]["dP_per_K"] * 2 + out["N17"]["dP_per_K"] * 2      # 2 K winding difference between bracket runs
noise_V = 327.68e-3 / 2 ** 16.3                                       # Table 8-2, 540 us x 16, ADCRANGE 0
out["ina228"] = dict(current_lsb=clsb, power_lsb=3.2 * clsb, energy_lsb=16 * 3.2 * clsb, Vsh_10A=Imax * Rs, Psh_9p7=9.7 ** 2 * Rs,
                     noise_free_W=noise_V / Rs * 36, sample_ms=(0.540 + 0.540) * 16,
                     margin_sensor=sig[10]["P_motor"] / (noise_V / Rs * 36), var_W=var_W,
                     margin_baseline=sig[10]["P_motor"] / var_W, E_var=var_W * t_fix, E_small=E[10] / eta)
# Load cell (50 kg beam ASSUMED, 490 N; nonrepeatability 0.03 % FS ASSUMED), arm 50 mm
r = 0.050; FS = 490.0
out["loadcell"] = dict(F_10Nm=10 / r, F_small=sig[10]["T_holder"] / r, pctFS_max=10 / r / FS, pctFS_small=sig[10]["T_holder"] / r / FS,
                       margin=sig[10]["T_holder"] / r / (3e-4 * FS))
# Controls
assert abs(out["N23"]["pcu_motor"] - 20.384) < 1e-3
assert abs(A - 7853.98) < 0.01
bad = 4.0 ** 2 * 0.65 * 2
assert abs(bad - out["N23"]["pcu_motor"]) > 0.3, "control: seed 4.0 A rms reading must differ from 5.6 A pk value"
json.dump(out, open(__file__.replace("signal.py", "signal.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
print("SENTINEL signal.py done")

# Step 21.2 Motor Designer: cut-energy measurement (2026-12-19)

Script `research/quinn/cr_scratch/step21_motor/signal.py`, output `signal.json`; run ends `SENTINEL signal.py done`; controls fire (seed 4.0 A-as-RMS reading differs from the 5.6 A peak value by 0.42 W; disc area 7853.98 mm^2).

## Corrections to the brief

| # | Item | Correction | Source |
|---|---|---|---|
| 1 | DM556 current, copper loss | Table: 2.1 to 5.6 A peak, eight steps; no 4.0 A peak step. 4.0 A RMS = 5.6 A peak (SW1 to SW3 ON); peak = 1.4 x motor rating. Copper 5.6^2 x 0.65 = 20.4 W per NEMA 23: seed 21 W stands within 0.4 W. Test-plan 10.4 W needs a 4.0 A peak step that does not exist (3.8 A: 9.4 W; 4.3 A: 12.0 W). Clone table UNVERIFIED | Leadshine DM556 Manual V1.0, section 7 p.10, section 5 (DERIVED) |
| 2 | PSRU 2.667 stage | Input carrier free; carries no torque. Rod to inner barrel = 6. IP-11 reduces to 16:96 and 6 | 12.1b section 1 |
| 3 | 12.1a figures | k_t 0.424 N m/A pk (was 0.448); 36 V (was 48). At 180 rpm the NEMA 23 needs 18.0 V of 32.4 V (L 2.6 mH ASSUMED): chopper holds amplitude. Derated pull-out 1.66 N m (was 1.33). 12.1a cap 1.97 A void: at 5.6 A the drill pull-out is 26.9 N m at the drill against the 10 N m core hold; the drill can spin the core in the collet. 2.1 A peak gives 10.1 N m | `params.yaml` loads.torque_design (DECLARED); signal.json (DERIVED) |
| 4 | INA228 accumulator | POWER and ENERGY unsigned; CURRENT two's complement. A reversed feed reads as positive power | SLYS021A Tables 7-12 to 7-14, pp.25-26 |
| 5 | Inputs not on file | Load cell 50 kg (490 N) ASSUMED; iris motor 17HS19-2004S1 ASSUMED (TB-28); SRE file absent: UCS 10 to 60 MPa ASSUMED; specific energy = UCS (Teale minimum) and kerf 3 mm ASSUMED; drill 30 rpm DECLARED | `release/bom.md`; `release/topend/bom.md`; 12.1a H9 |

## 1. Load response of supply power

Under DM556 chopping the phase currents are i_a = I cos θ_c, i_b = I sin θ_c with I fixed by the DIP setting (manual section 7, "dynamic current"). Back-EMF is e = k_t ω (−sin θ_r, cos θ_r). Converted power is Σ e·i = k_t I ω sin(θ_c − θ_r) = T ω (DERIVED, 12.1a phasor model). Supply power is

P_in = I_pk^2 R + P_drv + P_fe + T ω.

- **Rises with load:** T ω only. The load angle (θ_c − θ_r) grows with shaft torque; the bridge draws the extra power from the 36 V bus.
- **Fixed with load:** copper loss (two phases x (I_pk/√2)^2 R = I_pk^2 R at any load angle); driver conduction and switching loss (same current amplitude, same chopping).
- **Second order:** core loss falls slightly as load angle grows (the armature d-axis flux component shrinks). Size: a fraction of the 1.5 W per motor core loss (ASSUMED); the cross-check in section 6 absorbs it.

| Copper loss | NEMA 23 (drill) | NEMA 17 (iris) | Tag |
|---|---|---|---|
| R, rated current | 0.65 ohm, 4.0 A | 1.4 ohm, 2.0 A | DECLARED bom / ASSUMED model |
| DM556 setting | 5.6 A pk (4.0 RMS) | 2.7 A pk (1.9 RMS), nearest below 2.83 | DECLARED manual p.10 |
| Per motor, 20 °C | 20.4 W | 10.2 W | DERIVED |
| Group of 3, 20 °C / +60 K | 61.2 / 75.5 W | 30.6 / 37.8 W | DERIVED (+0.39 %/K) |
| Group drift | 0.24 W/K | 0.12 W/K | DERIVED |

| Group baseline at 30 rpm | Drill | Iris | Tag |
|---|---|---|---|
| Copper (20 °C) | 61.2 W | 30.6 W | DERIVED |
| Driver loss | 9.0 W (3 W each) | 6.0 W (2 W each) | ASSUMED |
| Core loss at 150 Hz electrical | 4.5 W | 2.1 W | ASSUMED |
| Train friction | 3.1 W (1.0 N m at drill) | 0.4 W (12.1b T_run 0.0146 N m) | ASSUMED / DERIVED |
| Total | 77.8 W | 39.5 W | DERIVED; sum 117.3 W, 3.26 A |

| Baseline mover | Size | Cancelled by the air-close bracket |
|---|---|---|
| Winding temperature | 0.36 W/K, both groups | Linear drift: yes. Curvature: no; warm-up to < 0.1 W/min first |
| DM556 idle-current reduction | Current to 60 % one second after the last pulse (manual p.11); copper falls to 36 % | No. Set SW4 ON (standstill = dynamic current) on all six drivers |
| Microstep setting | Changes current waveform and ripple | Yes if fixed; 1/8 on all six (12.1a) |
| Speed | Core loss and back-EMF scale with speed | Yes if drill rpm and iris rate match between air and core runs |

## 2. Signal size

E_cut = UCS x A x w, A = 7854 mm^2, w = 3 mm, V = 23,562 mm^3 (DERIVED, inputs ASSUMED).

Cut power is capped by the smaller of the drive (0.5 margin: 3 x 0.5 x 1.66 N m x 18.85 rad/s x 0.9 = 42.3 W at the drill) and the core hold (10 N m x 3.14 rad/s = 31.4 W). At the 12.1b C2 close rate (inner barrel 2.5 rpm, 62 deg in 4.13 s) the demand is 57 W at 10 MPa and 342 W at 60 MPa: the drill stalls or the core spins. One fixed close rate sized on 60 MPa at 31.4 W gives 45.0 s per 62 deg close (inner barrel 1.38 deg/s; NEMA 17 at 172 rpm).

| UCS (ASSUMED) | E_cut | Cut power at drill | At motor shafts | Holder torque | Ratio to total baseline | Ratio to drill baseline |
|---|---|---|---|---|---|---|
| 10 MPa | 236 J | 5.2 W | 5.8 W | 1.67 N m | 0.050 | 0.075 |
| 60 MPa | 1414 J | 31.4 W | 34.9 W | 10.0 N m | 0.30 | 0.45 |

All DERIVED. Smallest cut signal (IP-13): 5.8 W at the motor shafts, 5.2 W at the drill.

## 3. Differential split and signs

PSRU (lossless, cap frame): sun torque = T_ib/6, ring (cap) reaction = 5 T_ib/6. With ω_sun = ω_d + Δ̇ and inner barrel ω_d + Δ̇/6:

- Iris group: P_i = (T_ib/6)(ω_d + Δ̇)
- Drill group: P_d = (T_ob + 5T_ib/6) ω_d
- Sum: P_i + P_d = (T_ib + T_ob) ω_d + T_ib Δ̇/6 = T_s ω_d + T_ib φ̇

T_s is the reaction at the core holder (sweep drag); T_ib = −A + T_s,ib, where A is the closing torque on the inner barrel (internal between barrels, invisible at the holder); φ̇ = Δ̇/6.

| Term (drill +, closing φ̇ < 0, A at 20.1 N m running bound, 12.1b) | Drill group | Iris group | Tag |
|---|---|---|---|
| Sweep drag T_s ω_d | + (all of it if drag acts on outer-barrel parts; 5/6 if on inner) | + (0 to 1/6) | DERIVED |
| Closing torque A | +A ω_d/6 = +10.5 W | −A ω_sun/6 = −10.0 W (back-driven) | DERIVED |
| Net closing work A\|φ̇\| | | | 0.48 W, DERIVED |

The closing term circulates about 10 W from the drill group into the iris group; only 0.48 W of it reaches the core. Per-group deltas are therefore dominated by circulation and are not cut energy; only the signed sum is.

**Back-driven DM556.** The absorbed power returns through the bridge into the driver bulk capacitor. The DM556 has no brake resistor and no reverse-polarity diode (manual p.13: no protection against power-lead reversal), so the capacitor is tied to the 36 V node and the energy feeds the drill drivers on that node (DERIVED; internal circuit UNVERIFIED). The iris group's own draw (39.5 W) exceeds the 10 W returned, so its feed current falls and stays positive. The LRS-350-36 cannot sink current; the total node stays positive because drill draw exceeds iris return.

**Configuration that measures the total:** one high-side shunt in a single 36 V trunk ahead of all six fuses. Its current never reverses, so the INA228 ENERGY accumulator is valid. Two group shunts summed give the same total only if each is read from the signed CURRENT register and multiplied by VBUS in the logger.

## 4. Sensor and resolution (TI INA228, SLYS021A, May 2022)

| Item | Value | Source |
|---|---|---|
| Common mode | −0.3 to 85 V | p.1, p.5 |
| Shunt full scale | ±163.84 mV (ADCRANGE 0), ±40.96 mV (1) | p.1 |
| ADC; shunt LSB | 20 bit; 312.5 nV (ADCRANGE 0) | p.1, p.5 |
| Conversion time | 50 µs to 4.12 ms, 8 steps; averaging 1 to 1024 | p.5, p.14 |
| Energy | 40-bit unsigned, J = 16 x 3.2 x CURRENT_LSB x ENERGY | Eq. 6, p.31 |
| Alert | open drain, 75 µs response | p.1, p.3 |
| Addresses | 16 via A0, A1 | p.1, p.3 |
| Input filter | ≤ 100 ohm series, 0.1 to 1 µF; 10 ohm per input for dV/dt | section 8.1.4, p.34 |

Shunt: 10 mΩ, 2 W, four-terminal, ADCRANGE 0. At 10 A: 100 mV (inside ±163.84 mV); at the 9.7 A supply limit: 0.94 W; at the 3.3 A baseline: 0.11 W (DERIVED). CURRENT_LSB = 10/2^19 = 19.1 µA; power LSB 61 µW; energy LSB 0.98 mJ (DERIVED).

The shunt goes in the trunk on the supply side of the six drivers, so each DM556's bulk capacitor carries the chopping ripple; the INA228 sees the averaged feed current. Filter: 10 ohm per input plus 1 µF differential. Setting VSHCT = VBUSCT = 540 µs, AVG 16: one result per 17.3 ms (58 Hz), 2,600 results per 45 s close. Continuous mode integrates every conversion into ENERGY (p.13; triggered mode invalidates it, p.14).

| Resolution against the smallest signal | Value | Tag |
|---|---|---|
| Noise-free power (16.3 ENOB, Table 8-2, p.33) | 14.6 mW | DERIVED |
| Margin, 5.8 W / 14.6 mW | 400 | DERIVED |
| Baseline variation (2 K winding difference between bracket runs) | 0.72 W | DERIVED (2 K ASSUMED) |
| Margin, 5.8 W / 0.72 W | 8.1 | DERIVED |
| Energy: 262 J at motors vs 32 J variation over 45 s | 8.1 | DERIVED |

The INA228 is not the limit; baseline variation is. No step-up to a LabJack is needed.

## 5. Direct route and ruling

A torque arm of 50 mm on one beam load cell under a holder free to turn about the core axis reads T_s directly.

| | Holder reaction torque | Electrical (total trunk) |
|---|---|---|
| Signal, 10 MPa | 33 N (6.8 % of 490 N FS) | 5.8 W on 117 W |
| Baseline | Zero (air close loads no torque into the holder) | 117 W, ±0.72 W run to run |
| Margin, smallest signal | 227 (0.03 % FS repeatability ASSUMED) | 8.1 |
| Includes | Sweep-drag work T_s ω_d | T_s ω_d + closing work + load-dependent gear, race and PSRU loss |
| Misses | Closing work, ≤ 0.48 W: ≤ 9 % at 10 MPa, ≤ 1.5 % at 60 MPa (A ≤ 20.1 N m) | Nothing; train loss inflates it by ~1/0.9 |
| Calibration | Dead weights on the arm | Needs a known torque at test speed |
| Hardware | Rotary mount under the holder in Quinn's Fusion model; HX711 readout | One INA228, one shunt |

**Ruling: holder reaction torque is the primary route.** It reads the bit-torque term that Teale's specific energy uses, over a zero baseline, with 28 times the margin of the electrical route, and it needs no train-efficiency correction. **The electrical trunk stays as the cross-check:** it carries the closing work the holder misses and flags stalls and drift.

At 10 N m the arm load is 200 N (41 % FS); the core-hold limit sets the top of the range.

## 6. Calibration

- Load cell: dead weights m at arm radius r; T = F r.
- Holder energy: E_h = r ∫ F dθ_d, with θ_d from the X step count (0.0375 deg per 1/8 step, 12.1b).
- Electrical: ΔE_el = ∫ P_core dt − ½(∫ P_air,1 dt + ∫ P_air,2 dt) over the same padded window.
- Mapping at each test speed: k = Σ E_h / Σ ΔE_el over all cores (expected near η = 0.9, DECLARED 12.1a). The residual E_h − k ΔE_el per core estimates closing work plus the load-dependent train loss.

## 7. Feed topology

Change to `release/electrical.md`: run all six DM556 feeds from one LRS-350-36 +V terminal through shunt S1 (10 mΩ, high side, INA228 U2, address 0x40 with A0 = A1 = GND) to a distribution block, then the six fuses F1 to F6 to the six drivers, each on its own pair (manual p.8: do not daisy-chain). The fuse sits downstream of the shunt. -V returns unchanged to the common ground. Set SW4 ON on all six DM556.

## Marker timing (IP-19)

| Item | Value | Source |
|---|---|---|
| M400 | Waits until all planner moves complete | marlinfw.org M400 |
| M118 | No ordering statement | marlinfw.org M118 |
| Sequence | M400, M118 "close start", G1 close, M400, M118 "close end" | DERIVED |
| Residual | Host serial latency + one 17.3 ms result; first-block start delay UNVERIFIED | DERIVED |
| Window | Padded 1 s each side; pointwise baseline subtraction makes timing error move only matched air; the M400 stop repeats in air runs and cancels | DERIVED |

## Signal drive fix

DM556 input current is 7 / 10 / 16 mA min / typ / max (manual section 2, p.2). Three inputs per line draw up to 48 mA. One 74HCT244 output per line exceeds its rating, and the 18 inputs load the Mega 5 V regulator with up to 288 mA (16 mA max).

**Ruling: one ULN2803A in common-anode wiring, anodes from the 12 V supply.** Remove the 74HCT244.

- PUL+, DIR+, ENA+ of all six DM556 to +12 V, each through its own 680 ohm series resistor (manual p.4: series resistors at 12 V). Current = (12 − 0.9 V ULN saturation − 5 V input drop) / 680 = 9.0 mA (DERIVED; saturation and drop ASSUMED), inside 7 to 16 mA; resistor dissipation 55 mW (1/4 W part).
- PUL−, DIR−, ENA− of the three drivers in a group joined to one ULN2803A output: six channels (X STEP, DIR, EN; Y STEP, DIR, EN); two spare. Channel load 3 x 16 = 48 mA max, against 500 mA per channel (TI ULN2803A datasheet, UNVERIFIED, not read).
- ULN2803A inputs from the adapter STEP, DIR, EN lines (internal 2.7 kΩ, about 1.2 mA per Mega pin, UNVERIFIED); pin 9 GND to common ground; pin 10 COM to +12 V.
- Polarity: Mega HIGH turns the opto LED on, as in the drawn wiring; no Marlin inversion change.
- Timing: DM556 needs pulse width ≥ 2.5 µs and DIR ahead of PUL by ≥ 5 µs (manual section 10, p.12). Set Marlin MINIMUM_STEPPER_PULSE 3 and MINIMUM_STEPPER_PRE_DIR_DELAY / POST_DIR_DELAY 5000 ns to cover ULN2803A switching (about 1 µs, UNVERIFIED). The 1/8-step rate of 4800 Hz has a 208 µs period.
- Parts: one ULN2803A (DIP-18), eighteen 680 ohm resistors. The adapter 5 V pin is unused.

## Parts this file adds

| Part | Qty | Status |
|---|---|---|
| INA228 breakout | 1 | buy |
| 10 mΩ 2 W four-terminal shunt (if the breakout's own shunt is above 16.4 mΩ or under 1 W) | 1 | buy |
| Beam load cell | 1 | on hand (rating ASSUMED 50 kg) |
| HX711 load-cell amplifier | 1 | buy |
| ULN2803A | 1 | buy |
| 680 ohm 1/4 W resistor | 18 | buy |
| Distribution block, 36 V trunk | 1 | buy |

## Sources

| Source | Status |
|---|---|
| TI INA228 data sheet SLYS021A, May 2022 | READ |
| Leadshine DM556 User's Manual V1.0, 2009 (clone on hand assumed to match) | READ |
| Marlin docs M400, M118 | READ |
| NEMA 23 `release/bom.md`; 17HS19-2004S1 12.1a section 1 | DECLARED |
| TI ULN2803A data sheet | UNVERIFIED, not read |

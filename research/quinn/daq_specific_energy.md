Superseded by `release/instrumentation_plan.md` on 2026-12-19.
Kept as the red baseline for the Step 21 test plan (`research/quinn/cr_scratch/step21_software_engineer_test_plan.md`).

## Red baseline (superseded)

# Iris cut energy: DAQ concept (2026-12-19)

Goal: measure the energy the iris spends severing a core, reduce it to a specific energy, and compare specific energy across cores of different unconfined compressive strength (UCS).

## Where the cut energy shows up

The iris closes by turning the inner barrel against the outer barrel through the PSRU. The cutting torque reacts through the PSRU differential, so the cut loads both motor groups: the iris NEMA 17s and the drill NEMA 23s. The mechanical work of the cut is the sum of the extra power in both groups, integrated over the closing stroke.

A constant-current stepper driver draws a fixed winding current, so its copper loss (about 21 W per NEMA 23 at 4.0 A, 0.65 ohm) does not change with load. The mechanical output still comes from the supply. Supply power therefore rises with cutting load on top of a constant baseline, and the cut energy is the area above that baseline.

## Measurement

1. **Sensors:** two INA228 power monitors (85 V, 20-bit, I2C, hardware energy accumulator), one in the 36 V feed to the drill drivers (D1 to D3) and one in the feed to the iris drivers (I1 to I3). The two driver groups get separate feeds from the LRS-350-36 so each group has its own shunt.
2. **Logger:** a Raspberry Pi or ESP32 reads both INA228s at 1 kHz or faster, with timestamps.
3. **Event markers:** Marlin `M118` lines in the G-code mark "iris close start" and "iris close end". The logger reads the RAMPS serial stream and stamps each marker into the record.
4. **Baseline:** an air close (iris closing with no core) at the same drill speed and the same iris rate, run immediately before and after each core. The cut energy is the core run minus the mean of the two air runs. Bracketing the core run with two air runs cancels winding-temperature drift in the copper loss.
5. **Calibration:** a torque arm on the drill output with one of the three beam load cells on hand maps the electrical power delta to shaft torque at the test speeds. This converts the electrical energy to mechanical energy and removes driver efficiency from the result.

## Reduction

- E_cut = integral over the closing stroke of (P_drill + P_iris - P_air) dt, converted to mechanical energy with the calibration.
- The severed area is the core cross-section, A = pi d^2 / 4. For the 100 mm core this is 7854 mm^2.
- Specific energy per area: E_cut / A (J/m^2).
- Specific energy per volume: E_cut / (A x iris kerf width) (J/mm^3), with the kerf width measured from the iris blade.
- Plot specific energy against core UCS. In drilling, Teale (1965) found that the minimum specific energy is approximately equal to the rock's compressive strength, so specific energy against UCS is the expected trend and the per-volume figure compares directly with UCS (1 J/mm^3 = 1000 MPa).

## Hardware

| Item | Qty | Approx. cost | Role |
|---|---|---|---|
| INA228 breakout (85 V) | 2 | $15 each | drill and iris group power |
| Shunt resistor, 2 to 5 milliohm, sized for 10 A | 2 | $5 each | the INA228 sense element if the breakout shunt is too small |
| Raspberry Pi or ESP32 | 1 | on hand or $10 to $50 | logger |

A LabJack T7 (about $500) with Hall-effect current sensors is the step up if the sample rate or isolation of the INA228 setup falls short.

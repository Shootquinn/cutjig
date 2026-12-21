"""Step 15.5: build report_reporting_copy.md from report_outline.md.

Copies every line of the outline in order, byte for byte, with two changes:
  1. The header comment (line 3) names the copy.
  2. The support sentences of each id go on one line directly after the close
     marker of the id's LOCKED span (no blank line), before the id comment, so
     lockspans.py --strip joins them to Quinn's paragraph.

Support sentences: step15/step15_engineer_support_sentences.md (all 87 items, 41 ids),
in STE wording. Item numbers in SUPPORT give the source item for the copy record.
No internal-file source goes into the copy. External facts cite the APA entry.

Usage: python -X utf8 research/quinn/cr_scratch/step15/build_copy.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUTLINE = ROOT / "report_outline.md"
COPY = ROOT / "report_reporting_copy.md"

HEADER_OLD_RE = re.compile(r"^<!-- Step 15 rebuild from Quinn's final DOCX.*-->$")
HEADER_NEW = ("<!-- Step 15 engineering reporting copy: Quinn's outline (report_outline.md), "
              "every LOCKED span unchanged, plus the Engineer's 15.4 support sentences in STE "
              "on the line after each span. -->")

# id -> list of (source item numbers, STE sentence)
SUPPORT = {
    "P1.1": [("1", "The jig measures the specific energy of the iris cut for each core sample.")],
    "P2.1": [
        ("1", "The columns are 1540 mm long, and the top bars are 980 mm long."),
        ("2", "The three columns are 120 degrees apart around the drill."),
        ("3", "The base is a T of two lengths of 30-6060 extrusion, 952 mm and 644 mm long."),
        ("3", "The T is on a plywood sheet of 914 mm by 914 mm."),
    ],
    "P2.2": [
        ("1", "A printed bracket attaches the bottom of each column to the base."),
        ("1", "A second printed bracket attaches the top of the column to its top bar."),
        ("2", "Two printed T brackets attach the two extrusions of the base to each other."),
        ("3", "M6 screws in roll-in T-nuts attach each bracket to the slots of the extrusion."),
    ],
    "P2.3": [
        ("1", "The bracket at the top of each column fits over the column with 0.3 mm clearance and has no screw into the column."),
        ("2", "Thus, the top triangle lifts off the columns as one unit."),
    ],
    "P3.2": [
        ("1", "On each column, a 1200 mm HIWIN HGR15 rail is above a 200 mm length of the same rail."),
        ("2", "Two HIWIN HGH15CA bearing blocks move on the rails of each column."),
        ("3", "M4 screws in drop-in T-nuts attach each rail to the inboard face of its column."),
    ],
    "P3.3": [
        ("1", "Each leadscrew is a Tr10x8 leadscrew, and one turn moves its lead nut 8 mm."),
        ("2", "With the 100-to-1 gearbox, one motor turn moves the sled 0.08 mm."),
        ("3", "A brass lead nut on each leadscrew attaches to the sled base with four M3 screws."),
    ],
    "P4.1": [("1", "A printed rail stop at the bottom of the rails on each column sets the bottom end of the travel.")],
    "P4.2": [
        ("1", "The sled base is 599 mm by 587 mm."),
        ("2", "The six PVC pipes are 722 mm long."),
        ("3", "Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring."),
        ("4", "The stabilizer collar has two printed PLA parts that attach to the outer barrel near its bottom end."),
        ("5", "Three V-wheels on the sled base turn in a V groove on the stabilizer collar."),
    ],
    "P4.3": [
        ("1", "The three support boxes are printed parts."),
        ("1", "Each support box attaches to the drill mounting ring with four M6 screws."),
        ("2", "Each pinion shaft turns in two bronze bushings with flanges in a support box."),
        ("3", "The drill weight goes from the bevel ring gear through the pinions, the shafts and the support boxes to the drill mounting ring."),
    ],
    "P5.1": [("1", "One NEMA 23 drill motor and one NEMA 17 iris motor attach to each support box.")],
    "P5.2": [("1", "The back cap is one printed PLA part with an outer diameter of 236 mm.")],
    "P5.3": [("1", "The drill bevel has an outer diameter of 336.5 mm and a module of 3.5 mm.")],
    "P5.4": [
        ("1", "The three pinions are 120 degrees apart around the drill bevel."),
        ("2", "A flexible coupling connects each motor shaft to its 12 mm pinion shaft."),
        ("3", "The 16-tooth pinions on the 96-tooth ring give the 6-to-1 reduction ratio."),
    ],
    "P5.5": [
        ("1", "The ball bearing is a full ring of 74 steel balls, 12.7 mm in diameter, on a pitch diameter of 302 mm."),
        ("2", "The balls move in 90-degree V grooves in the back face of the drill bevel and the bottom face of the iris bevel."),
    ],
    "P5.6": [("1", "The input stage gives 2.667 to 1, the output stage gives 6 to 1, and 2.667 multiplied by 6 is 16.")],
    "P5.13": [
        ("1", "The output spider is the planet carrier of the output stage in the gearbox."),
        ("2", "The iris has four leaves."),
    ],
    "P5.18": [
        ("1", "The PTFE sleeve is 3.0 mm sheet, bonded with epoxy to the inner surface of the outer barrel."),
        ("2", "The radial clearance from the sleeve to the inner barrel is 0.175 mm."),
        ("3", "The outer barrel is 790.5 mm long, and the inner barrel is 732.4 mm long."),
    ],
    "P6.2": [
        ("1", "Each collet holds cores from 1.5 mm under to 1.0 mm over its size."),
        ("2", "Each collet is a printed PLA part with slots, 112 mm long."),
        ("3", "A script makes the CAD model of a collet for a new diameter."),
    ],
    "P6.3": [
        ("1", "The wing nut turns on a threaded part of the collet holder."),
        ("2", "The wing nut is 230 mm across."),
        ("3", "A PTFE washer is between the wing nut and the clamp sleeve."),
    ],
    "P7.2": [
        ("1", "The drill mounting ring is 12 mm 6061-T6 aluminum plate."),
        ("2", "A jigsaw cuts the drill mounting ring and the sled base to full-size templates."),
    ],
    "P7.3": [("1", "The two bevel gears have an outer diameter of 336.5 mm and fit in the 360 mm build cube (Prusa Research, n.d.).")],
    "PA.1": [
        ("1", "The drill group uses the X driver position on the RAMPS board, and the iris group uses the Y position."),
        ("1", "The motors that lift the sled use the Z, E0 and E1 positions."),
        ("2", "Marlin firmware operates on the Arduino Mega."),
    ],
    "PA.2": [
        ("1", "The maximum current of the drill drivers is 2.1 A, and the maximum current of the iris drivers is 2.7 A."),
        ("2", "All six drivers use 1/8 microsteps, 1,600 steps for each motor turn."),
    ],
    "PA.3": [
        ("1", "Thus, Marlin operates the three motors in a group as one motor."),
        ("2", "All three drivers in a group have the same current and the same microstep adjustment."),
    ],
    "PA.4": [
        ("1", "Each DM556 opto input draws 7 to 16 mA, and thus three inputs on one line draw a maximum of 48 mA (Leadshine, 2009)."),
        ("2", "The ULN2803A uses six of its eight channels, one for each step, direction and enable line."),
    ],
    "PA.5": [
        ("1", "The current is (12 V - 0.9 V - 5 V) / 680 ohm = 9.0 mA, in the 7 to 16 mA input range."),
        ("2", "The power in each resistor is 55 mW."),
    ],
    "PA.6": [
        ("1", "The DM556 must have a minimum of 20 V, and thus the 12 V supply cannot operate the drivers (Leadshine, 2009)."),
        ("2", "The supply gives 9.7 A and 349 W, and the six drivers draw a maximum of approximately 255 W."),
        ("3", "Each drill driver has a 5 A fuse, and each iris driver has a 3 A fuse."),
    ],
    "PA.7": [("1", "Each lift stepstick draws approximately 1 A, in the limit of the 5 A motor input of the RAMPS board.")],
    "PA.8": [
        ("1", "Each column has one endstop."),
        ("2", "Each lift motor stops at its own endstop, and thus the three lead nuts stop at the same height."),
    ],
    "PA.9": [
        ("1", "The ground wire of each DM556 goes to the -V terminal of PSU1."),
        ("2", "A wire connects the -V terminal of PSU1 to the -V terminal of the 12 V supply, PSU2."),
    ],
    "PB.1": [
        ("1", "The load cell measures force, and the reaction torque is that force multiplied by the 0.050 m arm."),
        ("2", "Marlin sends a marker to the logger when the iris starts to close and when it stops."),
        ("2", "The logger integrates the reaction torque between the two markers."),
        ("3", "Marlin does not send the drill position, and thus the logger calculates the rotation angle of the drill from the G-code that it sends."),
    ],
    "PB.2": [
        ("1", "The logger also sends the G-code to the Arduino Mega through USB."),
        ("2", "The logger records all channels of a sample at the same times, in one data set."),
    ],
    "PB.3": [
        ("1", "An air close occurs before and after each core cut, at the same drill speed of 30 rpm."),
        ("2", "The air close before the core cut and the air close after it show changes in the zero of the load cell."),
        ("3", "The data of a sample is correct only when the load-cell energies of the air close operations are not more than 2.2 J different."),
    ],
    "PB.4": [
        ("1", "Before each set of core cuts, the calibration uses masses of 0.2, 1, 2, 4 and 8 kg."),
        ("2", "The calibration calculates the slope and the zero of the HX711 data from the five points."),
    ],
    "PB.5": [
        ("1", "At the 9.7 A supply limit, the shunt gives 97 mV, in the 163.84 mV input range of the INA228 (Texas Instruments, 2022)."),
        ("2", "The trunk energy includes the work that closes the iris, and the load cell does not measure this work."),
        ("3", "The INA228 connects to the logger on I2C at address 0x40."),
    ],
    "PB.6": [
        ("1", "When a motor does not turn, its DM556 keeps the full current in the motor (Leadshine, 2009)."),
        ("1", "Thus, the trunk baseline does not decrease between movements."),
        ("2", "The electrical cut energy, multiplied by one constant calculated from all samples, gives the load-cell cut energy."),
    ],
    "PB.7": [
        ("1", "The logger stops the motors at a force of 180 N on the 50 mm arm."),
        ("2", "The logger tells the Marlin firmware to stop at the first load-cell value that is 180 N or more."),
    ],
    "PB.8": [
        ("1", "The inner face of each leaf has a radius of 67.58 mm, and the outer face has a radius of 70.75 mm."),
        ("1", "Thus, each leaf is 3.175 mm thick."),
        ("2", "The 29,500 mm3 value is for a core diameter of 100 mm."),
        ("3", "The logger calculates the kerf volume of each sample from the measured radius of its core."),
    ],
    "PB.10": [
        ("1", "Specific energy has units of J/mm3, and 1 J/mm3 is equal to 1,000 MPa."),
        ("2", "Each sample comes with a UCS value from a laboratory, and the result table shows this value adjacent to the specific energy."),
    ],
}

CLOSE_RE = re.compile(r"^<!-- /LOCKED (L\d+) -->$")
ID_RE = re.compile(r"^<!-- id: (\S+) \|")


def build(outline_text):
    lines = outline_text.split("\n")
    out = []
    placed = []
    for i, line in enumerate(lines):
        if HEADER_OLD_RE.match(line):
            out.append(HEADER_NEW)
            continue
        out.append(line)
        if CLOSE_RE.match(line) and i + 1 < len(lines):
            m = ID_RE.match(lines[i + 1])
            if m and m.group(1) in SUPPORT:
                sents = [s for _, s in SUPPORT[m.group(1)]]
                out.append(" ".join(sents))
                placed.append(m.group(1))
    missing = sorted(set(SUPPORT) - set(placed))
    if missing:
        sys.exit(f"ids not placed: {missing}")
    return "\n".join(out), placed


def main():
    text = OUTLINE.read_text(encoding="utf-8")
    copy, placed = build(text)
    COPY.write_bytes(copy.encode("utf-8"))
    n = sum(len(v) for v in SUPPORT.values())
    print(f"wrote {COPY.name}: {len(placed)} ids with support text, {n} sentences")


if __name__ == "__main__":
    main()

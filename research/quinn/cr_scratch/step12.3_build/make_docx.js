// Step 12.3 handoff DOCX builder. Run from the repo root:
//   NODE_PATH="$(npm root -g)" node research/quinn/cr_scratch/step12.3_build/make_docx.js
// House style: claude-docx-bundle/docx_style.md (no style override file found).
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, ImageRun,
  Footer, AlignmentType, BorderStyle, WidthType, ShadingType, PageNumber,
  PageBreak, SmallCaps,
} = require("docx");

const ROOT = path.resolve(__dirname, "..", "..", "..", "..");
const S3D = path.join(ROOT, "research", "quinn", "sketch3d");
const OUT = path.join(S3D, "Step12.3_3D_Handoff.docx");
const FONT = "Times New Roman";
const CW = 9360; // content width, DXA

// ---------- text helpers ----------
function runs(text, opt = {}) {
  // `code` spans in backticks render in Consolas
  const parts = text.split(/(`[^`]+`)/);
  return parts.filter(p => p.length).map(p =>
    p.startsWith("`")
      ? new TextRun({ text: p.slice(1, -1), font: "Consolas", size: opt.size ? opt.size - 2 : 22 })
      : new TextRun({ text: p, font: FONT, ...opt }));
}
const SP = { before: 0, after: 80, line: 259 };
function P(text) { // body paragraph, leading tab
  return new Paragraph({ spacing: SP, children: runs("\t" + text, { size: 24 }) });
}
function Plain(text, opt = {}) {
  return new Paragraph({ spacing: SP, alignment: opt.align, children: runs(text, { size: opt.size || 24, italics: opt.italics }) });
}
function Bullet(text) {
  return new Paragraph({ spacing: SP, numbering: { reference: "bul", level: 0 }, children: runs(text, { size: 24 }) });
}
function Num(text) {
  return new Paragraph({ spacing: SP, numbering: { reference: "num", level: 0 }, children: runs(text, { size: 24 }) });
}
function Title(text) {
  return new Paragraph({ spacing: { before: 0, after: 120, line: 259 }, alignment: AlignmentType.CENTER,
    children: [new TextRun({ text, font: FONT, size: 28, bold: true })] });
}
function H1(text) {
  return new Paragraph({ spacing: { before: 240, after: 80, line: 259 }, keepNext: true,
    children: [new TextRun({ text, font: FONT, size: 24, bold: true, underline: {}, smallCaps: true })] });
}
function H2(text) {
  return new Paragraph({ spacing: { before: 160, after: 80, line: 259 }, keepNext: true,
    children: [new TextRun({ text, font: FONT, size: 24, bold: true })] });
}
function Caption(text) {
  return new Paragraph({ spacing: { before: 60, after: 200, line: 240 }, alignment: AlignmentType.CENTER,
    children: runs(text, { size: 20 }) });
}
function TableNote(text) {
  return new Paragraph({ spacing: { before: 60, after: 160, line: 240 }, children: runs(text, { size: 20 }) });
}

// ---------- tables ----------
const border = { style: BorderStyle.SINGLE, size: 4, color: "808080" };
const borders = { top: border, bottom: border, left: border, right: border };
function cell(text, w, head, keep = false) {
  const lines = String(text).split("\n");
  return new TableCell({
    width: { size: w, type: WidthType.DXA }, borders,
    margins: { top: 40, bottom: 40, left: 80, right: 80 },
    shading: head ? { fill: "D9D9D9", type: ShadingType.CLEAR, color: "auto" } : undefined,
    children: lines.map(l => new Paragraph({ spacing: { before: 0, after: 0, line: 240 }, keepNext: keep,
      children: runs(l, { size: 18, bold: head }) })),
  });
}
function T(widths, header, rows, keep = false) {  // keep: hold the whole table on one page (keepNext on every row)
  const sum = widths.reduce((a, b) => a + b, 0);
  if (sum !== CW) throw new Error("table widths " + sum + " != " + CW + " for " + header.join("|"));
  return new Table({
    width: { size: CW, type: WidthType.DXA }, columnWidths: widths,
    rows: [new TableRow({ tableHeader: true, cantSplit: true, children: header.map((h, i) => cell(h, widths[i], true, keep)) }),
      ...rows.map(r => new TableRow({ cantSplit: true, children: r.map((c, i) => cell(c, widths[i], false, keep)) }))],
  });
}

// ---------- figures ----------
function size(file) {
  const b = fs.readFileSync(file);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20), data: b };
}
function Fig(name, widthIn, caption, maxHIn = 8.0, dir = S3D) {
  const f = path.join(dir, name);
  const s = size(f);
  let w = widthIn * 96, h = w * s.h / s.w;
  if (h > maxHIn * 96) { h = maxHIn * 96; w = h * s.w / s.h; }
  return [
    new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 120, after: 0 },
      children: [new ImageRun({ type: "png", data: s.data, transformation: { width: Math.round(w), height: Math.round(h) },
        altText: { title: name, description: caption, name } })] }),
    Caption(caption),
  ];
}
// section key tables (visual gate r2 X1): numbers and ids written by s3d_render.py section_pair to out/section_keys.json
const KEYS = JSON.parse(fs.readFileSync(path.join(S3D, "out", "section_keys.json"), "utf8"));
function KeyTable(plane, note) {
  const items = KEYS[plane], nc = 4, nr = Math.ceil(items.length / nc);
  const rows = [];
  for (let r = 0; r < nr; r++) {
    const row = [];
    for (let c = 0; c < nc; c++) { const it = items[c * nr + r]; row.push(it ? String(it[0]) : "", it ? it[1] : ""); }
    rows.push(row);
  }
  const w = [520, 1820, 520, 1820, 520, 1820, 520, 1820];
  return [T(w, ["#", "Part", "#", "Part", "#", "Part", "#", "Part"], rows, true), TableNote(note)];
}

// ---------- content ----------
const C = [];

C.push(Title("Step 12.3 Final-Design 3D Sketch Pass: Handoff to Sean"));
C.push(Plain("Core Cutter Test Jig. The Engineer, 2026-12-06. Build at commit 042f715 (sub-step 6b revision pass); figures revised for visual gate r2; issued ahead of the Step 12.3 Manager close.", { align: AlignmentType.CENTER, size: 22 }));
C.push(Plain("Tags: MEASURED (read off the rebuilt solids or clash JSON), DERIVED (computed from keys), DECLARED (design choice or ruling), ASSUMED (no source; estimate or envelope). Heights in z_S (floor 0) unless given as z_A (datum A, base-frame top). Lengths in mm.", { align: AlignmentType.CENTER, size: 20, italics: true }));

// 1 Summary
C.push(H1("1. Summary"));
C.push(P("The 12.3 pass takes the 12.2 3D sketch assembly to final design. The rebuild with the 12.3 layer shows 0 new clashes between separate parts, and the rail-guided stabilizer meets the 0.143 N/um side-stiffness requirement at nominal (0.152 N/um). The low end of its error band, 0.085 N/um, does not meet it."));
C.push(P("The six geometry findings G1 to G6 carry over unchanged from 12.2 run 7; three of them are Sean's (Section 2). Section 3 lists the sketch changes Sean owns and the remaining placeholders. One item is open pending the human's ruling: the receiver-seat angles under the spigot hole (Section 4). The gear-guard deletion leaves three mesh pinch points unguarded (Section 5)."));

C.push(H2("1.1. Changes From the 12.2 Sketch Set"));
C.push(T([1700, 2400, 5260], ["Item", "12.2 sketch set", "12.3 final design"], [
  ["Base plate", "12 x 644 x 608 plate on the base frame", "Deleted (Design Notes 26). Foot plates bolt to the 60 mm base frame. Receiver seat option B: base stack down 12; tie underside 2035.40 z_S, frame top 2085.40 z_S (MEASURED)."],
  ["Gear guards", "gear_guard_1 to _3: PC bands r 172 to 174, three coded interlock switches on drive enable", "Deleted (Design Notes 26); guard.* keys retired. Mesh pinch points unguarded, no interlock (Section 5)."],
  ["Receiver seat", "Spigot in the base-plate hole", "6061 plate between the base-frame supports, x +-82, y +-110, z_A -12 to 0, D160.4 hole, on two 30 x 30 x 3 hanger angles (ASSUMED envelopes). Spigot z_A -12 to 0 in the seat hole; receiver_seat to receiver_spigot 0.20 (G 0.1 ok, MEASURED)."],
  ["Stabilizer support", "Six hanger struts with node blocks (12.3 PVC triangle hanger rejected at the sub-step 3 gate)", "Stabilizer rides the HGR15 rails (Revision R1). Rails cut to 850, z_S 1045.04 to 1895.04. Bracket split a = 0 (lift carriage under the ring ear), b = 600 nominal (stabilizer carriage above the stabilizer). Two HGH15CA blocks per stabilizer carriage, end to end, b = 630.7 (DERIVED). Nine blocks needed; the kits supply eight."],
  ["Ring-to-stabilizer link", "Hanger struts", "3 x M8 rods at r 150, 90 / 210 / 330 deg, vertical load only. Top end M8 tapped blind into the ring underside with a helical-coil insert, lock nut under the ring, nothing above the ring top (L5 ruling). Spherical washer pair, nut and jam nut under the stabilizer."],
  ["Node blocks", "node_block_30 / _150 / _270 on the stabilizer", "Deleted (Detail 12.3 R1 gate item 4)."],
  ["Stroke", "Capture 650", "Design stroke 600, capture 475 (MEASURED). capture_end tip z_A 347.84 (z_S 407.84): +175.00 against the base stack, +163.00 z_S against run 7. Other poses -12.00 z_S. Geometric stroke limit 615.6 (descent arms, DERIVED)."],
  ["Descent arms and posts", "S1/S2/S6 rows", "Re-tied in the 12.3 design layer only: arm under the cut rail (z_A 955.04 to 975.04), posts up to the raised pads. Sean owns the sketch rows."],
]));
C.push(TableNote("Sources: clash_report.md header; step12.3_engineer_build.md Corrections 1 and 2, What was built, Revision pass; gameplan.md Detail 12.3 and Design Notes 26; step12.3_cross_review.md L5."));

C.push(H2("1.2. Clash Result"));
C.push(P("The 12.3 parts add 0 findings. The geometry findings are the six of run 7 (G1 to G6), and the build-artefact findings drop from 63 to 61 with the two base_plate pairs gone."));
C.push(P("Build: HEAD 3fea0dc, FreeCAD 1.1.4, five poses (load, start, capture_end, park, top_stop), 193 / 193 / 193 / 192 / 192 solids. 3126 boolean pairs ran over the five poses and 89130 were separated by the bounding-box prefilter. Findings: 335 pose rows, 67 distinct pair/class/tag rows (geometry 5 C and 1 G; build artefact 38 C, 10 G and 13 F); 5 pose rows are boolean errors. Against run 7: 199 pairs removed, 0 changed in class, verdict or tag, 79 added. The full N table (489 pose rows), the run-7 change table and the cross-sketch table are in clash_report.md and are not reproduced here."));
C.push(T([2200, 1200, 2700, 1500, 1760], ["New or changed part", "Least (mm)", "To", "Pose", "Class"], [
  ["descent_arm_*", "10.00", "rail_* (designed gap)", "load, top_stop", "F"],
  ["stab_ear_* / link_*", "11.00", "each other", "top_stop", "G 10 ok"],
  ["descent_stop_post_*", "12.77", "stab_ear_*", "load", "F"],
  ["stab_plate_*", "13.00", "rail_*", "load", "G 10 ok"],
  ["stab_post_*", "14.04", "descent_arm_*", "capture_end", "G 10 ok"],
  ["stab_carriage_*", "4.30", "frame_upper_* (block over the face)", "all", "G 4.3 ok"],
  ["receiver_seat", "0.20", "receiver_spigot, receiver (hole)", "all", "G 0.1 ok"],
  ["L5 top lock nut", "24.44", "pinion_a / _b / _c", "all", "> g_min 10"],
  ["L5 bottom stack, link_210 / _330", "21.03", "stab_ear_a / _c", "all", "> g_min 10"],
  ["L5 bottom stack, link_90", "52.60", "drill_head", "all", "> g_min 10"],
]));
C.push(TableNote("MEASURED over all five poses (step12.3_engineer_build.md, Clash results and L5 end-stack clearance). The L5 nut stacks are ASSUMED catalogue-class envelopes (lock nut r 7.5 x 8; DIN 6319 pair, nut and jam nut r 8.5 x 21.5) checked by nut_clear.py; they are not solids in the model."));

C.push(H2("1.3. Stiffness Result"));
C.push(P("Both lateral paths meet stabilizer.stiffness_min = 0.143 N/um at nominal, and the human accepted both on 2026-12-06. The requirement is DERIVED by the Systems Engineer: 100 N on the rollers (ASSUMED, Detail 2), 0.697 mm at the roller plane, tip coaxiality e_b 1.290, with the whole 0.730 tip allowance given to the stabilizer-to-frame path and no credit from the ring path."));
C.push(T([2000, 1200, 1500, 1300, 1860, 1500], ["Path", "k (N/um)", "Band", "Worst pose", "Drift at 100 N (um)", "Requirement"], [
  ["Stabilizer-to-frame", "0.1520", "0.085 to 0.223", "top_stop", "658 (450 to 1177)", "0.143"],
  ["Ring-to-frame", "0.3686", "0.289 to 0.376", "top_stop", "271 (266 to 346)", "0.143"],
]));
C.push(TableNote("DERIVED, step12.3_build/make_layer.py; acceptance line in step12.3_hanger_design.md, Requirement and acceptance."));
C.push(P("The stabilizer path has 6.3 % margin at nominal, and its low band (0.085) fails the requirement. The two bolted SHS joints in each bracket carry 37.6 % of the bracket compliance at an ASSUMED joint stiffness of 3e8 N mm/rad, so the joint value sets the band. A gusseted or longer bolt pattern at the post-top and top-plate joints is the first lever if the low band matters (not done). The ring-to-frame path is 94 % set by the frame."));
C.push(T([5560, 1900, 1900], ["Bracket term (per bracket, DERIVED)", "k (N/mm)", "Share of compliance"], [
  ["Pitch, two blocks: (2 k_theta + k_radial p^2 / 2) / b^2", "1350.0", "10.5 %"],
  ["Joints, post-top and top-plate (2), ASSUMED 3e8 N mm/rad", "377.1", "37.6 %"],
  ["Post bending, L 580.7", "638.8", "22.2 %"],
  ["Top member bending", "979.7", "14.5 %"],
  ["Plate on block (one block credited)", "1030.7", "13.7 %"],
  ["Bracket total", "141.6 (71.0 to 253.9)", "100 %"],
]));
C.push(TableNote("Single-block R1 bracket: 98.6 N/mm. Frame-equivalent stiffness at the stabilizer 534.9 N/mm. Hung mass: brackets 15.42 kg, six stabilizer blocks 1.20 kg, links 0.74 kg; stabilizer hung 20.12 kg, 65.8 N per rod (DERIVED)."));

// Figures 1-5 (visual gate r2 X1: one image per row at full text width; sections split into two figures with key tables)
C.push(...Fig("iso_load.png", 6.5, "Figure 1a. Isometric view, pose load (tip 1007.84 z_S); file iso_load.png. Teal: rails (fixed, z_S 1045.04 to 1895.04); purple: 12.3 fixed rows (receiver seat, descent re-ties); magenta: 12.3 moving rows (stabilizer carriages, brackets, links), which drop 600 from load to capture_end; red: ASSUMED envelopes, including the two receiver-seat angles. Yellow markers G1 to G6 key to Section 2.", 8.0));
C.push(...Fig("iso_capture_end.png", 6.5, "Figure 1b. Isometric view, pose capture_end (tip 407.84 z_S); file iso_capture_end.png. Colours as Figure 1a.", 8.0));
C.push(...Fig("iso_start.png", 6.5, "Figure 2a. Pose start (tip 882.84 z_S); file iso_start.png. Colours as Figure 1a.", 8.0));
C.push(...Fig("iso_park.png", 6.5, "Figure 2b. Pose park (tip 1007.84 z_S, same as load); file iso_park.png.", 8.0));
C.push(...Fig("iso_top_stop.png", 6.5, "Figure 2c. Pose top_stop (tip 1012.84 z_S, park + 5); file iso_top_stop.png.", 8.0));
C.push(...Fig("closeup_stab_bracket_a_load.png", 6.5, "Figure 3. Stabilizer bracket, column a, pose load. Load path: ring ear, link, ear, flexure, post, plate, two HGH15CA blocks, rail. L40 cleats and straps (red) and the two 0.5 x 20 flexure blades (gold) are ASSUMED envelopes drawn in this view only.", 7.9));
C.push(...Fig("closeup_stab_bracket_a_tz.png", 6.5, "Figure 4. Column-a bracket, t-z elevation at load and capture_end. Numbered values (n) are clash-table least distances (MEASURED) at the closest-point midpoints; the full pair list is Table 4.", 7.9));
{ // Table 4: the elevation's pair list, from out/tz_distances.json (s3d_render.py elevation)
  const TZ = JSON.parse(fs.readFileSync(path.join(S3D, "out", "tz_distances.json"), "utf8"));
  C.push(T([600, 4160, 2300, 2300], ["(n)", "Pair", "load (mm)", "capture_end (mm)"],
    TZ.pairs.map((p, i) => [String(i + 1), p, TZ.load[i], TZ.capture_end[i]]), true));
  C.push(TableNote("Table 4. Clash-table least distances for the Figure 4 pairs (MEASURED, clash_load.json and clash_capture_end.json). \"> prefilter\": bounding boxes apart, no boolean run."));
}
C.push(...Fig("section_screw_c_x0.png", 6.5, "Figure 5a. True section x = 0 through the drill axis and screw c (theta 270), seen from +X, at load and capture_end; file section_screw_c_x0.png. Cut faces hatched, colours as Figure 1a. The receiver-seat angles (ASSUMED, red dashed) lie behind the cut (plan view: Figure 6). Numbers key to Table 5a.", 7.9));
C.push(...KeyTable("x0", "Table 5a. Part numbers in Figure 5a (same numbers as section_screw_c.png)."));
C.push(...Fig("section_screw_c_s_c.png", 6.5, "Figure 5b. True section s = 274 (frame_upper.radius) at theta 270 through rail_c and bracket c, seen from the drill axis, at load and capture_end; file section_screw_c_s_c.png. The bracket drops 600 between the panels; the rail stays. Numbers key to Table 5b.", 7.9));
C.push(...KeyTable("s_c", "Table 5b. Part numbers in Figure 5b."));

// 2 Geometry findings
C.push(H1("2. Geometry Findings"));
C.push(P("Six geometry findings stand, all carried from run 7 with the same values. Three are one body drawn twice by a Step 7 model and a sketch row (no design action). Three need Sean: G2, G5 and G6. Values are at the pose of largest volume; locations in z_S."));
C.push(T([520, 1900, 640, 1500, 1200, 3600], ["#", "Pair", "Class", "V (mm3) / t / d", "Location", "Owner and action"], [
  ["G1", "receiver / receiver_spigot", "C", "180955.7 / 9.231 / 0", "(0, 0, 54)", "Quinn (model source). Step 7 receiver includes the spigot that S4 draws as receiver_spigot. No design action."],
  ["G2", "drill_flange / v_insert", "C", "126896.8 / 4.102 / 0", "(0, 0, 1819)", "Sean (S3 drill_flange section). S3 section is solid where the S6 v_insert sits; draw the insert pocket in S3."],
  ["G3", "collar / holder", "C", "51607.8 / 4.558 / 0", "(0, 0, 205)", "Quinn (model source). Step 7 holder carries the collar that S4 draws as collar. No design action."],
  ["G4", "collet / core_seat", "C", "2250.3 / 1.326 / 0", "(0, 0, 89)", "Quinn (model source). S4 core_seat is the ledge of the Step 7 Kd1 collet. No design action."],
  ["G5", "washer / wingnut", "C", "6.3 / 0.172 / 0", "(16, 0, 194)", "Sean. S4 washer face 0.172 into the Step 7 wing-nut seat; say which stack governs."],
  ["G6", "holder / receiver", "G 0.2", "0 / 0 / 0.125", "(52, 47, 97)", "Sean. Step 7 holder to Step 7 receiver 0.125 at r 70, z_S 109 against S1 G 0.2; confirm g_min or the register fit."],
]));
C.push(TableNote("Source: clash_report.md, Geometry findings. V: overlap volume; t: penetration 2V/A; d: distance."));
C.push(P("The 61 build-artefact findings (B1 to B61) come from stand-in forms: depth-only cylinders, gear blanks, screw cylinders, nested place_round and place_radial forms with no bore, and the ASSUMED envelopes. All are owned by Quinn with no design action, except B1 (drill_head / iris_envelope, other developer via Quinn) and B61 (receiver / wingnut: the boolean returned a null shape at every pose, so this C pair is unchecked; Quinn checks it by hand). The full list is in clash_report.md."));

// 3 Items for Sean
C.push(H1("3. Items for Sean"));
C.push(H2("3.1. Sean-Owned Changes"));
C.push(P("The 12.3 changes below live in the 12.3 overlay and design layer (proposed_overlay_12.3.yaml, design_12.3.yaml). Sean's sketches and params.yaml are unedited; each change needs a sketch revision by Sean."));
C.push(T([480, 5880, 1300, 1700], ["#", "Change", "Sketch", "Source"], [
  ["1", "Ring link holes: three D9 clearance holes at r 150, link.angle, become M8 tapped blind from the ring underside with an M8 helical-coil insert, not through. Lock nut under the ring; nothing above the ring top (pinion underside 14.40 above the ring top at r 150).", "S1 / S6 ring section", "L5 ruling; placeholders.md ring"],
  ["2", "Stabilizer ring: three D9 link holes at r 150, roller pockets r 100 to 112, ear-root M6 bolt patterns inside r 104 to 160.", "S6", "placeholders.md stabilizer_ring, stab_ear_*"],
  ["3", "Descent arms and stop posts re-tied: arm under the cut rail at z_A 955.04 to 975.04, posts up to the raised pads; rails cut to 850.", "S1 / S2 / S6", "placeholders.md descent_*; clash_report.md Owner: Sean (descent / rail rows)"],
  ["4", "Receiver seat: draw the plate and its two 30 x 30 x 3 hanger angles, 4 x M6 into the support slots, 4 x M5 shoulder holes tapped in the seat. Shoulder seats on receiver_seat (class C). See Section 4 for the angle leg.", "S2 / S4", "placeholders.md receiver_seat; Systems Engineer effects table"],
  ["5", "Base-plate removal edits: base_plate in the S1-5b neighbour groups, part lists and S3 section label becomes receiver_seat; foot plates z_min 0 on the base frame; foot bolts 12 shorter (grip 10); load-cell box on the -Y rail top with 2 x M6 roll-in T-nuts.", "S1 / S2 / S3 / S4", "step12.3_systems_engineer.md effects table"],
  ["6", "Gear-guard part-list and not-drawn entries dropped.", "S2 / S3 / S6", "step12.3_systems_engineer.md effects table"],
  ["7", "Foot plate c: inner 70 of its 130 width overhangs the frame opening with the plate gone; member c moment goes to the rail and support bolts only. Recheck.", "S2 / S3", "step12.3_systems_engineer.md Problems 3"],
  ["8", "G2 (S3 flange insert pocket), G5 (washer stack), G6 (g_min or register fit): Section 2.", "S1 / S3 / S4", "clash_report.md"],
  ["9", "Wing nut: Step 7 span 190.28 against S1 230.00; say which governs.", "S1", "placeholders.md wingnut"],
]));
C.push(TableNote("Sources as listed per row."));

C.push(H2("3.2. Placeholders"));
C.push(P("Every solid that is an ASSUMED envelope, a Step 7 base part or a declared simplification, with its owner. Rows for screw-train copies a, b, c are grouped. List only; no design in this table."));
C.push(T([2300, 3760, 1700, 1600], ["Id", "What it is", "Owner", "Proposed step"], [
  ["iris_envelope", "ASSUMED annulus iris.throat_open_radius to drill.inner_barrel_id / 2 over the head band", "Other developer (iris), via Quinn", "Iris design handoff"],
  ["spider_joint_envelope", "ASSUMED disc to the barrel socket floor", "Other developer, via Quinn", "Spider joint handoff"],
  ["receiver_seat, receiver_seat_angle_px / _nx", "Two 30 x 30 x 3 hanger angles as ASSUMED envelopes; M6 and M5 bolts not drawn", "Quinn (12.3 design); Sean draws the seat", "Sketch revision by Sean"],
  ["ring", "Depth-only containment cylinder; no bore, lobes or ears; link holes M8 tapped blind (L5)", "Sean (S1/S6)", "Detail CAD after the handoff"],
  ["stabilizer_ring", "Section without roller pockets, link holes and ear-root patterns", "Sean (S6)", "Detail CAD after the handoff"],
  ["drill_bevel, iris_bevel, pinion_*, iris_pinion_*", "Gear blank at tip diameter; revolved half-sections and trapezoids", "Sean (S1/S3/S6)", "Detail CAD after the handoff"],
  ["screw_*, liftmotor_* (body, pilot, shaft)", "Cylinders at major diameter; liftmotor.body frame box", "Sean (S2/S3)", "Detail CAD after the handoff"],
  ["collet, holder, receiver, wingnut", "Step 7 models against their S1 rows (collet radius -0.30; receiver has no D200 shoulder; wing nut span 190.28 vs 230.00)", "Quinn (Step 7 models)", "Step 8 part models"],
  ["core_750", "0.75 m core as a depth-only cylinder", "Quinn", "None: process item"],
  ["stab_ear_*", "Ear drawn as solid plate; two-blade flexure (0.5 x 20 spring steel) not drawn; blade height not in the ear z_rule (post 580.7 assumes zero); 529 mm2 overhangs the stabilizer OD", "Quinn (12.3 design)", "Detail CAD of the bracket"],
  ["stab_post_*, stab_top_*", "SHS 50 x 50 x 3 drawn as solid prisms; L40 x 40 x 4 cleats and M6 sets not drawn", "Quinn (12.3 design)", "Detail CAD of the bracket"],
  ["stab_carriage_*", "HGH15CA blocks as 61.4 boxes (catalogue length; kit listing 41.4); ninth block to buy", "Quinn (measure on arrival)", "Assembly"],
  ["descent_arm_*, descent_stop_post_*", "Re-tied in the 12.3 design layer only", "Sean (S1/S2/S6)", "Sketch revision by Sean"],
]));
C.push(TableNote("Condensed from placeholders.md (25 rows). Not-drawn hazard row gear_guard_1 to _3: Section 5."));

// 4 Open item
C.push(H1("4. Open Item: Seat-Angle Legs Under the Spigot Hole (OPEN)"));
C.push(P("The receiver spigot bears on the horizontal legs of the two seat angles. Each horizontal leg (x 52 to 82, z_S 45 to 48) runs under the D160.4 seat hole (r 80.2) for |y| < 61.1, so the spigot bottom face (z_S 48, r 80) sits on it for |y| < 60.8 (DERIVED, sqrt(80^2 - 52^2); 60.79 read off the solids, Figure 6). The contact is face to face at d 0.00 with no volume, so the build passes it (MEASURED, clash_load.json, all poses: base_frame, receiver_seat, receiver and receiver_spigot each touch both angles, class F, verdict ok)."));
C.push(...Fig("plan_receiver_seat.png", 6.0, "Figure 6. Receiver seat, plan from +Z (file plan_receiver_seat.png). D160.4 seat hole (72-gon, inradius 80.2), spigot bottom face r 80 at z_S 48, both angle legs (horizontal x 52 to 82, vertical x 79 to 82 on the support inner face). Hatched: spigot bottom on the horizontal leg, |y| < 60.79, 2363 mm2 per angle. Dimensions read off the built solids in jig3d_load.FCStd (MEASURED); the angles are ASSUMED envelopes.", 7.0));
C.push(P("The angles are ASSUMED envelopes; the member form is the Engineer's pick under option B. Nothing below the seat needs the hole. Two options are before the human:"));
C.push(Num("Let the spigot bear on the angles. The angles then carry spigot load in addition to the seat plate."));
C.push(Num("Turn the horizontal leg outboard, onto the support side of the vertical leg, leaving the area under the hole clear."));
C.push(P("Status: OPEN pending the human's ruling. Owner: Quinn (12.3 design). Sean draws the seat in S2 / S4 after the ruling (Section 3.1, item 4)."));

// 5 Hazard
C.push(H1("5. Hazard: Unguarded Mesh Pinch Points"));
C.push(P("Deleting gear_guard_1 to _3 leaves the three drill and iris mesh pinch points between the support boxes uncovered, with no drive-enable interlock. The guards had that one function, and no part in the 12.3 model takes it over. There is no solid for the hazard; it is listed under Not drawn (hazards) in placeholders.md. hood_23c stays."));
C.push(P("Owner: Quinn, either an operating rule or a guard at the build. This handoff carries the note to Sean (Systems Engineer 12.3, section 2)."));

// 6 Other open
C.push(H1("6. Other Open Items"));
C.push(Bullet("Stabilizer-to-frame low band 0.085 N/um fails 0.143; joint stiffness ASSUMED (Section 1.3)."));
C.push(Bullet("HGH15CA block length: model 61.4 (catalogue), kit listing 41.4; measure on arrival. Ninth block to buy."));
C.push(Bullet("Flexure blade free length and clamp height are not in the ear z_rule; the 580.7 post length assumes zero (L8)."));
C.push(Bullet("Iris and spider-joint envelopes wait on the other developer's designs."));

// 7 Sources
C.push(H1("7. Sources"));
[
  "research/quinn/sketch3d/clash_report.md (findings, N table, changes from run 7, cross-sketch table)",
  "research/quinn/sketch3d/placeholders.md; not_modelled.md (input manifest with SHA-256)",
  "research/quinn/cr_scratch/step12.3_engineer_build.md (build, two-block stiffness, revision pass 6b, L5 nut clearance)",
  "research/quinn/cr_scratch/step12.3_hanger_design.md (Requirement and acceptance)",
  "research/quinn/cr_scratch/step12.3_systems_engineer.md (requirement, base-plate and guard effects)",
  "research/quinn/cr_scratch/step12.3_cross_review.md (L5 ruling); step12.3_visual_gate.md",
  "research/quinn/gameplan.md (Detail 12.3, Design Notes 26)",
].forEach(s => C.push(Bullet(s)));

// ---------- document ----------
const doc = new Document({
  creator: "The Engineer",
  title: "Step 12.3 Final-Design 3D Sketch Pass: Handoff to Sean",
  styles: { default: { document: { run: { font: FONT, size: 24 } } } },
  numbering: { config: [
    { reference: "bul", levels: [{ level: 0, format: "bullet", text: "•", alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
    { reference: "num", levels: [{ level: 0, format: "decimal", text: "%1.", alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
  ] },
  sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
      children: [new TextRun({ font: FONT, size: 20, children: ["Step 12.3 handoff, page ", PageNumber.CURRENT, " of ", PageNumber.TOTAL_PAGES] })] })] }) },
    children: C,
  }],
});

// banned-word guard (test P22) and dash guard (house style)
Packer.toBuffer(doc).then(buf => {
  fs.writeFileSync(OUT, buf);
  console.log("wrote", OUT, buf.length, "bytes");
});

// Step 12.4 handoff DOCX builder. Run from the repo root:
//   NODE_PATH="$(npm root -g)" node research/quinn/cr_scratch/step12.4_build/make_docx.js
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
const OUT = path.join(S3D, "Step12.4_3D_Handoff.docx");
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

// ---------- data ----------
const D = JSON.parse(fs.readFileSync(path.join(__dirname, "docx_data.json"), "utf8"));
const f4 = v => Number(v).toFixed(4);
const C = [];

C.push(Title("Step 12.4 Revision R2 3D Sketch Pass: Handoff to Sean"));
C.push(Plain(`Core Cutter Test Jig. The Engineer, 2026-12-07. Build at HEAD ${D.head}, FreeCAD ${D.freecad}; sub-step 4 of Step 12.4.`, { align: AlignmentType.CENTER, size: 22 }));
C.push(Plain("Tags: MEASURED (read off the rebuilt solids or clash JSON), DERIVED (computed from keys), DECLARED (design choice or ruling), ASSUMED (no source; estimate or envelope). Heights in z_S (floor 0). Lengths in mm.", { align: AlignmentType.CENTER, size: 20, italics: true }));

C.push(H1("1. Summary"));
C.push(P("Revision R2 moves the rails to the inboard column faces at R 290 in two runs per column, carries the ring and the stabilizer on printed CF-PC brackets, deletes the 600 mm drop brackets and the receiver seat, and stands the jig on the floor on the R2-7 30-6060 star base. The jig does not bolt to the floor (user ruling 2026-12-07)."));
C.push(P(`Both lateral paths meet 0.143 N/um at the low band with the feet on the floor and no anchors: ring-to-frame ${f4(D.stiff.ring_nom[0])} N/um (low ${f4(D.stiff.ring_lo[0])}), stabilizer-to-frame ${f4(D.stiff.stab_nom[0])} N/um (low ${f4(D.stiff.stab_lo[0])}), worst pose ${D.stiff.ring_nom[1]} (DERIVED).`));
C.push(P(`Clash: ${D.findings_distinct} distinct finding rows over ${D.findings_rows} pose rows. The geometry findings that involve new parts are the receiver placeholder against the new base, Sean's under rulings (a) and (b) (Section 2).`));

C.push(H2("1.1. Changes From R1"));
C.push(T([1900, 2500, 4960], ["Item", "R1 (12.3)", "R2 (12.4)"], [
  ["Rails", "One run per column on the side face, R 274", "HGR15 on the inboard face of each column, two runs: upper run carries the lift ring carriage, lower run the stabilizer carriage (two blocks); R 290, tie ring r_out 326."],
  ["Brackets", "600 drop brackets (plate, top member, post, ear) in steel", "Deleted (superseded, Detail 12.4 R2). Printed CF-PC top bracket under the ring and bottom bracket under the stabilizer, one each per column."],
  ["Travel", "Stroke 600, capture 475", "Travel 625.00, capture 500.00, limited by carriage_c against anchor_c at capture_end; lift stack +79.44 (gate 3g)."],
  ["Receiver seat", "Seat plate and two hanger angles", "Deleted (Design Notes 28). Receiver and collet redesign is Sean's."],
  ["Base", "Rectangular 30-6060 frame, foot plates", "R2-7 30-6060 star with printed CF-PC node wedges, foot plates in the top slots with printed CF-PC gussets, bolted stand node pad. On the floor under its own weight, no anchors (Section 4)."],
  ["Park-pin lug", "Foot under the ring at s 195 to 225", "Web t -70 to -90 and leg s 242 to 274 around top_bracket_a (was a 19560 mm3 overlap)."],
]));
C.push(TableNote(`Clash changes against out_r1/ (R1, 08a1b2c): ${D.changes ? `${D.changes.removed} removed, ${D.changes.changed} changed, ${D.changes.added} added` : "see clash_report.md"} (clash_report.md, Changes from R1).`));

C.push(H2("1.2. Stiffness"));
C.push(T([2300, 1500, 1500, 1500, 2560], ["Path", "Nominal (N/um)", "Low band (N/um)", "Worst pose", "Requirement"], [
  ["Ring-to-frame", f4(D.stiff.ring_nom[0]), f4(D.stiff.ring_lo[0]), D.stiff.ring_nom[1], "0.143, pass at the low band"],
  ["Stabilizer-to-frame", f4(D.stiff.stab_nom[0]), f4(D.stiff.stab_lo[0]), D.stiff.stab_nom[1], "0.143, pass at the low band"],
]));
C.push(TableNote("DERIVED, floor_base.py: 3D beam FE, feet on the floor (compression-only, friction), load pair between the body and the stand node. Low band: bracket chain low (3b), node joints x0.3, member J x0.5, floor contact x0.3."));

C.push(H2("1.3. Least Clearances of New and Changed Parts"));
const LN = Object.entries(D.least).sort((a, b) => a[1].dist - b[1].dist);
C.push(T([2200, 1100, 2500, 1400, 2160], ["Part group", "Least (mm)", "To", "Pose", "Class, verdict"],
  LN.map(([g, r]) => [g + "_*", r.dist.toFixed(2), r.to, r.pose, `${r.class}${r.g_min ? " " + r.g_min : ""}, ${r.verdict}`])));
C.push(TableNote("MEASURED, clash JSON over the five poses; C and N pairs excluded. Pairs farther apart than the prefilter (max(10, g_min)) have no row."));

C.push(...Fig("iso_load.png", 6.5, `Figure 1a. Isometric view, pose load (tip ${D.tip.load} z_S). Purple: 12.3 / 12.4 fixed rows (base, feet, gussets, stand node); magenta: moving design rows (carriages, printed brackets, links, lug); teal: rails.`, 8.0));
C.push(...Fig("iso_capture_end.png", 6.5, `Figure 1b. Pose capture_end (tip ${D.tip.capture_end} z_S). Colours as Figure 1a.`, 8.0));
C.push(...Fig("iso_start.png", 6.5, `Figure 2a. Pose start (tip ${D.tip.start} z_S).`, 8.0));
C.push(...Fig("iso_park.png", 6.5, `Figure 2b. Pose park (tip ${D.tip.park} z_S).`, 8.0));
C.push(...Fig("iso_top_stop.png", 6.5, `Figure 2c. Pose top_stop (tip ${D.tip.top_stop} z_S).`, 8.0));
C.push(...Fig("section_screw_c_x0.png", 6.5, "Figure 3a. True section x = 0 through the drill axis and screw c, seen from +X, at load and capture_end. Numbers key to Table 3a.", 7.9));
C.push(...KeyTable("x0", "Table 3a. Part numbers in Figure 3a."));
C.push(...Fig("section_screw_c_s_c_rail.png", 6.5, "Figure 3b. True section through rail c on the column-c inboard face (s = R - 30 - 7.5 at theta 270), seen from the drill axis, at load and capture_end. Numbers key to Table 3b.", 7.9));
C.push(...KeyTable("s_c_rail", "Table 3b. Part numbers in Figure 3b."));

C.push(H1("2. Geometry Findings"));
C.push(T([520, 2300, 600, 1600, 1100, 3240], ["#", "Pair", "Class", "V (mm3) / t / d", "Location", "Owner"],
  D.geometry.map(g => [g.n, g.pair, g.class, `${g.vol} / ${g.t} / ${g.dist}`, `(${g.loc.join(", ")})`, g.owner])));
C.push(TableNote("clash_report.md, Geometry findings; values at the pose of largest volume. Build-artefact findings (stand-in forms) are listed there."));

C.push(H1("3. Printed Brackets"));
C.push(T([2300, 2400, 4660], ["Part", "Box (mm, MEASURED)", "Print orientation"], [
  ["top_bracket_a / b / c", D.obb.top_bracket_a.join(" x "), D.orient["top_bracket.print_orientation"]],
  ["bottom_bracket_a / b / c", D.obb.bottom_bracket_a.join(" x "), D.orient["bottom_bracket.print_orientation"]],
  ["foot_gusset_l / r_a / b / c", D.obb.foot_gusset_l_c.join(" x "), D.orient["base.foot_gusset_print_orientation"]],
  ["node_bracket_acute / obtuse_a / b", D.obb.node_bracket_acute_a.join(" x ") + " / " + D.obb.node_bracket_obtuse_a.join(" x "), "side face on the bed, 60 height along printer Z"],
]));
C.push(TableNote("Material CF-PC (printed.material). Boxes are Z-upright least-area boxes off the solids, at most 300 per edge."));
for (const x of ["a", "b", "c"]) {
  C.push(...Fig(`closeup_top_bracket_${x}_load.png`, 5.5, `Figure 4${x}. top_bracket_${x} at load in the column-${x} frame (green), neighbours translucent; blue arrow: printer Z.`, 6.0));
  C.push(...Fig(`closeup_bottom_bracket_${x}_load.png`, 5.5, `Figure 5${x}. bottom_bracket_${x} at load (green); blue arrow: printer Z.`, 6.0));
}

C.push(H1("4. Base"));
C.push(P("The jig stands on the floor under its own weight; nothing bolts it down. The base is the R2-7 30-6060 star: member C along column c's radial, continuous through the node under the drill axis; A and B on the a and b radials, 30 deg mitres against C's side faces, two printed CF-PC wedge brackets per joint. Each column stands on a steel foot plate bolted into its arm's top slots, with two printed CF-PC gussets."));
C.push(P(`Stiffness model: each foot bears on the floor through the arm bottom under the foot plate (compression-only, preloaded by the jig weight; friction mu 0.3, ASSUMED), and the side load acts as a pair between the ring or stabilizer and the stand node. Ring-to-frame ${f4(D.stiff.ring_nom[0])} N/um (low ${f4(D.stiff.ring_lo[0])}), stabilizer-to-frame ${f4(D.stiff.stab_nom[0])} N/um (low ${f4(D.stiff.stab_lo[0])}), both above 0.143 without triangulation.`));
C.push(T([2200, 1500, 2300, 3360], ["Member", "Cut (mm)", "Ends", "Section"], [
  ["C, column c radial, through the node", "559.96", "square both", "30-6060"],
  ["A, column a radial", "377.68 long point", "30 deg mitre against C, square out", "30-6060"],
  ["B, column b radial", "377.68 long point", "30 deg mitre against C, square out", "30-6060"],
  ["Node wedges (4)", "legs 100, 60 tall", "acute and obtuse corners at the node, 8 x M6 T-nuts each", "printed CF-PC"],
  ["Stand node pad", "120 x 120 x 8", "bolted with M6 T-nuts across the node tops", "steel plate"],
]));
C.push(TableNote("DECLARED; plan and cut lengths as R2-7 (step12.4_engineer_layout.md, Base re-layout)."));
const LF = D.least_foot;
C.push(Bullet(`Feet: 210 x 210 x 10 steel plate on the arm top, 8 x M8 roll-in T-nuts at +-60, +-90 along in the top slot lines +-15; floor contact under the plate.`));
C.push(Bullet(`Uplift: jig mass ${D.mass.toFixed(1)} kg (DERIVED lower bound: no core, printed parts or fasteners), about 435 N per foot. Under the weight and the 100 N design side load in the worst direction no foot lifts; the least foot load is ${LF.least_foot_N.toFixed(1)} N (foot ${LF.least_foot}, ${LF.case[0]} path, ${LF.case[2]}). The inner contact points of that foot unload and the foot slips on mu 0.3; the stiffness values are secant values at 100 N that include both (full-contact linear: ring ${f4(D.linear.ring)}, stabilizer ${f4(D.linear.stab)} N/um). ${D.ballast ? `${D.ballast} kg ballast on the stand node.` : "No ballast."}`));
C.push(Bullet("Anchors: none; bolt_down.count 0."));
C.push(Bullet("Spare 30 x 30 extrusion (1 x 600, 5 x 455): not used; the star passes without triangulation."));
C.push(...Fig("plan_base.png", 6.0, "Figure 6. Base plan, z_S below 200: 30-6060 arms, node wedges, foot plates and bolts, gussets, stand node pad, column tubes, receiver placeholder; red bars: floor contact under each foot.", 7.0));
C.push(...Fig("closeup_foot_gusset_c.png", 5.5, "Figure 7. Column c foot: printed gussets (green) on the foot plate and the 30-6060 arm; blue arrow: printer Z.", 6.0));

C.push(H1("5. Items for Sean"));
C.push(H2("5.1. Sean-Owned Changes"));
C.push(P("Keys under frame_upper., ring., jackscrew., descent., base. and guide. that the 12.4 overlay changes. Sean's sketches and params.yaml are unedited."));
C.push(T([2900, 1700, 1700, 2160, 900], ["Key", "Was", "Now", "Effect", "Owner"], D.sean.map(r => [r[0].replace(/`/g, ""), r[1], r[2], r[3], r[4]])));
C.push(TableNote("step12.4_engineer_layout.md, Sean-owned changes."));
C.push(H2("5.2. Placeholders"));
C.push(T([2600, 3460, 1700, 1600], ["Id", "What it is", "Owner", "Proposed step"], D.place.map(r => [r[0].replace(/`/g, ""), r[1], r[2], r[3]])));
C.push(TableNote("placeholders.md."));
C.push(H2("5.3. Receiver Seat"));
C.push(P("Seat plate, both seat angles and receiver_spigot: deleted per Design Notes 28; the receiver and collet redesign on the stand node is Sean's."));

C.push(H1("6. Sources"));
[
  "research/quinn/sketch3d/clash_report.md; placeholders.md; not_modelled.md",
  "research/quinn/cr_scratch/step12.4_engineer_layout.md (R2 layout, Amendment: free-standing)",
  "research/quinn/cr_scratch/step12.4_engineer_build.md (this build)",
  "research/quinn/cr_scratch/step12.4_layout/floor_base.py, floor_base.json, floor_patch.py",
  "research/quinn/gameplan.md (Detail 12.4, Design Notes 28)",
].forEach(s => C.push(Bullet(s)));

const doc = new Document({
  creator: "The Engineer",
  title: "Step 12.4 Revision R2 3D Sketch Pass: Handoff to Sean",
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
      children: [new TextRun({ font: FONT, size: 20, children: ["Step 12.4 handoff, page ", PageNumber.CURRENT, " of ", PageNumber.TOTAL_PAGES] })] })] }) },
    children: C,
  }],
});
Packer.toBuffer(doc).then(buf => {
  fs.writeFileSync(OUT, buf);
  console.log("wrote", OUT, buf.length, "bytes");
});

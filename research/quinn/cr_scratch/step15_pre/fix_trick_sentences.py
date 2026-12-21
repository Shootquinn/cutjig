"""Replace the four comment-flagged sentences in report_outline_review.docx and remove comments 0-4."""
import sys, docx
from docx.oxml.ns import qn
src, dst = sys.argv[1], sys.argv[2]
NEW = {
 "P5.1.": "P5.1. The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris.",
 "P5.2.": "P5.2. The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap.",
 "PB.1.": "PB.1. A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy.",
 "PB.6.": "PB.6. The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it.",
}
d = docx.Document(src)
done = []
for p in d.paragraphs:
    for k, v in NEW.items():
        if p.text.lstrip("\t").startswith(k + " "):
            for tag in ("w:commentRangeStart", "w:commentRangeEnd"):
                for el in p._p.findall(".//" + qn(tag)): el.getparent().remove(el)
            for r in p._p.findall(qn("w:r")):
                if r.find(qn("w:commentReference")) is not None: p._p.remove(r)
            runs = p.runs
            lead = "\t" if p.text.startswith("\t") else ""
            runs[0].text = lead + v
            for r in runs[1:]: r._r.getparent().remove(r._r)
            done.append(k)
# drop comments 0-4 from the comments part
part = d.part.package.part_related_by if False else None
for rel in d.part.rels.values():
    if rel.reltype.endswith("/comments"):
        root = rel.target_part.element if hasattr(rel.target_part, "element") else None
        if root is None:
            from docx.oxml import parse_xml
            root = parse_xml(rel.target_part.blob)
            for c in list(root.findall(qn("w:comment"))): root.remove(c)
            rel.target_part._blob = root.xml.encode() if hasattr(root,'xml') else rel.target_part.blob
        else:
            for c in list(root.findall(qn("w:comment"))): root.remove(c)
assert len(done) == 4, done
d.save(dst)
print("replaced", done)

# Strip the companion comment parts (commentsExtended, commentsIds, commentsExtensible) left orphaned above.
import zipfile, re, os
pat = {"word/commentsExtended.xml": r"<w15:commentEx [^>]*/>",
       "word/commentsIds.xml": r"<w16cid:commentId [^>]*/>",
       "word/commentsExtensible.xml": r"<w16cex:commentExtensible [^>]*?(?:/>|>.*?</w16cex:commentExtensible>)"}
tmp = dst + ".tmp"
with zipfile.ZipFile(dst) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for it in zin.infolist():
        b = zin.read(it.filename)
        if it.filename in pat:
            b = re.sub(pat[it.filename], "", b.decode("utf8"), flags=re.S).encode("utf8")
        zout.writestr(it, b)
os.replace(tmp, dst)

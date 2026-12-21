"""Quinn 2026-12-21: fix two grammar slips in report_outline_review.docx (P3.3, P6.3). Asserts one hit each."""
import zipfile, shutil, sys
src = sys.argv[1]
z = zipfile.ZipFile(src)
items = {n: z.read(n) for n in z.namelist()}
infos = z.infolist(); z.close()
x = items['word/document.xml'].decode('utf-8')
edits = [(' the power off.</w:t>', ' the power is off.</w:t>'),
         ('clamping pressure to core.', 'clamping pressure to the core.')]
for old, new in edits:
    assert x.count(old) == 1, (old, x.count(old))
    x = x.replace(old, new)
items['word/document.xml'] = x.encode('utf-8')
tmp = src + '.tmp'
with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as out:
    for i in infos:
        out.writestr(i, items[i.filename])
shutil.move(tmp, src)
print('2 edits applied')

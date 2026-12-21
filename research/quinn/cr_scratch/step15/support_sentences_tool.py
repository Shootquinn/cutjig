import re, sys
out = 'research/quinn/cr_scratch/step15/step15_engineer_support_sentences.md'
ol = open('report_outline.md', encoding='utf-8').read()
locked = {}
for m in re.finditer(r'<!-- LOCKED L\d+ -->\n([^<]*?)\n<!-- /LOCKED L\d+ -->\n<!-- id: (\S+)', ol, re.S):
    locked[m.group(2)] = m.group(1)
txt = open(out, encoding='utf-8').read()
def fix(m):
    pid = m.group(1)
    w = locked[pid].split()
    q = ' '.join(w[:12]) + ('...' if len(w) > 12 else '')
    return f'**{pid}.** "{q}"'
txt = re.sub(r'\*\*(P[\w.]+?)\.\*\* ".*"', fix, txt)
open(out, 'w', encoding='utf-8').write(txt)
sents = [re.sub(r'\s*\[[^\]]*\]\s*$', '', l.split('. ', 1)[1]) for l in txt.splitlines() if re.match(r'^\d+\. ', l)]
ids = re.findall(r'^\*\*(P[\w.]+?)\.\*\*', txt, re.M)
print('ids', len(ids), 'sentences', len(sents), 'max words', max(len(s.split()) for s in sents))
open('research/quinn/cr_scratch/step15/support_sentences_plain.md', 'w', encoding='utf-8').write('\n\n'.join(sents) + '\n')

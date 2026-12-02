import re,glob,os,csv
B=os.path.dirname(os.path.abspath(__file__))+'/../../'
FIRM={'A':{'M':'McKinsey & Company','B':'Boston Consulting Group','N':'Bain & Company','O':'Oliver Wyman'},
 'B':{'D':'Deloitte','P':'PwC','S':'Strategy& (PwC)','E':'EY'},
 'C':{'K':'KPMG','A':'Accenture','C':'Capgemini Research Institute','I':'IBM Institute for Business Value'},
 'D':{'G':'Gartner','F':'Forrester','K':'Kearney','R':'Roland Berger'},
 'E':{'ADL':'Arthur D. Little','LEK':'L.E.K. Consulting','AM':'Alvarez & Marsal','SK':'Simon-Kucher'}}
rows=[]
for f in sorted(glob.glob(B+'01-source-notes/batch-*.md')):
    batch=os.path.basename(f)[6]
    txt=open(f).read()
    parts=re.split(r'\n(?=### )',txt)
    section=''
    for p in parts:
        # track part-level section in batch F
        for h in re.findall(r'^# (.+)$',p,flags=re.M): section=h
        m=re.match(r'### ([A-Za-z]*-?\d+)\.\s*(.+)',p)
        if not m: continue
        if batch!='F' and m.group(1).isdigit(): continue
        eid,title=m.group(1),m.group(2).strip()
        pre=re.match(r'[A-Za-z]+',eid)
        pre=pre.group(0) if pre else ''
        if batch=='F':
            firm='Regulatory source' if 'PART 1' in section.upper() and 'PART 2' not in section.upper() else ('Independent source' if 'PART 2' in section.upper() else None)
            if firm is None: continue
            fm=re.search(r'\*\*Sources?\*\*:?\s*(.+)',p)
        else:
            firm=FIRM.get(batch,{}).get(pre,'?')
        fm2=re.search(r'\*\*Firm:\*\*\s*(.+)',p)
        date=re.search(r'\*\*Date:?\*\*:?\s*(.+)',p)
        url=re.search(r'https?://[^\s;)\]>`,]+',p)
        acc=re.search(r'\*\*Access:?\*\*:?\s*(.+)',p)
        sig=re.search(r'\*\*(?:Opportunity signal|Signal)[^*]*\*\*:?\s*(.+)',p)
        rows.append(dict(batch=batch,id=eid,firm=firm,title=title.replace('|','/'),
            date=(date.group(1) if date else '').split('(')[0].strip()[:40],
            url=url.group(0).rstrip('.') if url else '',
            access=(acc.group(1) if acc else '')[:80].replace('|','/'),
            signal=(sig.group(1) if sig else '')[:220].replace('|','/')))
os.makedirs(B+'deliverables',exist_ok=True)
with open(B+'deliverables/06-research-library.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
from collections import Counter
c=Counter(r['firm'] for r in rows)
print(len(rows)); print(c)
import json; json.dump(rows,open(B+'00-progress/library_rows.json','w'))

# ---- verification mapping + markdown output
ver={}
for ln in open(B+'01-source-notes/verification-pass.md'):
    if not ln.startswith('|'): continue
    cells=[c.strip() for c in ln.split('|')]
    if len(cells)<4: continue
    for b,i in re.findall(r'\(([A-F]) / ([A-Za-z]*-?\d+)',cells[2]):
        st=re.sub(r'[*]','',cells[3]).split('(')[0].split('[')[0].strip()
        ver.setdefault((b,i),[]).append(st)
order=['McKinsey & Company','Boston Consulting Group','Bain & Company','Deloitte','PwC','EY','KPMG','Accenture','Capgemini Research Institute','Gartner','Forrester','Oliver Wyman','Kearney','Roland Berger','Strategy& (PwC)','IBM Institute for Business Value','Arthur D. Little','L.E.K. Consulting','Alvarez & Marsal','Simon-Kucher','Regulatory source','Independent source']
cons=[r for r in rows if r['firm'] not in ('Regulatory source','Independent source')]
L=['# 06 — Research Library','',
'An index of every consulting report and supporting source logged in this project (compiled 2026-12-02).','',
'## How to read this library','',
f'- **{len(cons)} consulting-firm entries** across all 20 required firms, plus **{len(rows)-len(cons)} regulatory and independent sources** (total {len(rows)}).',
'- **Access limitation (important):** during the first research pass the firms\' websites were blocked by this research environment\'s network settings. Entries were therefore built from search-engine extracts of the firms\' own pages, PDFs and press releases. After the network was opened, a separate fact-check read the primary pages for **57 of the most decision-relevant claims**: 46 verified, 7 corrected, 3 not found, 1 inaccessible (see `research/01-source-notes/verification-pass.md`). The "Fact-check" column below shows the result where an entry was checked.',
'- **Not every entry is a full report.** Gartner and Forrester full reports are paywalled; for those we used their public press releases, which contain the forecast figures. Some entries are marked "headline only" or "date unverified" in the batch notes — treat those as leads, not evidence.',
'- Full detail for each entry (key findings with numbers, access notes, opportunity signal) is in the batch files in `research/01-source-notes/`, using the same IDs.',
'- A machine-readable version is in `06-research-library.csv`.','',
'## Coverage by organization','','| Organization | Entries |','|---|---|']
from collections import Counter
c=Counter(r['firm'] for r in rows)
for o in order: L.append(f'| {o} | {c.get(o,0)} |')
L.append(f'| **Total** | **{len(rows)}** |')
for o in order:
    rs=[r for r in rows if r['firm']==o]
    if not rs: continue
    L+=['',f'## {o}','','| ID | Title | Date | Source URL | Access | Fact-check | Opportunity signal (summary) |','|---|---|---|---|---|---|---|']
    for r in rs:
        v=', '.join(sorted(set(ver.get((r['batch'],r['id']),[])))) or '—'
        sig=r['signal'][:180]+('…' if len(r['signal'])>180 else '')
        L.append(f"| {r['batch']}/{r['id']} | {r['title'][:110]} | {r['date'] or 'see notes'} | {r['url'] or 'see notes'} | {r['access'][:60] or 'see notes'} | {v} | {sig} |")
open(B+'deliverables/06-research-library.md','w').write('\n'.join(L)+'\n')
print('verified mapped entries:',sum(1 for r in rows if (r['batch'],r['id']) in ver))

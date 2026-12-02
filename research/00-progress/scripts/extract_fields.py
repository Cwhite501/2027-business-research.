import re,glob,os,json
B=os.path.dirname(os.path.abspath(__file__))+'/../../'
out={}
def grab(t,label):
    m=re.search(r'\*\*'+label+r'[^*\n]*\*\*:?\s*(.+)',t,flags=re.I)
    if m and len(m.group(1).strip())>3: return m.group(1).strip()
    m=re.search(r'#{3,4}\s*'+label+r'[^\n]*\n+(.+)',t,flags=re.I)
    if m: return m.group(1).strip()
    m=re.search(r'\*\*'+label+r'[^*\n]*\*\*:?\s*\n+(.+)',t,flags=re.I)
    if m: return m.group(1).strip()
    return ''
for f in sorted(glob.glob(B+'02-competitive-research/group-*.md')):
    txt=open(f).read()
    secs=re.split(r'\n(?=#{2,3}\s+(?:Idea\s+)?#?\d{2}(?:\b|:))',txt)
    for s in secs[1:]:
        k=re.match(r'#{2,3}\s+(?:Idea\s+)?#?(\d{2})',s).group(1)
        if k in out: continue
        out[k]=dict(crowding=grab(s,'Crowding verdict'),pricing=grab(s,r'Realistic (?:entry )?pric'),
                    verdict=grab(s,r'(?:One-line )?verdict(?!\s*:?\s*\*\*\s*(?:Over|Comp|Under|Unclear))') )
        # verdict fallback: last 'Verdict' occurrence
        vs=re.findall(r'(?:One-line verdict|\*\*Verdict)[^\n]*?[:*]+\s*(.+)',s)
        if vs: out[k]['verdict']=vs[-1].strip(' *')
json.dump(out,open(B+'00-progress/fields.json','w'),indent=1)
for k in sorted(out): print(k,'|',out[k]['crowding'][:60],'|',out[k]['pricing'][:60],'|',out[k]['verdict'][:90])

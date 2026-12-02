import re,glob,os,json
H=os.path.dirname(os.path.abspath(__file__))
P=H+'/../'
D=H+'/../../deliverables/03-top-20-opportunity-reports/'
KEYS=['severity','willingness','market','competitive','mvp','acquisition','margin','timing','defens','capital']
RK=['attractiveness','1m','100m','1b','confidence']
ov=json.load(open(P+'overrides.json')) if os.path.exists(P+'overrides.json') else {}
for f in sorted(glob.glob(D+'*.md')):
    base=os.path.basename(f); rank,iid=base.split('-')[:2]
    t=open(f).read()
    m=re.search(r'\n## 10\.?(.*?)(?=\n## 11|\Z)',t,flags=re.S)
    if not m: print('no sec10',base); continue
    sec=m.group(1); sc=[None]*10; rt=[None]*5
    for ln in sec.split('\n'):
        if ln.startswith('|'):
            cells=[c.strip().replace('*','') for c in ln.strip('|').split('|')]
            low=cells[0].lower()
            nums=[int(c) for c in cells[1:] if re.fullmatch(r'\d{1,2}',c)]
            lead=[int(re.match(r'(\d{1,2})\b',c).group(1)) for c in cells[1:] if re.match(r'\d{1,2}\b',c)]
            if not nums and lead and any(k in low for k in ('potential','attractiveness','confidence')): nums=lead[:1]
        elif ln.lstrip().startswith('-') and ':' in ln:
            a,b=ln.split(':',1); low=a.lower()
            mm=re.match(r'\s*\**\s*(\d{1,2})\b',b.replace('*',' '))
            nums=[int(mm.group(1))] if mm else []
        else: continue
        if not nums: continue
        if 'weighted' in low or 'total' in low: continue
        hit=False
        for i,k in enumerate(RK):
            if rt[i] is None and ((k in ('1m','100m','1b') and re.search(r'\$'+k[:-1]+r'\s?'+k[-1]+r'\b',low,flags=re.I)) or (k not in ('1m','100m','1b') and k in low)):
                rt[i]=nums[-1]; hit=True; break
        if hit: continue
        for i,k in enumerate(KEYS):
            if sc[i] is None and k in low:
                sc[i]=nums[-1]; break
    if None in sc or None in rt: print('PARTIAL',base,sc,rt); continue
    W=[15,15,15,10,10,10,10,5,5,5]
    ov[iid]=dict(scores=sc,ratings=rt,reason=f'Red-teamed in top-20 profile {base}',profile=base)
    print(base,sc,rt,round(sum(a*b/10 for a,b in zip(sc,W)),1))
json.dump(ov,open(P+'overrides.json','w'),indent=1)

# ---- light red-team file (ranks 21-30)
RT=H+'/../../02-competitive-research/redteam-ranks-21-30.md'
if os.path.exists(RT):
    t=open(RT).read()
    for sec in re.split(r'\n(?=## Idea \d{2})',t)[1:]:
        iid=re.match(r'## Idea (\d{2})',sec).group(1)
        sc=[None]*10; rt=[None]*5
        for ln in sec.split('\n'):
            if not ln.startswith('|'): continue
            cells=[c.strip().replace('*','') for c in ln.strip('|').split('|')]
            low=cells[0].lower()
            nums=[int(c) for c in cells[1:] if re.fullmatch(r'\d{1,2}',c)]
            if not nums: continue
            done=False
            for i,k in enumerate(RK):
                if rt[i] is None and ((k in ('1m','100m','1b') and re.search(r'\$'+k[:-1]+r'\s?'+k[-1]+r'\b',low,flags=re.I)) or (k not in ('1m','100m','1b') and k in low)):
                    rt[i]=nums[-1]; done=True; break
            if done: continue
            for i,k in enumerate(KEYS):
                if sc[i] is None and k in low: sc[i]=nums[-1]; break
        if None in sc or None in rt: print('PARTIAL RT',iid,sc,rt); continue
        ov[iid]=dict(scores=sc,ratings=rt,reason='Light red-team (research/02-competitive-research/redteam-ranks-21-30.md)')
        print('RT',iid,sc,rt,round(sum(a*b/10 for a,b in zip(sc,[15,15,15,10,10,10,10,5,5,5])),1))
    json.dump(ov,open(P+'overrides.json','w'),indent=1)

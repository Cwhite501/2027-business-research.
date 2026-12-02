import re,glob,json,os
base=os.path.dirname(__file__)+'/../../02-competitive-research/'
out={}
for f in sorted(glob.glob(base+'group-*.md')):
    lines=open(f).read().split('\n')
    cur=None; buf={}
    for ln in lines:
        m=re.match(r'^#{2,3}\s+(?:Idea\s+)?#?(\d{2})(?:\b|:)',ln)
        if m: cur=m.group(1); buf[cur]=[]; continue
        if re.match(r'^#{1,2}\s',ln) and not m: 
            if re.match(r'^## ',ln): cur=None
        if cur: buf[cur].append(ln)
    for k,v in buf.items():
        t='\n'.join(v)
        i=[mm.start() for mm in re.finditer(r'[Ss]cores\b',t)]
        if not i: continue
        seg=t[i[-1]:i[-1]+1500].replace('/100','')
        nums=[int(x) for x in re.findall(r'(?<![\d.$€£%-])\b(\d{1,3})\b(?![\d%])',seg)]
        if len(nums)<12: print('short',f,k,nums); continue
        sc=nums[:10]; tot=nums[10]; conf=nums[11]
        out[k]=dict(scores=sc,total=tot,conf=conf,sum=sum(sc),file=os.path.basename(f))
for k in sorted(out): 
    o=out[k]; flag='' if o['sum']==o['total'] else ' MISMATCH'
    print(k,o['scores'],o['total'],o['conf'],flag)
print(len(out))
json.dump(out,open(base+'../00-progress/agent_scores.json','w'),indent=1)

import json,os
from pathlib import Path
def words(s):
 t=''
 for c in s+' ':
  if c.isalnum():t+=c
  elif t:yield t;t=''
def names(s):return [w for w in words(s) if w!='I' and w[0].isupper()]
out=Path(os.getenv('MAKEFUN_OUTPUT_DIR','/output'));out.mkdir(parents=True,exist_ok=True)
for p in sorted(Path(os.getenv('MAKEFUN_INPUT_DIR','/input')).glob('*.in')):
 d=json.loads(p.read_text(encoding='utf-8'));m=d['message'];ns=[]
 keys={w.lower() for w in words(m) if len(w)>=3}
 for h in d['history']:
  if h.startswith('user: ') and keys.intersection(w.lower() for w in words(h[6:]) if len(w)>=3):ns+=names(h[6:])
 mood=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay sorry rest breathe vent woohoo company game'.split()))[d['mood']]
 r=d['name']+', '+mood+'. '+str(len(m))
 if ns:r+='; '+', '.join(dict.fromkeys(ns))
 previous=next((h[11:] for h in reversed(d['history']) if h.startswith('companion: ')),'')
 if list(words(r.lower()))==list(words(previous.lower())):r+='; here with you'
 memory=[]
 for n in dict.fromkeys(names(m)):
  if memory and len(memory[-1])+len(n)<100:memory[-1]+=' '+n
  else:memory.append(n)
 (out/(p.stem+'.out')).write_text(json.dumps(dict(reply=r[:400],remember=memory),ensure_ascii=False)+'\n',encoding='utf-8')

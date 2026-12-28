from pathlib import Path
import pandas as pd,numpy as np,json
from itertools import product
g=pd.read_csv("groups.csv",keep_default_na=False)

s={}
for name,doi,a,b in [('blend','10.3390/polym14102058',0,1),('cathode','10.3390/en14020454',0,1),('hole','10.1002/advs.202410277',0,1),('film','10.1039/d3ma01103h',0,1),('coat','10.1002/advs.202402637',0,2)]:
 u=g[(g.doi==doi)&(g.rev==1)].iloc[0]
 s[name]=[[float(u[c].split('|')[i]) for c in ['B','V']] for i in (a,b)]
# Check the stopping test and endpoint bounds by enumeration on small arrays
n=0
for length in (2,3,4):
 for b in product(range(1,5),repeat=length):
  if sorted(b,reverse=True)!=list(b) or b[0]==b[1]:continue
  for v in product(*[range(u+1) for u in b]):
   k=next(j for j in range(1,length+1) if j==length or max(v[:j])>=b[j])
   assert max(v[:k])==max(v)
   for j in range(1,k):assert b[j]>max(v[:j])
   for mask in product([0,1],repeat=length):
    lo=[0 if m else x for m,x in zip(mask,v)]
    hi=[y if m else x for m,x,y in zip(mask,v,b)]
    assert (max(lo[1:])>hi[0]) <= (max(v)>v[0]) <= (max(hi[1:])>lo[0])
    n+=1
s['checks']=n
Path('cases.json').write_text(json.dumps(s,indent=2))
print(s)

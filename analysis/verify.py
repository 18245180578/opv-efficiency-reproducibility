"""Post hoc partial-identification and reading-cost analysis. Independent Decimal reconstruction."""
import csv,zipfile,io,collections,hashlib,json
from decimal import Decimal as Q
from pathlib import Path
import pandas as pd,numpy as np
p=Path('opvdb.zip')
if not p.exists():p=Path('opvdb.zip')
z=zipfile.ZipFile(p)
r=csv.DictReader(io.TextIOWrapper(z.open('data/opv_devices_strict_performance_benchmark.csv'),encoding='utf-8-sig'))
t=collections.defaultdict(list)
bad=set()
for u in r:
 if not u['pce_best']:continue
 b=Q(u['pce_best'])
 v=Q(u['pce_avg']) if u['pce_avg'] else None
 if b!=Q(u['pce']) or (v!=None and not 0<v<=b):
  bad.add(u['doi_norm']);continue
 t[u['doi_norm'],u['donor_canonical'],u['acceptor_canonical']].append((b,v,u['id']))
def eligible(x):
 return len(x)>1 and x[0][0]>x[1][0]
lines=[];bounds=[]
for (doi,d,a),rows in t.items():
 rows.sort(key=lambda x:(-x[0],x[2]))
 if eligible(rows):
  h=rows[0][1]
  lo=[v or Q(0) for b,v,i in rows];hi=[v or b for b,v,i in rows]
  bounds.append([doi,len(rows),int(None in [x[1] for x in rows]),int(max(lo[1:])>hi[0]),int(max(hi[1:])>lo[0])])
 g=[x for x in rows if x[1]!=None]
 if not eligible(g):continue
 b,v,i=zip(*g)
 w=max(v)
 k=next(j for j in range(1,len(g)+1) if j==len(g) or max(v[:j])>=b[j])
 assert max(v[:k])==w
 loss=w-v[0]
 lines.append([doi,d,a,len(g),int(loss>0),float(loss),k,int(k==1),int(k>2),float(b[0]-b[1]),float(b[0]-v[0]),int(doi not in bad),int(len(rows)==len(g)),int(w>max(v[:2])),int(w>max(vv for bb,vv in zip(b,v) if bb>=b[1])),int(loss>Q('.01')),int(loss>Q('.1')),float(max(0,b[1]-v[0])),int(k>1 and b[1]==v[0])])
df=pd.DataFrame(lines,columns='doi D A n rev loss k first more gap penalty clean complete raw2 tie2 gt01 gt10 upper eq'.split())
orig=pd.read_csv('groups.csv',keep_default_na=False)
assert len(orig)==len(df) and len(orig.merge(df,on=['doi','D','A','n','rev','loss','gap']))==len(df)
assert np.all(df.loss<=df.upper)
df.to_csv('reading.csv',index=False)
b=pd.DataFrame(bounds,columns=['doi','n','missing','lower','upper'])
b.to_csv('bounds.csv',index=False)
stats=json.load(open('result.json',encoding='utf8'))
rng=np.random.default_rng(638)
def summary(x):
 y=x.groupby('doi').mean(numeric_only=True)
 return dict(groups=len(x),docs=len(y),**y.mean().to_dict())
s={k:summary(u) for k,u in dict(main=df,eligible=b,clean=df[df.clean==1],complete=df[df.complete==1],large=df[df.n>=3],uncertain=df[df.k>1],noIssue=df[~df.doi.str.contains('99095-1')]).items()}
assert abs(s['main']['rev']-stats['stats']['all']['rev'][0])<1e-12
s['counts']=df[['n','first','k','more','rev','raw2','tie2','gt01','gt10']].sum().to_dict()
s['bins']={str(k):[len(z),int(z.rev.sum()),int(z['first'].sum())] for k,z in df.groupby(pd.cut(df.gap,[-1,.1,.3,100]),observed=True)}
s['boundCounts']=b.sum(numeric_only=True).to_dict()
s['miss']=int(sum(b.upper>b.lower))
s['kfreq']=df.k.value_counts().to_dict()
s['nEvents']=df[df.rev==1].doi.nunique()
y=df.groupby('doi')['first'].mean().to_numpy()
s['firstCI']=np.quantile(np.concatenate([y[rng.integers(len(y),size=(100,len(y)))].mean(axis=1) for _ in range(50)]),[.025,.975]).tolist()
Path('extra.json').write_text(json.dumps(s,indent=2),encoding='utf8')
print(s['main'],s['eligible'],s['clean']['rev'],s['counts'],s['boundCounts'],s['bins'],s['kfreq'])


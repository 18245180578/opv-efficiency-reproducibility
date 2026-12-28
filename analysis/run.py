"""Python 3.13. Run in this folder. The source archive stays unmodified."""
from pathlib import Path
import pandas as pd,numpy as np,zipfile,hashlib,json,sys
from hashlib import sha256
p=Path('opvdb.zip')
if not p.exists():
 import urllib.request
 p=Path('opvdb.zip')
 if not p.exists(): urllib.request.urlretrieve('https://zenodo.org/records/22177960/files/opvdb_2026_q3.zip?download=1',p)
assert sha256(p.read_bytes()).hexdigest()=='01f8410998fc3e2dc520054853cdde7de096ea4b2526eec08eec579206b3865c'
z=zipfile.ZipFile(p)
def read(t):return pd.read_csv(z.open('data/opv_devices_strict_'+t+'_benchmark.csv'),low_memory=False)
d=read('performance')
mols=set(read('molecular').id)
K=['doi_norm','donor_canonical','acceptor_canonical']
both=d.dropna(subset=['pce_best','pce_avg'])
a=both.query('0 < pce_avg <= pce_best == pce').copy()
assert a.id.is_unique
out=dict(versions=[sys.version,pd.__version__,np.__version__],raw=len(d),both=len(both),valid=len(a),papers=a.doi_norm.nunique(),sets=a.groupby(K).ngroups)
def make(a):
 rows=[]
 for (doi,D,A),g in a.groupby(K,sort=False):
    if len(g)<2:continue
    g=g.sort_values(['pce_best','id'],ascending=[False,True])
    b=g.pce_best.to_numpy()
    if b[0]==b[1]:continue
    v=g.pce_avg.to_numpy()
    L=round(max(v)-v[0],8)
    h=g.iloc[0]
    rows.append(dict(doi=doi,D=D,A=A,n=len(g),top=b[0],gap=round(b[0]-b[1],8),span=round(b[0]-b[-1],8),voc=h.voc,jsc=h.jsc,ff=h.ff,rev=int(L>0),loss=L,large=int(L>=.1),two=round(max(v)-max(v[b>=b[1]]),8),kept=sum(b>=b[1]),same=g.device_structure.nunique(dropna=False)==1 and g.device_structure.notna().all(),unique=len(set(b))==len(g),small=max(b-v)<=1,full=g.id.isin(mols).all(),ids='|'.join(map(str,g.id)),B='|'.join(map(str,b)),V='|'.join(map(str,v))))
 return pd.DataFrame(rows)
g=make(a)
sizes=a.groupby(K).size()
out.update(multi=int(sum(sizes>=2)),rows=int(g.n.sum()),groups=len(g),docs=g.doi.nunique(),modal=g.D.value_counts().index[0],pairs=g[['D','A']].drop_duplicates().shape[0])
g.to_csv('groups.csv',index=False)
rng=np.random.default_rng(1228)
def ci(v):
 v=np.asarray(v)
 return [v.mean(),*np.quantile(np.concatenate([v[rng.integers(len(v),size=(100,len(v)))].mean(axis=1) for _ in range(50)]),[.025,.975])]
def stats(u):
 t=u.assign(rev2=(u.two>0)*1,delta=u.loss-u.two).groupby('doi')[['rev','loss','large','rev2','two','delta','kept']].mean()
 return dict(n=len(u),papers=len(t),count=int(u.rev.sum()),**{k:ci(t[k]) for k in t})
out['stats']={k:stats(u) for k,u in dict(all=g,same=g[g.same],unique=g[g.unique],small=g[g.small],full=g[g.full],exclude=g[g.D!=out['modal']],three=g[g.n>=3],exact3=g[g.n==3],low=g[g.gap<=.1],mid=g[(g.gap>.1)&(g.gap<=.3)],high=g[g.gap>.3],**{'2':g[g.n==2],'4+':g[g.n>=4]}).items()}
Path('result.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf8')
print({k:v for k,v in out.items() if k!='stats'})
for k,v in out['stats'].items():print(k,v['n'],v['papers'],*[round(v[c][0],4) for c in ['rev','loss','large','rev2','two']])

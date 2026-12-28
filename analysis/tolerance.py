import pandas as pd, json,numpy as np
from pathlib import Path
g=pd.read_csv('groups.csv',keep_default_na=False)
o={}
for e in [0,.005,.05,.1]:
 n=0;impossible=0;certain=0
 for row in g.itertuples():
  b=np.array(list(map(float,row.B.split('|'))));a=np.array(list(map(float,row.V.split('|'))))
  definite=round(max(a[1:])-a[0],8)>2*e
  safe=round(a[0]-max(a[1:]),8)>=2*e
  certain+=int(definite);impossible+=int(safe)
  n+=int(round(a[0]-b[1],8)>=2*e)
 o[str(e)]=[certain,len(g)-certain-impossible,impossible,n]
print(o)
Path('tolerance.json').write_text(json.dumps(o))

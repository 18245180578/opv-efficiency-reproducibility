import json,numpy as np,pandas as pd,matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from PIL import Image
from io import BytesIO
R=Path('.')
s=json.loads((R/'result.json').read_text(encoding='utf8'))
x=json.loads((R/'extra.json').read_text())
q=json.loads((R/'cases.json').read_text())
C='#15364A';T='#00786D';O='#AD481E'
def save(f,file):
 for dpi,ext in [(1000,'tif')]:
  buf=BytesIO();f.savefig(buf,dpi=dpi,format='png',facecolor='white')
  im=Image.open(buf).convert('RGB')
  if ext=='tif':
   import tifffile
   tifffile.imwrite(file.with_suffix('.tif'),np.asarray(im),resolution=(dpi,dpi),compression='zlib')
  else: im.save(file.with_suffix('.png'),dpi=(dpi,dpi))
 plt.close(f)
for zh,folder in enumerate(['English','中文']):
 p=Path('figures')/folder/'Figures';p.mkdir(exist_ok=True,parents=True)
 def l(a,b):return b if zh else a
 mpl.rcParams.update({'font.family':l('Arial','Microsoft YaHei'),'font.size':10,'text.color':C,'axes.labelcolor':C,'xtick.color':C,'ytick.color':C,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#80939D','axes.unicode_minus':False})
 f,ax=plt.subplots(1,2,figsize=(7,3.12));f.subplots_adjust(left=.1,right=.964,bottom=.21,top=.83,wspace=.34)
 for a,case,names,label in zip(ax,['blend','coat'],[['BC','SqP'],['o-XY / blade','CB / spin']],['a   PM6:PY-IT','b   PM6:Y12']):
  values=np.array(q[case])
  for i,color in enumerate([T,O]):
   a.plot([0,1],values[i],'-o',c=color,lw=2,ms=6,label=names[i])
   for j,v in enumerate(values[i]):a.text(j+(-.15 if j==0 else .15),v,f'{v:.2f}',ha='center',va='center',fontsize=9)
  a.set_xlim(-.34,1.34);a.set_ylim(values.min()-.16,values.max()+.17)
  a.set_xticks([0,1],l(['Best','Average'],['最高值','均值']))
  a.set_title(label,loc='left',color=C,fontsize=10,fontweight='bold')
  a.grid(axis='y',color='#dae3e6',lw=.5);a.set_axisbelow(True)
  a.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,-.105),ncol=2,fontsize=8,handlelength=1.3,columnspacing=1.2)
 ax[0].set_ylabel(l('Power conversion efficiency (%)','光电转换效率 (%)'))
 save(f,p/'Fig1')
 f,a=plt.subplots(figsize=(7,3.2));f.subplots_adjust(left=.27,right=.88,bottom=.21,top=.94)
 keys=['all','same','full','exclude','small','unique']
 names=l(['All sets','Same stack label','Molecular subset','Without PM6','Best − mean ≤ 1 pp','Distinct best values'],['全部分组','器件结构标签相同','分子基准子集','排除 PM6','最高值与均值差 ≤ 1','最高值均不同'])
 for i,k in enumerate(keys):
  v,lo,hi=np.array(s['stats'][k]['rev'])*100
  a.plot([lo,hi],[i,i],c=C,lw=1.5);a.scatter(v,i,s=42,c=O if i==0 else T,zorder=3);a.text(2.26,i,f'{v:.2f}%',va='center',fontsize=9)
 a.set_yticks(range(6),names);a.set_ylim(5.6,-.6);a.set_xlim(0,2.2);a.grid(axis='x',color='#dae3e6');a.set_axisbelow(True)
 a.set_xlabel(l('Article-weighted reversal frequency (%)','按文献等权的逆转率 (%)'))
 save(f,p/'Fig2')
 f,a=plt.subplots(figsize=(7,2.75));f.subplots_adjust(left=.25,right=.94,bottom=.22,top=.82)
 bins=list(x['bins'].values())
 for i,(n,rev,first) in enumerate(bins):
  start=0
  for j,(count,col) in enumerate([(first,T),(n-first-rev,'#CBD9E0'),(rev,O)]):
   w=count*100/n;a.barh(i,w,left=start,color=col,height=.54,label=l(['Settled','Further check','Reversal'][j],['首项确定','续查后未逆转','逆转'][j]) if i==0 else None)
   if w>7:a.text(start+w/2,i,str(count),color=C if j==1 else 'white',ha='center',va='center',fontsize=9)
   start+=w
  if rev*100/n<7:a.text(101,i,str(rev),va='center',color=O)
 a.set_yticks([0,1,2],[f'{k}  (n={n})' for k,(n,_,_) in zip(['≤0.10','>0.10–0.30','>0.30'],bins)])
 a.invert_yaxis();a.set_xlim(0,100);a.legend(loc='lower center',bbox_to_anchor=(.5,1),frameon=False,ncol=3,fontsize=9)
 a.set_xlabel(l('Share of sets within each best-PCE lead band (%)','各最高效率领先幅度区间内的分组占比 (%)'))
 save(f,p/'Fig3')
 f,a=plt.subplots(figsize=(7,2.8));f.subplots_adjust(left=.04,right=.96,bottom=.03,top=.97);a.axis('off');a.set_xlim(0,1);a.set_ylim(0,1)
 a.text(.5,.91,l('Does the best organic solar cell also lead on average?','有机太阳能电池的最高效率与平均效率排名一致吗？'),ha='center',weight='bold',fontsize=13)
 for y,txt in [(.73,l('Within each article and donor–acceptor pair','同一文献、同一供受体组合')),(.56,l('Compare the leader’s mean with the next highest best efficiency','将第一名的平均效率与第二名的最高效率比较'))]:
  a.text(.5,y,txt,ha='center',fontsize=10.5)
 total=x['main']['groups'];first=x['counts']['first'];rev=x['counts']['rev']
 a.plot([.12,.88],[.49,.49],lw=1,color='#7396a3')
 a.plot([.16,.16],[.45,.49],lw=1,color=T)
 a.plot([.5,.5],[.45,.49],lw=1,color=C)
 for h,c,val,t in [(.16,T,first,l('Settled at once','首项即可确定')),(.5,C,total-first,l('Check more rows','需继续核对')),(.84,O,rev,l('Lead changes','排名逆转'))]:
  if h==.5:a.annotate('',xy=(h+.25,.355),xytext=(h+.10,.355),arrowprops=dict(arrowstyle='->',lw=1.6,color='#7396a3'))
  a.text(h,.31,f'{val:,}',color=c,weight='bold',fontsize=22,ha='center')
  a.text(h,.19,t,ha='center',fontsize=10)
 a.text(.5,.025,l(f'{total:,} sets in OPV-DB   |   Reversals are a subset of the {total-first} further checks',f'OPV-DB 共 {total:,} 组，逆转组包含在 {total-first} 组续查对象中'),ha='center',fontsize=9)
 save(f,p.parent/'Graphical_Abstract')



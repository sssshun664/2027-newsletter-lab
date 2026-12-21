import csv,io,zipfile,json,re,collections,numpy as np
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.model_selection import GroupKFold,KFold,cross_val_predict
def rows(f):
 z=zipfile.ZipFile('nav.zip' if '/' in f else 'full.zip')
 return list(csv.DictReader(io.TextIOWrapper(z.open(next(a for a in z.namelist() if a.endswith('/'+f+'.csv'))),encoding='utf-8-sig')))
def key(f,k):return {r[k]:r for r in rows(f)}
s=key('sources','source_id');states=key('states','state_id');c=key('composition_norm','state_id')
u={};e={};examples=[];a=collections.defaultdict(list)
for r in rows('measurements'):
 k=r['state_id'];t=states[k];doi=s[t['source_id']]['doi']
 if r['value_nature']!='measured_this_work':continue
 if r['property']=='elongation_total' and r['unit']=='%':e.setdefault(k,float(r['value']))
 if r['property']!='UTS' or r['unit']!='MPa':continue
 v=float(r['value']);txt=r['verbatim_snippet']
 u.setdefault(k,[v,doi,t['material_designation'],t['heat_treatment'],r['source_location'],txt,t['composition_wt_pct']])
 nums=[float(x) for x in re.findall(r'\d+(?:\.\d+)?',txt)]
 unit=re.search(r'(\d+(?:\.\d+)?)\s*MPa',txt,re.I)
 g=r['value_source'];p=nums[0] if nums else None;b=float(unit[1]) if unit else None
 a[g].append([1,int(v in nums),int(p==v),int(b!=None),int(b==v)])
 if len(txt)<200 and (v in nums):examples.append([g,txt,p,b,v,doi,r['source_location']])
print({k:np.sum(v,axis=0).tolist() for k,v in a.items()})
ids=[k for k in u if c[k]['parsed_ok']=='True' and c[k]['C'] and 0<u[k][0]<4000]
x=np.array([[float(c[k][i]) if re.fullmatch('[0-9]+([.][0-9]+)?',c[k][i]) else -1 for i in 'C Si Mn P S Cr Ni Mo V Cu Al Ti Nb N B W Co'.split()] for k in ids])
y=np.array([u[k][0] for k in ids]);groups=[u[k][1] for k in ids]
ht=[[int(bool(re.search(p,u[k][3],re.I))) for p in ['quench','temper','anneal','aging|ageing','solution','normaliz','cool','austenit','water','air','furnace','weld','roll','as.received','not.reported']]+[max([int(j) for j in re.findall(r'\b(\d{3,4})\s*°?C\b',u[k][3])] or [-1])] for k in ids]
errors=[]
for cv in [KFold(5,shuffle=True,random_state=42),GroupKFold(5)]:
 for X in [x,np.column_stack([x,ht])]:
  pred=cross_val_predict(ExtraTreesRegressor(n_estimators=60,random_state=42),X,y,groups=groups,cv=cv)
  errors.append(round(float(abs(pred-y).mean()),1))
pts=[u[k]+[e[k]] for k in u if k in e and 0<e[k]<=100 and 0<u[k][0]<4000]
print(len(pts),len(ids),len(set(groups)),errors)
nav=[]
rs=rows('progress/records');ws=rows('progress/withheld_counts')
for f in rows('progress/fields'):
 z=[r for r in rs+ws if r['field']==f['field'] and r['readiness'] in ['A','B'] and r['ai'] in ['1','2','3'] and r['general'] in list('12345')]
 nav.append([f['field'],int(f['total']),int(f['candidate']),sum(int(r.get('n',1)) for r in z),[r['item_id'] for r in z if 'item_id' in r and r['joint_candidate']=='yes'][:4]])
print(np.sum([r[1:4] for r in nav],axis=0))
json.dump(dict(nav=nav,pts=pts,ml=[len(ids),len(set(groups)),errors],extract={k:np.sum(v,axis=0).tolist() for k,v in a.items()},examples=examples),open('data.json','w'))

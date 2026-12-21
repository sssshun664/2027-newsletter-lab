from tasks import *
output=[]
for t,queries,texts,sel,ids,d in tasks:
 def words(x):return collections.Counter(re.findall('[a-z0-9]+',x.lower()))
 bag=list(map(words,texts));avg=np.mean([sum(x.values()) for x in bag]);df=collections.Counter(k for x in bag for k in x)
 def bm(q):
  w={k:np.log((len(ids)+1)/(df[k]+.5)) for k in words(q)}
  return [sum(w[k]*x[k]*2.2/(x[k]+1.2*(.25+.75*sum(x.values())/avg)) for k in w.keys()&x.keys()) for x in bag]
 scores=[np.array([bm(q) for q in queries])]
 for name in ['mini','old','final']:
  if os.path.exists(name+t+'.npy'):
   h=np.load(name+t+'.npy');scores.append(h[:30]@h[30:].T)
 rows=[]
 for i,(title,g,*_) in enumerate(sel):
  rec=[]
  for z in scores:
   order=np.argsort(-z[i],kind='stable')
   ranks=[j+1 for j,k in enumerate(order) if ids[k] in g]
   assert len(ranks)==len(g)
   rec.append([ranks,[int(k) for k in order[:10]]])
  rows.append([title,rec])
 print(t,[(np.mean([1/r[j][0][0] for _,r in rows]),np.mean([sum(x<=10 for x in r[j][0])/len(r[j][0]) for _,r in rows])) for j in range(len(scores))])
 print([(i,x[:38],r[0][0][0],r[-1][0][0]) for i,(x,r) in enumerate(rows) if (r[0][0][0]>10)!=(r[-1][0][0]>10)][:5])
 output.append([rows,[[texts[i].split('\n')[0].removeprefix('Title: '),d[k].get('native_id')] for i,k in enumerate(ids)]])
json.dump(output,open('results.json','w'))

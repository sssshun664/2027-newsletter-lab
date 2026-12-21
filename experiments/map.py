import numpy as np,json,re
from sklearn.decomposition import PCA
h=np.load('finallitsearch.npy')[30:];d=json.load(open('results.json'))[0][1]
def field(t):
 for i,p in enumerate(['clinical|medic|diagnos|disease|health|patient|radiology','speech|voice|audio|acoustic','question answering|information retrieval|retriever|retrieval','summariz|summaris|summar','multilingual|translation|cross-lingual']):
  if re.search(p,t,re.I):return i
 return 5
f=[field(x[0]) for x in d];xy=PCA(2,svd_solver='full').fit_transform(h)
xy=(xy-xy.min(0))/np.ptp(xy,axis=0)
s=h@h.T
out=[]
for i,point in enumerate(xy):
 nn=[int(k) for k in np.argsort(-s[i]) if f[k]!=5 and f[k]!=f[i]]
 out.append([point.round(4).tolist(),f[i],nn[:4],[round(float(s[i,k]),3) for k in nn[:4]]])
print(np.bincount(f))
for i in sorted([i for i in range(len(f)) if f[i]<4],key=lambda i:-out[i][3][0])[:5]:print(i,d[i][0][:65],d[out[i][2][0]][0][:65])
json.dump(out,open('map.json','w'))

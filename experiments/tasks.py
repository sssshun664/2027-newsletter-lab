from inspectdata import *
import torch,numpy as np,random,json,re,time,os
from transformers import AutoModel,AutoTokenizer
dev='mps' if torch.backends.mps.is_available() else 'cpu'
print(dev)
tasks=[]
for t in ['litsearch','patrepeval_paper_patent_retrieval']:
 q,d=read(t);lit=t=='litsearch'
 rows={}
 for x in q:
  k=x['query_id']
  r=rows.setdefault(k,[x['query_text'] if lit else d[x['doc_id']]['title'],set(),set(),x.get('doc_id')])
  for c in x['candidates']:
   r[2].add(c['doc_id'])
   if c['label']==1:r[1].add(c['doc_id'])
 sel=random.Random(42).sample([x for x in rows.values() if x[1]],30)
 ids=set.union(*(x[2] for x in sel))
 ids.update(random.Random(22).sample(sorted(i for i in d if lit or d[i]['document_kind']=='patent'),702 if lit else 1000))
 ids=sorted(ids)
 def doc(i):
  a=d[i];return a.get('text') or 'Title: '+a['title']+'\n\nAbstract: '+a['abstract']
 texts=[doc(i) for i in ids]
 queries=[x[0] if lit else doc(x[3]) for x in sel]
 print(t,len(ids),queries[0][:100],texts[0][:100])
 tasks.append((t,queries,texts,sel,ids,d))

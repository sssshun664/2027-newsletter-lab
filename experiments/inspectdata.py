import pyarrow as a,pyarrow.parquet as p,collections
def read(t):
 q=p.read_table(t+'.parquet').to_pylist()
 try:d=a.ipc.open_file(t+'.arrow').read_all()
 except:d=a.ipc.open_stream(t+'.arrow').read_all()
 return q,{i['doc_id']:i for i in d.to_pylist()}
if __name__=='__main__':
 for t in ['litsearch','patrepeval_paper_patent_retrieval']:
  q,d=read(t);print(len(q),len(d),collections.Counter(x['document_kind'] for x in d.values()),{k:str(v)[:95] for k,v in q[0].items()})

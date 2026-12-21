from tasks import *
for name in ["mini"]:
 tok=AutoTokenizer.from_pretrained(name)
 m=AutoModel.from_pretrained(name,attn_implementation='eager').eval()
 if dev=='mps':m=m.float()
 m=m.to(dev)
 for t,queries,texts,sel,ids,d in tasks:
  fn=name+t+'.npy'
  if os.path.exists(fn):continue
  if name=='model' and t=='litsearch':queries=['Instruct: Given a query, find relevant scientific papers using their title and abstract.\nQuery: '+x for x in queries]
  out=[]
  with torch.inference_mode():
   for i in range(0,len(texts)+len(sel),12):
    inp=tok((queries+texts)[i:i+12],padding='max_length',truncation=True,max_length=160,return_tensors='pt').to(dev)
    h=m(**inp).last_hidden_state.float().cpu();mask=inp.attention_mask.cpu()
    v=h[torch.arange(len(h)),mask.sum(1)-1] if name=='model' else (h*mask[:,:,None]).sum(1)/mask.sum(1)[:,None]
    out.extend(torch.nn.functional.normalize(v).numpy())
    if i%120==0:print(name,t,i,time.strftime('%T'),np.isfinite(out[-1]).all())
  assert np.isfinite(out).all()
  np.save(fn,out)
 del m

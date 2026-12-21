from tasks import *
from adapters import AutoAdapterModel
from safetensors.torch import save_file
path='old/specter2_base'
if not os.path.exists(path+'/model.safetensors'):
 w=torch.load(path+'/pytorch_model.bin',map_location='cpu',weights_only=True)
 save_file({k:v.contiguous().clone() for k,v in w.items()},path+'/model.safetensors',metadata={'format':'pt'})
 del w
tok=AutoTokenizer.from_pretrained(path)
m=AutoAdapterModel.from_pretrained(path)
for a in ['specter2','specter2_adhoc_query']:
 m.load_adapter('old/'+a,load_as=a)
m=m.eval().to(dev)
with torch.inference_mode():
 for t,queries,texts,*_ in tasks:
  out=[]
  for j,group in enumerate([queries,texts]):
   m.set_active_adapters('specter2_adhoc_query' if t=='litsearch' and j==0 else 'specter2')
   for i in range(0,len(group),16):
    lines=[x.removeprefix('Title: ').replace('\n\nAbstract: ','[SEP]') for x in group[i:i+16]]
    h=m(**tok(lines,padding=True,truncation=True,max_length=160,return_tensors='pt').to(dev)).last_hidden_state[:,0].cpu()
    out.extend(torch.nn.functional.normalize(h).numpy())
  assert np.isfinite(out).all()
  np.save('old'+t+'.npy',out)

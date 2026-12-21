import torch,json
from mobile.processing_molparser_mobile import MolParserProcessor
from mobile.modeling_molparser_mobile import MolParserVisionEncoderDecoderModel
from rdkit import Chem,RDLogger
from rdkit.Chem import Draw
RDLogger.DisableLog('rdApp.*')
torch.set_num_threads(3)
p=MolParserProcessor.from_pretrained('mobile')
m=MolParserVisionEncoderDecoderModel.from_pretrained('mobile',dtype=torch.float32).eval()
out=[]
for i,s in enumerate(['CC(=O)Oc1ccccc1C(=O)O','COc1ccc(CCO)cc1','C[C@H](O)C(=O)O','C[C@@H](O)C(=O)O','O=C(O)c1ccccc1O','CCOC(=O)c1ccc(O)cc1','OCC(O)CO','O=C(O)/C=C/C(=O)O','O=C(O)/C=C\\C(=O)O','CC1=CC=CC=C1','CC(C)CC1=CC=C(C=C1)C(C)C(=O)O','O=C1OCCO1']):
 a=Chem.MolFromSmiles(s);im=Draw.MolToImage(a,size=(384,384)).convert('RGB')
 for n in [384,96,48,24]:
  pic=im.resize((n,n));f=f'img/{i}-{n}';pic.save('repo/'+f+'.png')
  with torch.no_grad():v=m.generate(**p(images=pic,return_tensors='pt'),max_length=100,num_beams=1,do_sample=False)
  raw=p.batch_decode(v,skip_special_tokens=True)[0].removesuffix('<sep>');b=Chem.MolFromSmiles(raw.split('<sep>')[0]) if raw else None
  if b:Draw.MolToImage(b,size=(384,384)).save('repo/'+f+'out.png')
  out.append([i,n,Chem.MolToSmiles(a),raw,bool(b),bool(b and Chem.MolToSmiles(a)==Chem.MolToSmiles(b) and '<sep>' not in raw)])
  print(out[-1])
json.dump(out,open('mols.json','w'))

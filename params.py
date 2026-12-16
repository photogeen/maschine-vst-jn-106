import json
from pathlib import Path
params=json.load(open('upstream/vst/params.json'))['params']
presets=json.load(open('upstream/vst/presets.json'))['presets']
banks=['60 A','60 B','106 A','106 B']
def extra(key,name,opts=[],lo=0,default=0):return dict(key=key,name=name,options=opts,min=lo,max=1,default=default)
params.extend([extra('bank','Bank',banks),extra('patch','Patch',[str(n//8+1)+str(n%8+1) for n in range(64)]),extra('pitch','Pitch Bend',lo=-1),extra('mod','Mod Wheel')])
pages=[('PLAY',[49,50,1,0,6,2,8,51]),('DCO',[22,19,20,21,23,24,17,18]),('FILTER',[25,26,27,28,29,30,31,33]),('ENV',[34,35,36,37,32,39,40,41]),('LFO',[13,14,15,16,3,4,5,52]),('ARP',[9,10,11,12,47,48,45,7]),('SYSTEM',[38,42,43,44,46])]
ids=[i for _,row in pages for i in row]
assert sorted(ids)==list(range(53)) and len(presets)==256
def spec(i):
 p=params[i];opts=p.get('options',[])
 return (0,len(opts)-1,opts) if opts else (p['min'],p['max'],opts)
def norm(i,p):
 lo,hi,opts=spec(i)
 x=p.get(params[i]['key'],params[i]['default'])
 if isinstance(x,str):x=opts.index(x)
 assert lo<=x<=hi
 return (x-lo)/(hi-lo)
if __name__=='__main__':
 with open('src/bank.rs','w') as f:
  print('const N:usize=53;\nstatic IDS:[i32;N]=',ids,';\nstatic SPECS:[Spec;N]=[',file=f)
  for i in ids:
   lo,hi,opts=spec(i)
   print('Spec{key:"%s",name:"%s",lo:%f,hi:%f,options:&%s},'%(params[i]['key'],params[i]['name'],lo,hi,json.dumps(opts)),file=f)
  print('];\nstatic BANK:[[f64;N];256]=[',file=f)
  for j,p in enumerate(presets):
   assert p['values'].keys()==presets[0]['values'].keys()
   print([j//64/3,j%64/63]+[norm(i,p['values']) for i in ids[2:]],',',file=f)
  print('];\nstatic PATCH:[bool;N]=',json.dumps([params[i]['key'] in presets[0]['values'] for i in ids]),';',file=f)
  print('static NAMES:[&str;256]=',json.dumps([p['name'] for p in presets],ensure_ascii=False),';',file=f)

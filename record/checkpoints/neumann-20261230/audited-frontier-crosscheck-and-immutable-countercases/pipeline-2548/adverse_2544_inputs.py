"""Read-only adverse fixtures on the unmodified author's actual checker, never patching its code."""
import importlib.util,itertools,hashlib,json,pathlib
p=pathlib.Path(__file__).resolve().parents[1]/'operator-signatures/verify_native_coherent_charge_spectator_erasure.py'
f=importlib.util.spec_from_file_location('spectator_original',p);m=importlib.util.module_from_spec(f);f.loader.exec_module(m);initial=hashlib.sha256(p.read_bytes()).hexdigest()
trusted=json.load(open(p.parent/'manifest.json'))['files'][p.name];assert initial==trusted
cases=good=adverse=0
for h in itertools.product(range(4),repeat=4):
 s=m.sig(h)
 if sum(max(0,v) for _,v in s)!=1:continue
 a,b,k=m.key(h);i=next(z for z,d in s if d==1);j=next(z for z,d in s if d==-1)
 order=lambda x,y,flip:(y,x) if flip else (x,y)
 base=order(i,k,a)+order(j,k,b)
 m.ck('correct submitted reconstruction',int(h!=base));good+=1
 for wrong in range(4):
  if wrong==k:continue
  guessed=order(i,wrong,a)+order(j,wrong,b)
  try:m.ck('incorrect submitted spectator',int(h!=guessed))
  except AssertionError:adverse+=1
  else:raise ValueError(('wrong spectator accepted',h,guessed))
 cases+=1
assert cases==144 and good==144 and adverse==432,(cases,good,adverse)
assert hashlib.sha256(p.read_bytes()).hexdigest()==initial
print(json.dumps(dict(scope='Fresh adverse inputs, unchanged scientific source and predicate. Not a source mutant.',original_sha256=initial,correct=good,wrong_spectators_rejected=adverse,status='PASS'),sort_keys=True))

"""Lossless and reversible renderer-only aliases of three frozen byte sources. Default verifies; --author writes new aliases."""
from pathlib import Path
import hashlib,re,json,sys
D=Path(__file__).parent
files=[
 ("universal_joint_mesoscopic_dyson_free_density_sine","101599506b4739693f669566381084985c98be574b2d7296d31d7d49a32bd06d",302,5),
 ("universal_joint_mesoscopic_dyson_quenched_windows","c6c12342867b0b669ffc38c41385155cda9f80fa7c706251bf972f3eb7e6a211",92,4),
 ("original_heat_barycentric_density_order_and_cauchy_angle_ancestry","c6e292054079777f7e16acba01f71b4e84d5367b7ee4ed4239fab735e0734f42",124,5)]
sha=lambda b:hashlib.sha256(b).hexdigest()
def old_tokens(data):
 # Keep every interstitial byte, including blank edges. Source has no math-dollar/prose-dollar ambiguities.
 tokens=[];e=0
 for m in re.finditer(rb'\$([^\$\r\n]+)\$|\\\[([\s\S]*?)\\\]',data):
  tokens.extend(((b'prose',data[e:m.start()]), (b'inline',m.group(1)) if m.group(1) is not None else (b'display',m.group(2))));e=m.end()
 tokens.append((b'prose',data[e:]))
 for kind,b in tokens:
  assert b'$' not in b and rb'\[' not in b and rb'\]' not in b
 return tokens
def new_tokens(data):
 # Deliberately separate byte scanner, with explicit delimiter balance and fallback for ordinary TeX escapes.
 out=[];p=0;begin=0;state=b'prose'
 while p<len(data):
  t=data[p:p+2]
  if t not in (rb'\(',rb'\)',rb'\[',rb'\]'):
   p+=1;continue
  if state==b'prose':
   assert t in (rb'\(',rb'\[');out.append((state,data[begin:p]));state=b'inline' if t==rb'\(' else b'display'
  else:
   assert t==(rb'\)' if state==b'inline' else rb'\]');out.append((state,data[begin:p]));state=b'prose'
  p+=2;begin=p
 assert state==b'prose';out.append((state,data[begin:]));return out
def token_hash(toks):
 h=hashlib.sha256()
 for a,b in toks:h.update(len(a).to_bytes(8,'big')+a+len(b).to_bytes(8,'big')+b)
 return h.hexdigest()
records=[]
for stem,original_hash,ni,nd in files:
 a=(D/(stem+'.md')).read_bytes();assert sha(a)==original_hash
 assert not any(x in a for x in (b'$$',rb'\$',rb'\(',rb'\)',bytes([96]),b'\r'));assert all(line.count(b'$')%2==0 for line in a.splitlines())
 # Transformation via alternating delimiter glyphs only: no reflow or reserialization of the text.
 parts=a.split(b'$');assert len(parts)==2*ni+1
 b=parts[0]+b''.join((rb'\(' if i%2==0 else rb'\)')+v for i,v in enumerate(parts[1:]))
 cp=D/(stem+'_canonical.md')
 if '--author' in sys.argv and not cp.exists():cp.write_bytes(b)
 assert cp.read_bytes()==b and b'$' not in b and b.count(rb'\[')==nd and b.count(rb'\]')==nd
 old=old_tokens(a);new=new_tokens(b);assert old==new
 assert sum(k==b'inline' for k,_ in old)==ni and sum(k==b'display' for k,_ in old)==nd
 assert b.replace(rb'\(',b'$').replace(rb'\)',b'$')==a and len(b)==len(a)+2*ni
 records.append({'old':stem+'.md','old_sha256':sha(a),'new':cp.name,'new_sha256':sha(b),'inline':ni,'display':nd,'ordered_prose_inline_display_parts':len(old),'token_length_prefixed_sha256':token_hash(old),'old_bytes':len(a),'new_bytes':len(b),'literal_or_escaped_dollar':0,'leftover_dollar':0,'exact_reverse_bytes':True})
print(json.dumps({'scope':'rendering-only aliases of pinned sources; untouched author originals and original gates','records':records},ensure_ascii=False,sort_keys=True,indent=2))

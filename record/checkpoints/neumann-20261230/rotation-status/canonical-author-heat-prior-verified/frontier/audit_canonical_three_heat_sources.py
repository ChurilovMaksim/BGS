"""Independent boundary-sensitive comparison of inline math, display math, code, text."""
from pathlib import Path
import re,hashlib,json
root=Path(__file__).resolve().parent.parent/'spectral62'
files=[('universal_joint_mesoscopic_dyson_free_density_sine','10159950','0a35533c'),('universal_joint_mesoscopic_dyson_quenched_windows','c6c12342','e12638aa'),('original_heat_barycentric_density_order_and_cauchy_angle_ancestry','c6e29205','18f74c46')]
def H(s):return hashlib.sha256(s).hexdigest()
def typed(data,raw):
 pattern=rb'(?<!\\)(?:\\\[|\\\]|\\\(|\\\)|\$+|\x60+)'
 pos=0;mode='text';parts=[];cnt={};code=None
 for m in re.finditer(pattern,data):
  tok=m[0]
  if mode=='code' and tok!=code:continue
  if tok.startswith(b'\x60') and mode not in ('text','code'):raise ValueError('literal backtick in math')
  if tok.startswith(b'\x60'):
   parts.append((mode,data[pos:m.start()]));parts.append(('literal-code-delim',tok));mode,code=('code',tok) if mode=='text' else ('text',None)
  else:
   if tok==b'$':
    if not raw: raise ValueError('nonnative dollar')
    pad='inline';op=mode=='text'
   elif tok in [br'\[',br'\]']:pad='display';op=tok==br'\['
   elif tok in [br'\(',br'\)']:pad='inline';op=tok==br'\('
   else:raise ValueError('ambiguous dollar run')
   if (op and mode!='text') or (not op and mode!=pad):raise ValueError(('mismatch',mode,tok))
   parts.append((mode,data[pos:m.start()]));parts.append(('boundary',('+' if op else '-')+pad))
   if op:cnt[pad]=cnt.get(pad,0)+1
   mode=pad if op else 'text'
  pos=m.end()
 parts.append((mode,data[pos:]))
 if mode!='text':raise ValueError('open delimiter at EOF')
 return parts,cnt
out={}
for name,old,new in files:
 a=(root/(name+'.md')).read_bytes();b=(root/(name+'_canonical.md')).read_bytes()
 assert H(a).startswith(old) and H(b).startswith(new) and b'$' not in b and br'\$' not in a
 before,x=typed(a,True);after,y=typed(b,False);assert x==y and before==after
 assert all(b'\n' not in body and bool(body) for k,body in before if k=='inline')
 wrong=b.replace(br'\(',br'\)',1)
 try:typed(wrong,False)
 except ValueError:pass
 else:raise AssertionError('swapped boundary escaped')
 change=b.replace(br'\(',br'\(+',1);assert typed(change,False)[0]!=before
 out[name]={'original':H(a),'canonical':H(b),'typed_segments':len(before),'count':x,'checks':'all TeX bodies, prose, code, display boundaries, bytewise+typed unchanged; swapped and mutated counterfixtures rejected'}
print(json.dumps(out,sort_keys=True,indent=2))

#!/usr/bin/env python3
"""Rebuild the eleven published TRACE1809–1814 pieces, then audit fourteen proposed notes.
Reads Git by exact old commit, never treats mutable checkout contents as reference.
"""
from pathlib import Path
import argparse,difflib,hashlib,importlib.util,json,re,subprocess,sys
sys.dont_write_bytecode=True
if not __debug__: raise RuntimeError('Assertions required')
BASE='74381ba36121129df0f249ac555951a9ff0726d2'; TREE='8f4bf1d6f044466ab678170e628d40a0bd079b8c'
OLD_SUFFIX='cae293d4cd7438ae031a2e1349e726d04cab3910e4a77d501d40f28a5d878928'
PINS={'neumann_integrate_native_followup_1778_1781_a359_base.py':'0119fa0feaadf68138363bb0b2c838cb37cef21fa9ee76cbc310a9be1d9a91c3','neumann_integrate_fixed_physical_1809_1814.py':'122668757388fe98220d7af41c429bd022150443f6f13b306dca5153784aca38','neumann_integrate_fixed_physical_1815_1821.py':'1b5f3e841c1d33adc3fbb58f2a55fe0bd8ffcc7f65990f0d67ca660e48668751','fixed-physical-1809-1814-local-frozen-inputs.json':'6c03a9e0d039336444d45b65ea660820bebf7830606ed000a719af5e9886d3a4','fixed-physical-1815-1821-unfrozen-inputs-v2.json':'38e1ced718384bfc6aa906aab95060fcecef01bdd534dc26772e5451decd1b88'}
PATTERN=re.compile(r'\\\[(.*?)\\\]|\\\((.*?)\\\)|\$\$(.*?)\$\$|\$([^$\n]+?)\$',re.S)
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p,n):
 s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def fm(m):return [next(x for x in z.groups() if x is not None) for z in PATTERN.finditer(m)]
def norm(s):return re.sub(r'\s+','',s)
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--inputs',type=Path,required=True);p.add_argument('--wrapper',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();d=a.inputs.resolve();w=str(a.wrapper.resolve());o=a.out.resolve();o.mkdir(exist_ok=True,parents=True)
 def git(*args):return subprocess.check_output(['git','-C',str(a.repo.resolve()),*args]);
 assert git('rev-parse',BASE+'^{tree}').decode().strip()==TREE
 rd=lambda n:git('show',f'{BASE}:{n}').decode()
 for n,h in PINS.items():assert sha((d/n).read_bytes())==h,n
 old,prev,nxt=[load(d/n,'p'+str(i)) for i,n in enumerate(PINS) if n.endswith('.py')];f,g=[json.loads((d/n).read_text()) for n in PINS if n.endswith('.json')];data={};suffix='';candidate=''
 for pack,module,key in [(f,prev,'published'),(g,nxt,'candidate')]:
  for n,h in {**pack['sha256'],**pack['source_fragment_sha256']}.items():assert Path(n).name==n and sha((d/n).read_bytes())==h,n
  parts=[];bodies=0;misses=[];inputs=[]
  for row in pack['claims']:
   cid=row['id'];items=[(row.get('source_file',row['proof']),row['proof'],None,cid)]+[(r['file'],r['dest'],r['scope'],cid+'-companion-'+Path(r['dest']).stem) for r in row['companions']]
   for source,dest,scope,id in items:
    content=old.header((d/source).read_text(),cid,scope);canonical='mathematics/fixed-map/'+dest
    if key=='published':assert content==rd(canonical),canonical
    tex=module.render_latex(old,content,id,w);parts.append(tex);formulas=fm(content);bodies+=len(formulas);t=norm(tex)
    for q in formulas:
     if norm(q) not in t:misses.append([source,q])
    inputs.append(dict(source=source,canonical=canonical,key=id,source_sha256=sha((d/source).read_bytes()),render_sha256=sha(tex.encode()),explicit_math_bodies=len(formulas)));(o/(id+'.tex')).write_text(tex)
  suffix=''.join(parts);(o/(key+'-suffix.tex')).write_text(suffix);data[key]=dict(notes=len(parts),sha256=sha(suffix.encode()),explicit_math_bodies=bodies,missing_math=misses,prose_emphasis=suffix.count('\\emph{'),notes_detail=inputs)
  if key=='published':
   assert len(parts)==11 and bodies==376;full=rd('manuscript/unified_sections/fixed_map_frontier.tex');assert full.endswith(suffix) and sha(suffix.encode())==OLD_SUFFIX,('historical published bytes differ',sha(suffix.encode()),str(o/'published-suffix.tex'));assert suffix.count('\\emph{')==6 and not misses
   for token in [r'S_{a,b}=U_N^{a_1}\otimes U_N^{a_2}\otimes\overline{U_N^{b_1}}\otimes\overline{U_N^{b_2}}',r'J*U(I\ensuremath{-}P)VJ',r'\widetilde U',r'\widehat Y']:assert token in suffix
   prefix=full[:len(full)-len(suffix)]; data[key]['actual_prefix_sha256']=sha(prefix.encode());data[key]['actual_full_sha256']=sha(full.encode())
  else:assert len(parts)==14
 data['base_commit']=BASE;data['base_tree']=TREE;data['wrapper_sha256']=sha(Path(w).read_bytes());data['historical_science_pins']=PINS;data['version']=subprocess.check_output([w,'--version']).decode().splitlines()[0];assert data['version']=='pandoc 3.12.1'
 (o/'renderer-replay.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:{kk:vv for kk,vv in v.items() if kk!='notes_detail'} for k,v in data.items() if k in ('published','candidate')},ensure_ascii=False,indent=2));assert not data['candidate']['missing_math'],'Unresolved: check reported exact candidate body before use'
if __name__=='__main__':main()

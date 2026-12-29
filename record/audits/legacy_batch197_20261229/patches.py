import json,difflib,hashlib,subprocess
from pathlib import Path
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={c['id']:c for c in data['claims']};u=t
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:150]))
 return t.replace(a,b)
for n in range(2073,2077):
 c=by[f'BGS-TRACE-{n}'];j=u.index('"id": "'+c['id']+'"');end=u.index('"id": "BGS-TRACE-'+str(n+1)+'"',j);s=u[j:end];v=s
 a=c['boundary'];b=a
 if n==2073:
  b=a.replace('with fixed block size/filters','with fixed block size and fixed filter families containing at least one nonzero filter').replace('No control of the unrestricted','Boolean calibration requires each tested family to contain a nonzero filter and the Boolean function to vanish on all-false; no zero-only/complement law. No control of the unrestricted')
 if n==2074:b=a.replace('under the stated normalization','with minimum cyclic spacing L≥2 and Z_m≥b_r/2')
 if n==2075:b=a.replace('No even-dimensional native law','Ordinary Clark lists distinct from the paired terminal-dual lists, which require fixed nonzero mark phase and half-interleaving in the open adjacent-edge polytope. No even-dimensional native law')
 if n==2076:b=a.replace('For fixed nonzero rank-one phase','For fixed rank-one phase φ∈(0,2π)').replace('finite error and isometry estimates are scoped to their stated norms','finite one-list change / trial residual and differential two-list bounds are distinct, in ordinary radians and the stated weighted norms')
 v=one(v,json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False));c['boundary']=b;u=u[:j]+v+u[end:]
Path('trace2073-2076-registry.patch').write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};seen=set();active=set()
def dfs(x):
 if x in active:raise ArithmeticError(x)
 if x in seen:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);seen.add(x)
for x in graph:dfs(x)
fields=set()
for n in range(2073,2077):
 c=by[f'BGS-TRACE-{n}'];fields.add(c['source'])
 for key in ['verifiers','proof_dependencies','formalization','evidence']:fields.update(c.get(key,[]))
 for dep in c['dependencies']:
  r=by[dep];fields.add(r['source']);fields.update(r.get('proof_dependencies') or [])
hashes={};diff=[]
for f in sorted(fields):
 old=subprocess.check_output(['git','-C',str(root),'show',f'{base}:{f}']);new=(root/f).read_bytes()
 hashes[f]={'main':hashlib.sha256(old).hexdigest(),'union':hashlib.sha256(new).hexdigest()}
 if old!=new:diff.append(subprocess.check_output(['git','-C',str(root),'diff',base,'--',f],text=True))
Path('source-scope-hashes.json').write_text(json.dumps({'origin_main':base,'paths':hashes},indent=2)+'\n')
Path('prior-dependency-diff.txt').write_text('\n'.join(diff));print('pins',len(hashes),'modified',len(diff),'acyclic',len(seen))
manifest=[]
for f in sorted(fields):
 if f.endswith('/MANIFEST.json'):
  m=json.loads((root/f).read_text())
  for x in m['files']:
   if x['path'] not in fields:continue
   old=hashes[x['path']]['main'];manifest.append({'wave':Path(f).parent.name,'path':x['path'],'manifest':x['sha256'],'main':old,'matches':old==x['sha256']})
Path('historical-provenance.json').write_text(json.dumps({'manifest':manifest},indent=2)+'\n')
print('manifest',len(manifest),sum(v['matches'] for v in manifest))
# smoke original frozen rendered excerpt, with outer group matching existing frozen block
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text();a=t.index('% BGS-TRACE-2073 primary source SHA256');b=t.index('% BGS-TRACE-2077 primary source SHA256',a)
Path('section.new.tex').write_text(t[a:b])

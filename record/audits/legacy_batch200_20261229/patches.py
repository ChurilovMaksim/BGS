import json,difflib,hashlib,subprocess
from pathlib import Path
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={c['id']:c for c in data['claims']};u=t
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:150]))
 return t.replace(a,b)
for n in range(2081,2085):
 c=by[f'BGS-TRACE-{n}'];j=u.index('"id": "'+c['id']+'"');end=u.index('"id": "BGS-TRACE-'+str(n+1)+'"',j);s=u[j:end];v=s
 a=c['boundary'];b=a
 if n==2081:
  b=a.replace('divergent positive subtotals in clock density','divergent positive subtotals in clock density on fixed proportional bands, with superpolynomially small square mass and finite-L^s uniform-mark field; cutoff chosen by ineffective diagonal selection and K(N)^2=o(N) leaves canonical selected subtotal o(1)')
 if n==2082:
  b=a.replace('driven by a single closed gauge','driven by a single common closed-gauge parameter (each marked probe is itself closed only when its intercept lies in im L)').replace('under the stated slope/separation conditions','under fixed nonzero integer slopes and simultaneous equal-slope intercept separation on H≫log N dates, or distinct slopes').replace('real/imaginary quadrature calibration on the force','real/imaginary quadrature calibration on nonzero force profiles only, including cosets meeting zero after deleting it')
 if n==2083:
  b=a.replace('with controlled bridge errors','with fixed spacing exponential magnitudes and relative cancellation, or logarithmic spacing exp(c_D m/log N) magnitudes and O(N^-D) residual').replace('The classes are genuine, disjoint, and once counted.','The classes are microscopic ordered coordinate pairs, not disjoint sets of complete force fibres; genuine, disjoint, and once counted. The optional sparse whole-fibre absolute-mass bound is for logarithmic spacing only.')
 if n==2084:
  b=a.replace('when the specified number of admissibly sparse consecutive links is large','N²ρ^H+Nθ^m for H prescribed consecutive links whose endpoints each retain ≤cN off-diagonal pairs; H/log N→∞ for superpolynomial suppression on proportional bands, sufficiently large C log N for prescribed inverse-power accuracy').replace('The no-wrap and primitive restriction applies in its stated regime','The no-wrap condition requires every allowed difference <δN/9; exact primitive-force Möbius mask adds at most a factor m and applies in its stated regime')
 v=one(v,json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False));c['boundary']=b;u=u[:j]+v+u[end:]
Path('trace2081-2084-registry.patch').write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};seen=set();active=set()
def dfs(x):
 if x in active:raise ArithmeticError(x)
 if x in seen:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);seen.add(x)
for x in graph:dfs(x)
fields=set()
for n in range(2081,2085):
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
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text();a=t.index('% BGS-TRACE-2081 primary source SHA256');b=t.index('% BGS-TRACE-2085 primary source SHA256',a)
Path('section.new.tex').write_text(t[a:b])

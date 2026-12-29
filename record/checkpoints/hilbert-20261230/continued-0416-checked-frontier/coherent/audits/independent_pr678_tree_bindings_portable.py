#!/usr/bin/env python3
"""Read exact Git objects, compare all cumulative manifests and latest strict PDF."""
if not __debug__: raise SystemExit('refuses -O/-OO')
import argparse,json,subprocess,hashlib,sys,pathlib,re,collections,functools
cli=argparse.ArgumentParser(description=__doc__)
cli.add_argument('--repository',type=pathlib.Path,required=True,help='Local BGS checkout with the exact two Git commits and their blobs available')
cli.add_argument('--pdf-build',type=pathlib.Path,required=True,help='Strict PDF build directory containing build_manifest.json, the three pass logs, BGS_unified.log and BGS_unified.pdf')
args=cli.parse_args()
repo=args.repository.resolve()
pdf=args.pdf_build.resolve()
pr='dd20205f7c19205f916030739259976b16b00769';local='d8c313bc1c05bfb198a413362048011f4e152287';base='92a8f33c93f29ffd6c8c082848ab4dee65a06888';tree='088ccb274ada1e161b437ec688464e23a0c36210'
H=lambda b:hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.check_output(['git',*args],cwd=repo)
assert git('rev-parse',pr+'^{tree}').decode().strip()==git('rev-parse',local+'^{tree}').decode().strip()==tree
assert git('merge-base','--is-ancestor',base,pr)==b''
paths=git('diff','--name-only',base,pr).decode().splitlines(); bybase=collections.defaultdict(list)
sums={};ss=git('ls-tree','-r','--full-tree',pr).decode().splitlines()
for row in ss:
 info,path=row.split('\t',1);sums[path]=info.split()[-1];bybase[pathlib.PurePosixPath(path).name].append(path)
p=subprocess.Popen(['git','cat-file','--batch'],cwd=repo,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
@functools.lru_cache(maxsize=720)
def raw(blob):
 p.stdin.write((blob+'\n').encode());p.stdin.flush();h=p.stdout.readline().decode().split();assert len(h)==3 and h[1]=='blob',h;data=p.stdout.read(int(h[2]));assert p.stdout.read(1)==b'\n';return data
def get(path):return raw(sums[path])
def load(path):return json.loads(get(path))
asset=[];rows=[];audits=set();claims=[];manifs=[s for s in paths if s.startswith('evidence/research/') and s.endswith('/MANIFEST.json')];tex_paths=[p for p in paths if p.startswith('manuscript/unified_sections/') and p.endswith('.tex')];tex_sha={H(get(p)):p for p in tex_paths};exceptions=[]
for m in manifs:
 d=load(m);prefix=m.rsplit('/',1)[0];assert d['chapter_sha256'] in tex_sha,(m,d['chapter_sha256']);
 for id,ww in d['assets'].items():
  claims.append(int(id.split('-')[-1]));
  for path,sha in ww.items():
   actual=H(get(path));
   if actual!=sha:exceptions.append([m,path,sha,actual]);continue
   asset.append(path)
   if '/audits/' in path and path.endswith('.md'):audits.add(path)
 for r in load(prefix+'/finite_replay.json')['rows']:
  assert (r['exit']!=0 if r['kind']=='guard' else r['exit']==0),(m,r['kind'],r['exit'])
  if r['kind'] in ('compiled','lean','axiom_check_on_exact_source_plus_prints'):assert 'sorryAx' not in r.get('stdout','')
  assert any(H(get(pp))==r['sha256'] for pp in bybase[r['source']]),(m,r['source']);rows.append(r['kind'])
assert set(claims)==set(range(2289,2348));assert not exceptions,exceptions
orig='evidence/research/hilbert_recovered_dirac_2343_2345_20261230';o=load(orig+'/original_source_bindings.json')
for x in o['files']:
 b=get(orig+'/originals/'+x['relative']);assert H(b)==x['sha256'] and len(b)==x['bytes'] and hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==x['git_blob'];
new='evidence/research/hilbert_grand_balanced_2346_2347_20261230';strict=load(new+'/strict-pdf.json');assert (pdf/'build_manifest.json').read_bytes()==get(new+'/strict-pdf.json');
for f,h in strict['source_sha256'].items():assert H(get(f))==h,(f,h)
assert len(strict['passes'])==3 and all(r['returncode']==0 and H((pdf/r['log']).read_bytes())==r['sha256'] for r in strict['passes']);assert strict['sources_unchanged'] and not strict['forbidden_warnings'];actual=(pdf/'BGS_unified.pdf').read_bytes();assert H(actual)==strict['pdf_sha256'] and len(actual)==strict['pdf_bytes'];assert H((pdf/'BGS_unified.log').read_bytes())==strict['latex_log_sha256'];
assert int(re.search(r'^Pages:\s*(\d+)',subprocess.check_output(['pdfinfo',str(pdf/'BGS_unified.pdf')]).decode(),re.M)[1])==strict['page_count']==5556
for name in ('strict-pdf.json','structural-gates.json','finite_replay.json'):assert get(new+'/'+name)==(repo/new/name).read_bytes()
gates=load(new+'/structural-gates.json')['gates'];assert len(gates)==19 and all(x['exit']==0 for x in gates)
print(json.dumps({'status':'PASS','tree':tree,'head':pr,'local_commit':local,'base':base,'diff_paths':len(paths),'manifests':len(manifs),'claims':len(set(claims)),'author_review_manifest_bindings':len(asset),'unique_asset_paths':len(set(asset)),'unique_audit_md':len(audits),'finite_replay_kinds':dict(collections.Counter(rows)),'frozen_original_checkpoint_files':len(o['files']),'strict_tex_inputs':len(strict['source_sha256']),'pdf_sha256':H(actual),'pdf_pages':5556,'pdf_bytes':len(actual),'strict_three_passes':True,'latest_structural_gates':len(gates),'scope':'Git tree/receipt consistency; no hosted CI or review approval inferred.'},sort_keys=True));p.stdin.close();p.wait()

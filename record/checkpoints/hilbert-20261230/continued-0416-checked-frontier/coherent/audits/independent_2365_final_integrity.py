#!/usr/bin/env python3
"""Verify the frozen 2356-2365 local commit, replay evidence, sources and strict PDF.
Usage: python3 independent_2365_final_integrity.py --repository PATH --pdf-build PATH --gate-logs PATH.
A local read-only verifier, not a hosted CI or review approval."""
import sys
if sys.flags.optimize:raise SystemExit('refuses disabled assertions')
import argparse,base64,collections,functools,hashlib,json,pathlib,re,subprocess
P=argparse.ArgumentParser(description=__doc__)
for a in ['repository','pdf-build','gate-logs']:P.add_argument('--'+a,type=pathlib.Path,required=True)
args=P.parse_args();root=args.repository;pdf=args.pdf_build;logs=args.gate_logs
head='970c8dfed97b98ce6534dcf0dc256d28f0231bca';tree='46db2a585ac6be81fdcb77ef0137e70761544cf9'
science='476dc263c11283b0ac6cda8de846d08bc29b8842';old='f73d9a7ce195186e7592e12bbe0a1c833c4e7dbf'
E='evidence/research/hilbert_physical_fusion_2356_2365_20261230/'
chapter='manuscript/unified_sections/hilbert_physical_fusion_2356_2365.tex'
def git(*a):return subprocess.check_output(['git',*a],cwd=root)
def ref(s):return git('rev-parse',s).decode().strip()
assert ref(head+'^{tree}')==tree and ref(head+'^')==science and ref(science+'^')==old
assert git('diff','--name-only',science,head).decode().splitlines()==[E+'strict-pdf.json',E+'structural-gates.json']
H=lambda b:hashlib.sha256(b).hexdigest()
idx={};byname=collections.defaultdict(list)
for item in git('ls-tree','-r','--full-tree',head).decode().splitlines():
    a,path=item.split('\t',1);idx[path]=a.split()[-1];byname[pathlib.PurePosixPath(path).name].append(path)
cat=subprocess.Popen(['git','cat-file','--batch'],cwd=root,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
@functools.lru_cache(maxsize=720)
def blob(key):
    cat.stdin.write((key+'\n').encode());cat.stdin.flush()
    h=cat.stdout.readline().decode().split();assert len(h)==3 and h[1]=='blob',h
    b=cat.stdout.read(int(h[2]));assert cat.stdout.read(1)==b'\n';return b
def get(path):return blob(idx[path])
def j(path):return json.loads(get(path))
manifest=j(E+'MANIFEST.json');assert manifest['base']==old
assets=manifest['assets'];assert list(assets)==[f'BGS-TRACE-{k}' for k in range(2356,2366)]
claims=j('record/claims.json')['claims']; allclaims={r['id']:r for r in claims};assert len(allclaims)==len(claims)==2302
assert len(j('literature/external_dependencies.json')['dependencies'])==179
assert [allclaims[q]['state'] for q in ('BGS-BGS-001','BGS-TRACE-005')]==['open','open']
actual_chapter=get(chapter).decode();assert H(actual_chapter.encode())==manifest['chapter_sha256']
expected=[r'\begingroup\sloppy\setlength{\emergencystretch}{5em}']; paths=[]; auditcnt=0; rawcnt=0
for cid,files in assets.items():
    n=int(cid.rsplit('-',1)[1]);cl=allclaims[cid];assert cl['state']=='proved' and cl['manuscript']==[chapter]
    assert len(cl['proof_dependencies'])==1 and cl['source'] in files and len(cl['formalization'])==1 and len(cl['verifiers'])>=2
    proof=cl['proof_dependencies'][0]; assert proof in files
    aus=[s for s in files if '/audits/' in s and s.endswith('.md')];assert aus;auditcnt+=len(aus)
    shas={H(get(path)) for path in aus}
    assert len(shas)==len(aus)
    assert any(files[proof] in get(path).decode() for path in aus)
    assert files[proof] in get(cl['source']).decode()
    for path,sha in files.items():
        assert H(get(path))==sha,(cid,path);paths.append(path)
    tx=E+'original_tex/'+str(n)+'.tex';s=get(tx).decode()
    for lab in re.findall(r'\\label\{([^}]+)\}',s):s=s.replace('{'+lab+'}','{hilbert30:'+str(n)+':'+lab+'}')
    if n==2365:
        pat=r'\\tag\{2\}\s*(\\end\{split\})';assert len(re.findall(pat,s))==1
        s=re.sub(pat,lambda m:m[1]+r' \tag{2}',s)
    expected += [r'\noindent\textbf{'+cid+r'.} \BgsSource{'+proof+r'}{Proof source.}\par',s.rstrip()]
expected += [r'\endgroup']
prepared=re.sub(r'(\\\))(?=[A-Za-z])',r'\1 ','\n'.join(expected)+'\n')
assert actual_chapter==prepared,'whole chapter differs from ten authored complete originals'
assert get('manuscript/BGS_unified.tex').decode().count(r'\input{'+chapter.removeprefix('manuscript/')+'}')==1
assert len(paths)==len(set(paths))==103
trans=j(E+'raw_inputs/2363/transform.json');assert len(trans)==2
for path,d in trans.items():
    orig=base64.b64decode(b''.join(get(d['reversible_exact']).splitlines()),validate=True)
    assert H(orig)==d['original_sha256'];canon=get(path);assert H(canon)==d['canonical_sha256']
    lines=orig.splitlines(keepends=True);i=d['raw_line']-1
    assert lines[i].endswith(b'\\longrightarrow\\ \n') and not any(l.rstrip(b'\r\n').endswith(b' ') for k,l in enumerate(lines) if k!=i)
    lines[i]=lines[i][:-1]+b'\\relax\n';assert b''.join(lines)==canon;rawcnt+=1
strict=j(E+'strict-pdf.json');assert get(E+'strict-pdf.json')==(pdf/'build_manifest.json').read_bytes()
assert len(strict['source_sha256'])==168
for path,sha in strict['source_sha256'].items():assert H(get(path))==sha,path
assert strict['sources_unchanged'] and not strict['forbidden_warnings'] and strict['status']=='PASS'
assert len(strict['passes'])==3 and all(r['returncode']==0 and H((pdf/r['log']).read_bytes())==r['sha256'] for r in strict['passes'])
assert H((pdf/'BGS_unified.log').read_bytes())==strict['latex_log_sha256']
pbytes=(pdf/'BGS_unified.pdf').read_bytes();assert H(pbytes)==strict['pdf_sha256']=='b97d0f56463f2be37c4b8be1594b3de6e3c414ff20a30d76e431542d35c75c71'
assert len(pbytes)==strict['pdf_bytes']==33569918
pages=int(re.search(r'^Pages:\s*(\d+)',subprocess.check_output(['pdfinfo',str(pdf/'BGS_unified.pdf')]).decode(),re.M)[1]);assert pages==strict['page_count']==5607
gates=j(E+'structural-gates.json')['gates'];assert len(gates)==21
for g in gates:assert g['exit']==0 and H((logs/(g['name']+'.log')).read_bytes())==g['output_sha256'],g['name']
rows=j(E+'independent_integration_replay.json')['rows'];types=collections.Counter();sources=collections.defaultdict(set)
for r in rows:
    a=r['kind'];types[a]+=1; matches=[x for x in byname[r['source']] if x in paths and H(get(x))==r['sha256']];assert len(matches)==1
    src=matches[0];sources[src].add((a,r.get('flag',''),r.get('extra_environment',{}).get('PYTHONOPTIMIZE','')))
    if a=='guard':assert r['exit']!=0 and not r['stdout'] and r['stderr'],r['source']
    else:assert r['exit']==0
    if a.startswith('axiom_'):
        assert r['declarations'] and all(s in r['stdout'] for s in r['declarations']);assert 'sorryAx' not in r['stdout']
        for pure in re.findall(r'depends on axioms: \[(.*?)\]',r['stdout'],re.S):
            assert set(pure.replace('\n',' ').replace(' ','').split(','))<={'propext','Quot.sound','Classical.choice'}
assert types=={'normal':20,'guard':60,'compiled':10,'axiom_check_on_exact_source_plus_prints':10} and len(sources)==30
for f,rows in sources.items():
    assert rows==({('normal','',''),('guard','-O',''),('guard','-OO',''),('guard','','1')} if f.endswith('.py') else {('compiled','',''),('axiom_check_on_exact_source_plus_prints','','')})
cat.stdin.close();cat.wait()
print(json.dumps({'status':'PASS','final_head':head,'final_tree':tree,'science_commit':science,'unchanged_predecessor':old,'data_only_final_diff':2,'packet_claims':10,'unique_exact_asset_paths':len(set(paths)),'independent_review_md':auditcnt,'complete_chapter_reconstructed':True,'raw_2363_inputs_restored':rawcnt,'2365_tag_moved_exactly_once':True,'registered_claims':len(claims),'external_contracts':179,'both_main_targets_open':True,'verified_replay':dict(types),'different_replay_sources':len(sources),'structural_full_logs_verified':len(gates),'strict_PDF_inputs':len(strict['source_sha256']),'strict_pass_logs':len(strict['passes']),'pdf_bytes':len(pbytes),'pdf_pages':pages,'pdf_sha256':H(pbytes),'scope':'Immutable checkout and evidence; not hosted CI or approval.'},indent=2,sort_keys=True))

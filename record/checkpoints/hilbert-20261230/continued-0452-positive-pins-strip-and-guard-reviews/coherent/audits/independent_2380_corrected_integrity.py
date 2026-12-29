#!/usr/bin/env python3
"""Verify the frozen 2374-2380 local commit, replay evidence, sources and strict PDF.
Usage: python3 independent_2380_corrected_integrity.py --repository PATH --pdf-build PATH --gate-logs PATH --selection JSON --selection-root DIR --primary-pdf FILE.
A local read-only verifier, not a hosted CI or review approval."""
import sys
if sys.flags.optimize:raise SystemExit('refuses disabled assertions')
import argparse,base64,collections,functools,hashlib,json,pathlib,re,subprocess
P=argparse.ArgumentParser(description=__doc__)
for a in ['repository','pdf-build','gate-logs','selection','selection-root','primary-pdf']:P.add_argument('--'+a,type=pathlib.Path,required=True)
args=P.parse_args();root=args.repository;pdf=args.pdf_build;logs=args.gate_logs
science='1e5083abb37a05e8dc840d42c02f90dc25ec7a0d';head='c208efeb2fa747a9caa4dfd168b8c3084250b6a8';tree='2aca32628a71dddbc67e6a57a7c04370e4870e6c'
old='6f21f57c9e1c8ad63750e93b7efc392795267f51'
E='evidence/research/hilbert_jensen_physical_2374_2380_20261230/'
chapter='manuscript/unified_sections/hilbert_jensen_physical_2374_2380.tex'
def git(*a):return subprocess.check_output(['git',*a],cwd=root)
def ref(s):return git('rev-parse',s).decode().strip()
assert ref(head+'^{tree}')==tree and ref(head+'^')==science and ref(science+'^')==old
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
assets=manifest['assets'];assert list(assets)==[f'BGS-TRACE-{k}' for k in range(2374,2381)]
claims=j('record/claims.json')['claims']; allclaims={r['id']:r for r in claims};assert len(allclaims)==len(claims)==2317
assert len(j('literature/external_dependencies.json')['dependencies'])==180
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
    expected += [r'\noindent\textbf{'+cid+r'.} \BgsSource{'+proof+r'}{Proof source.}\par',s.rstrip()]
expected += [r'\endgroup']
prepared=re.sub(r'(\\\))(?=[A-Za-z])',r'\1 ','\n'.join(expected)+'\n')
# Reverse only three display wrappers, then restore formatting of these display bodies before a full token comparison.
# All other source bytes, including ordinary prose, outside the three bodies must remain identical.
R=re.compile(r'\\\[\\begin\{gathered\}(.*?)\\end\{gathered\}\s*\\tag\{(\d+)\}\\\]',re.S)
assert [m[2] for m in R.finditer(actual_chapter)]==['2','7','4']
LIT=re.compile(r'\\\[(?:(?!\\\]).)*?\\tag\{(?:2|7|4)\}\\\]',re.S)
new_full=actual_chapter
for mm in reversed(list(R.finditer(actual_chapter))):
    body=mm[1];assert body.count(chr(92)*2)==1
    tok=lambda z:re.sub(r'\s+','',z.replace(r'\qquad','').replace(r'\quad','').replace(chr(92)*2,''))
    candidates=[q[0] for q in LIT.finditer(prepared) if tok(q[0])==tok(r'\['+body+r'\tag{'+mm[2]+r'}\]')]
    assert len(candidates)==1
    new_full=new_full[:mm.start()]+candidates[0]+new_full[mm.end():]
assert new_full==prepared, 'chapter mismatches full authored components outside the visual wrappers' 
assert get('manuscript/BGS_unified.tex').decode().count(r'\input{'+chapter.removeprefix('manuscript/')+'}')==1
assert len(paths)==len(set(paths))==73 and auditcnt==8
sel=json.loads(args.selection.read_bytes());assert H(args.selection.read_bytes())=='db5670fa1ef43dba61845f076c50606be2bc7e588a43296aaf9723189a9c423c'
selected=0
for n,records in sel.items():
    cid='BGS-TRACE-'+n;filemap=assets[cid];reg=allclaims[cid]['source']
    assert collections.Counter(records.values())==collections.Counter(h for p,h in filemap.items() if p!=reg)
    for filepath,h in records.items():assert H((args.selection_root/filepath).read_bytes())==h;selected+=1
assert selected==66
# Verify Poletsky in the original primary 29-page file, not just its bibliographic row.
external=j('literature/external_dependencies.json')['dependencies'];previous=json.loads(git('show',old+':literature/external_dependencies.json'))['dependencies'];assert previous==external[:-1]
mptr=j('literature/metadata_audit.json');cache=j(mptr['cache']);assert get(mptr['digest']).decode().split()[0]==H(get(mptr['cache']))
active=cache['records'][-1];ph=H(args.primary_pdf.read_bytes());assert ph==active['source_observations']['response_sha256']=='f2fb6f80a3d06f3f8cf9073dd138568b0de1850e4ab8751beee811a486bff085'
assert external[-1]['id']==active['id']=='EXT-POLETSKY-1992-JENSEN-DISKS' and len(cache['records'])==180
assert int(re.search(r'^Pages:\s*(\d+)',subprocess.check_output(['pdfinfo',str(args.primary_pdf)]).decode(),re.M)[1])==29
primary_text=subprocess.check_output(['pdftotext','-layout','-f','6','-l','8',str(args.primary_pdf),'-']).decode()
for phrase in ['Jensen measures.', 'Theorem 2.1.', 'a sequence L = {fj }', 'convex.']:assert phrase in primary_text
assert ph in get(mptr['review']).decode()
pred=collections.defaultdict(set)
for row in claims:
    for par in row['dependencies']:pred[par].add(row['id'])
for row in cache['records']:
    direct={c['id'] for c in claims if row['id'] in c['external_dependencies']};reached=set(direct);pending=list(direct)
    while pending:
        t=pending.pop();fresh=pred[t]-reached;reached|=fresh;pending.extend(fresh)
    assert direct==set(row['direct_claim_dependencies']) and (reached-direct)==set(row['transitive_claim_dependencies']),row['id']
assert set(active['direct_claim_dependencies'])=={'BGS-TRACE-2374','BGS-TRACE-2375'} and set(active['transitive_claim_dependencies'])=={'BGS-TRACE-2379'}
assert cache['current_review']==mptr['review'] and cache['checked_on']=='2026-12-30' and '2317' in cache['scope'] and '180' in cache['scope']
assert H(get(mptr['cache']))=='ad130b5847feb47e845616c7fc2505463849bd7918ee8da89f21aaa8e0c8e4e5'
oldcache=json.loads(git('show',science+':'+mptr['cache']));assert {k for k in cache if cache[k]!=oldcache[k]}=={'current_review','checked_on','scope'}
assert set(git('diff','--name-only',science,head).decode().splitlines())=={mptr['cache'],mptr['digest'],E+'structural-gates.json'}
strict=j(E+'strict-pdf.json');assert get(E+'strict-pdf.json')==(pdf/'build_manifest.json').read_bytes()
assert len(strict['source_sha256'])==170
for path,sha in strict['source_sha256'].items():assert H(get(path))==sha,path
assert strict['sources_unchanged'] and not strict['forbidden_warnings'] and strict['status']=='PASS'
assert len(strict['passes'])==3 and all(r['returncode']==0 and H((pdf/r['log']).read_bytes())==r['sha256'] for r in strict['passes'])
assert H((pdf/'BGS_unified.log').read_bytes())==strict['latex_log_sha256']
pbytes=(pdf/'BGS_unified.pdf').read_bytes();assert H(pbytes)==strict['pdf_sha256']=='88302bdca3cefd6a11020163742b7f8f688a0cb6399bf9bbe0fca6d514c78265'
assert len(pbytes)==strict['pdf_bytes']==33919818
pages=int(re.search(r'^Pages:\s*(\d+)',subprocess.check_output(['pdfinfo',str(pdf/'BGS_unified.pdf')]).decode(),re.M)[1]);assert pages==strict['page_count']==5663
gates=j(E+'structural-gates.json')['gates'];assert len(gates)==22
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
assert types=={'normal':15,'guard':45,'compiled':7,'axiom_check_on_exact_source_plus_prints':7} and len(sources)==22
for f,rows in sources.items():
    assert rows==({('normal','',''),('guard','-O',''),('guard','-OO',''),('guard','','1')} if f.endswith('.py') else {('compiled','',''),('axiom_check_on_exact_source_plus_prints','','')})
cat.stdin.close();cat.wait()
print(json.dumps({'status':'PASS_IMMUTABLE_SCIENCE_METADATA_PDF_AND_22_DECLARED_GATES_ONLY','final_head':head,'final_tree':tree,'unchanged_predecessor':old,'packet_claims':7,'independently_selected_frozen_inputs':selected,'unique_exact_asset_paths':len(set(paths)),'independent_review_md':auditcnt,'complete_chapter_reconstructed':True,'visual_wraps':3,'registered_claims':len(claims),'external_contracts':len(external),'prior_external_identities_byte_value_equal':len(previous),'exact_dependency_graphs_recomputed':len(cache['records']),'primary_pdf_sha256':ph,'primary_pdf_pages':29,'cache_three_labels_corrected':True,'active_metadata_review':mptr['review'],'both_main_targets_open':True,'verified_replay':dict(types),'different_replay_sources':len(sources),'structural_full_logs_verified':len(gates),'strict_PDF_inputs':len(strict['source_sha256']),'strict_pass_logs':len(strict['passes']),'pdf_bytes':len(pbytes),'pdf_pages':pages,'pdf_sha256':H(pbytes),'scope':'Immutable checkout, seven science bindings, PDF, metadata and named local gates only. No global computation-suite or hosted PASS; noncanonical optimization guards require separate repair and rerun.'},indent=2,sort_keys=True))

"""Independent bytes-and-cross-ledger audit; optional exact git commit target. No author imports."""
if not __debug__: raise SystemExit('REFUSED: assertions disabled')
import pathlib,subprocess,re,sys,hashlib,json,collections,functools
D=pathlib.Path(__file__).resolve().parents[2];R=D/'root/integrate';H=D/'handoff'; E='evidence/research/hilbert_unmeasured_secular_signed_2348_2355_20261230';CH='manuscript/unified_sections/hilbert_unmeasured_secular_signed_2348_2355.tex';base='484f1111d56568c4d1a8570256c2338320d14c9e';ref=sys.argv[1] if len(sys.argv)>1 else 'worktree'
@functools.cache
def get(path,revision=ref):return (R/path).read_bytes() if revision=='worktree' else subprocess.check_output(['git','show',revision+':'+path],cwd=R)
def J(p,r=ref):return json.loads(get(p,r));
def sha(x):return hashlib.sha256(x).hexdigest()
assert get('record/claims.json',base)!=get('record/claims.json');rows=J('record/claims.json')['claims'];old=J('record/claims.json',base)['claims'];assert len(rows)==2292 and len(old)==2284 and rows[:len(old)]==old
ext='literature/external_dependencies.json';ex=J(ext)['dependencies'];oex=J(ext,base)['dependencies'];assert len(ex)==179 and len(oex)==177;nx={x['id']:x for x in ex};assert all(nx[x['id']]==x for x in oex)
M=J(E+'/MANIFEST.json');assert list(M['assets'])==[x['id'] for x in rows[-8:]];assert sha(get(CH))==M['chapter_sha256']
L=J(E+'/independent_integration_replay.json');assert len(L['rows'])==70;imports=get('formalization/Bgs.lean').decode().splitlines();chap=get(CH).decode();aud=collections.Counter();tests=collections.defaultdict(list)
for v in L['rows']:tests[v['source']].append(v)
for row in rows[-8:]:
 k=row['id'];i=k.split('-')[-1];a=M['assets'][k];assert row['state']=='proved' and row['manuscript']==[CH];assert all(x in nx for x in row['external_dependencies']);assert all(x in a for x in row['verifiers']+row['formalization']+row['proof_dependencies']+[row['source']]);assert chap.count('\\textbf{'+k+'.}')==1
 for p,h in a.items():assert sha(get(p))==h,(k,p);aud['asset_bindings']+=1
 proof,=row['proof_dependencies'];rev=[p for p in a if '/audits/' in p and p.endswith('.md')];assert rev and any(a[proof] in get(p).decode() for p in rev);aud['full_science_receipt_sha']+=1
 canon_tex=next(p for p in a if '/original_tex/' in p);tx=get(canon_tex).decode().rstrip();tx=re.sub(r'\\\)(?=[A-Za-z])',r'\\) ',tx)
 for lab in re.findall(r'\\label\{([^}]+)\}',tx):tx=tx.replace('{'+lab+'}','{hilbert30:'+i+':'+lab+'}')
 if i=='2350':
  assert tx.count('\\[S(\\mathcal E)=\\frac{m}k C_k(s)+o(m),\\qquad S(\\mathcal O)=m+o(m),\\qquad\n S(\\mathcal O\\setminus\\mathcal E)=m[1-C_k(s)/k]+o(m),\n \\quad C_k(s)=\\frac{\\sinh(ks/2)}{\\sinh(s/2)} .\\]')==1;tx=tx.replace('\\[S(\\mathcal E)=\\frac{m}k C_k(s)+o(m),\\qquad S(\\mathcal O)=m+o(m),\\qquad\n S(\\mathcal O\\setminus\\mathcal E)=m[1-C_k(s)/k]+o(m),\n \\quad C_k(s)=\\frac{\\sinh(ks/2)}{\\sinh(s/2)} .\\]','\\[\n\\begin{aligned}\n S(\\mathcal E)&=\\frac{m}k C_k(s)+o(m), & S(\\mathcal O)&=m+o(m),\\\\\n S(\\mathcal O\\setminus\\mathcal E)&=m[1-C_k(s)/k]+o(m), & C_k(s)&=\\frac{\\sinh(ks/2)}{\\sinh(s/2)} .\n\\end{aligned}\n\\]')
 assert tx in chap,(k,'original typesetting not retained');aud['full_typeset_sections']+=1
 for p in row['verifiers']:
  rr=tests[pathlib.Path(p).name];assert len(rr)==4 and all(z['sha256']==a[p] for z in rr);s={(z['kind'],z['flag'],tuple(z['extra_environment'].items()),z['exit']) for z in rr};assert s=={('normal','',(),0),('guard','-O',(),1),('guard','-OO',(),1),('guard','',(('PYTHONOPTIMIZE','1'),),1)};assert all(z['stderr'] and not z['stdout'] if z['kind']=='guard' else z['stdout'] for z in rr);aud['python_per_claim_bindings']+=1
 for p in row['formalization']:
  assert imports.count('import Bgs.'+pathlib.Path(p).stem)==1;rr=tests[pathlib.Path(p).name];assert len(rr)==2 and all(z['exit']==0 and 'sorryAx' not in z['stdout'] and z['sha256']==a[p] for z in rr);assert all(z.get('declarations') for z in rr if z['kind'].startswith('axiom'));aud['lean_per_claim_bindings']+=1
for key in ('BGS-BGS-001','BGS-TRACE-005'):
 assert next(x for x in rows if x['id']==key)==next(x for x in old if x['id']==key);assert next(x for x in rows if x['id']==key)['state']=='open'
# Bound the admitted priority and comment-only adjustments to their exact mathematical sources.
rr350=next(row for row in rows if row['id']=='BGS-TRACE-2350'); assert 'BGS-TRACE-1372' in rr350['dependencies'];assert 'TRACE1372 already establishes general row-gap vertex-only boundary feedback' in chap
p='computations/verification/verify_independent_secular_lift.py';b=get(p);assert sha(b)=='e99a2da9279acde8626379da97a0289ad2a0732715ab5b1accd771d03b371d98';orig=(D/'spectral/review_secular/verify_independent_secular_lift.py').read_bytes();assert sha(orig)=='6fbe55b9c38d286e9370ef2ceecb0c240c4cadf760bdfa15d28faa735f94f81b';a0=orig.splitlines(keepends=True);a1=b.splitlines(keepends=True);assert len(a0)==len(a1);changes=[(a,v) for a,v in zip(a0,a1) if a!=v];assert len(changes)==1 and changes[0][0].lstrip().startswith(b'#') and changes[0][0].endswith(b' \n') and changes[0][0][:-2]+b'\n'==changes[0][1]
# Three-pass strict PDF: all listed source hashes must independently match exact tree blobs.
pdf=J(E+'/strict-pdf.json');assert pdf['status']=='PASS' and pdf['sources_unchanged'] and not pdf['forbidden_warnings'] and len(pdf['passes'])==3 and pdf['page_count']==5581 and pdf['pdf_sha256']=='478cd5a16f02306db68dfccda6384d9eb59958791c8a18f8a65bad29dc0bf430';assert len(pdf['source_sha256'])==167
for s,dig in pdf['source_sha256'].items():assert sha(get(s if s.startswith('manuscript/') else 'manuscript/'+s))==dig,s
probe=J(E+'/structural-gates.json');assert len(probe['gates'])==19 and all(x['exit']==0 for x in probe['gates']);aud['strict_tex_inputs']=167;aud['scoped_structural_gates']=19
G=J('record/claim_verification_inventory.json');assert G['source_blob_sha']==hashlib.sha1(b'blob '+str(len(get('record/claims.json'))).encode()+b'\0'+get('record/claims.json')).hexdigest();assert [q['id'] for q in G['claims'][-8:]]==[q['id'] for q in rows[-8:]]
ptr=J('literature/metadata_audit.json');assert sha(get(ptr['cache']))==get(ptr['digest']).decode().split()[0];cm=J(ptr['cache']); assert len(cm['records'])==179
for o in cm['records']:
 direct={r['id'] for r in rows if o['id'] in r.get('external_dependencies',[])}; stay=set(direct)
 while True:
  fresh={r['id'] for r in rows if stay.intersection(r.get('dependencies',[]))}-stay
  if not fresh:break
  stay|=fresh
 assert sorted(direct)==o['direct_claim_dependencies'] and sorted(stay-direct)==o['transitive_claim_dependencies'];aud['external_impact_closures']+=1
print(json.dumps({'status':'PASS','tree_or_worktree':ref,'old_claims_unchanged':len(old),'old_external_contracts_unchanged':len(oex),'new_claims':8,'claims':len(rows),'contracts':len(ex),'distinct_replay_records':len(L['rows']),'counts':aud,'hash_bindings_manifest':sha(get(E+'/MANIFEST.json')),'strict_pdf_and_hosted_ci_separate':True},indent=2))

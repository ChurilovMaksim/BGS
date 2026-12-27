#!/usr/bin/env python3
"""Read-only plan for exact BGS reconciliation at arbitrary frozen parent heads.
No merge-tree, worktree staging, refs, commit, push or remote changes. Reads Git
objects already available; outputs a local JSON plan with hard-stop issues.
Explicit BASE must be independently verified by the parent against live GitHub.
Recompute on final exact main and research heads before any actual resolution.
"""
import argparse,ast,collections,copy,hashlib,json,os,subprocess
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--repo',required=True);ap.add_argument('--base',required=True);ap.add_argument('--main',required=True);ap.add_argument('--research',required=True);ap.add_argument('--prior-canonical',required=True);ap.add_argument('--output',required=True);args=ap.parse_args()
R=Path(args.repo);env=dict(os.environ,GIT_NO_LAZY_FETCH='1');issues=[]
def git(*a,input=None):return subprocess.check_output(['git','-C',str(R),*a],input=input,env=env)
def full(s):return git('rev-parse','--verify',s+'^{commit}').decode().strip()
B,M,Q,P=map(full,(args.base,args.main,args.research,args.prior_canonical))
def read(ref,p):return git('show',ref+':'+p)
def load(ref,p):return json.loads(read(ref,p))
def index(x,key='id'):
 z={v[key]:v for v in x};assert len(z)==len(x);return z
def ls(ref):return {z.split(b'\t')[1].decode():tuple(z.split(b'\t')[0].decode().split()[::2])for z in git('ls-tree','-rz',ref).split(b'\0')if z}
TB,TM,TQ,TP=map(ls,(B,M,Q,P))
allids={v[1].encode()for t in (TB,TM,TQ,TP) for v in t.values()};missing={x.split()[0].decode()for x in git('cat-file','--batch-check',input=b'\n'.join(allids)+b'\n').splitlines()if x.endswith(b'missing')}
misspaths={s:[p for p,v in t.items()if v[1]in missing]for s,t in [('base',TB),('main',TM),('research',TQ),('prior_canonical',TP)]}
# Complete objects are mandatory before resolving tree, but planning may inspect
# available core JSON even if a PDF/evidence blob is not hydrated yet.
if missing:issues.append(dict(type='missing_exact_git_objects',count=len(missing),note='Hydrate by isolated shallow promisor batch only; never guess bytes.'))
def fail(kind,**detail):issues.append(dict(type=kind,**detail))
def delta(a,b):return {p for p in set(a)|set(b)if a.get(p)!=b.get(p)}
mainchanges=delta(TB,TM);qchanges=delta(TB,TQ);both={p for p in mainchanges&qchanges if TM.get(p)!=TQ.get(p)}
removed_main=set(TB)-set(TM);removed_q=set(TB)-set(TQ)
if removed_main or removed_q:fail('parent_path_deletion_requires_review',main=sorted(removed_main),research=sorted(removed_q))
# Main's actual old claim records and independent research additions, exact.
p='record/claims.json';br,mr,qr=[load(s,p)for s in (B,M,Q)];b,m,q=[index(x['claims'])for x in (br,mr,qr)]
if not set(b)<=set(m) or not set(b)<=set(q):fail('historical_claim_id_removed')
research_old_changes=[i for i in b if q.get(i)!=b[i]]
if research_old_changes:fail('research_changed_base_claim_rows_needs_explicit_review',ids=research_old_changes)
newm=set(m)-set(b);newq=set(q)-set(b);collision=newm&newq
if collision:fail('new_claim_id_collision',ids=sorted(collision))
f={**q,**m};assert set(f)==set(m)|set(q)
statechanges={i:[b[i]['state'],m[i]['state']]for i in b if b[i]['state']!=m[i]['state']}
withdrawn={i for i,v in m.items()if v['state']in ('verification-pending','refuted')}
children=collections.defaultdict(set)
for i,r in f.items():
 for d in r['dependencies']:
  if d not in f:fail('missing_scientific_prerequisite',claim=i,dependency=d)
  children[d].add(i)
def desc(seeds):
 s=set(seeds);todo=collections.deque(seeds)
 while todo:
  a=todo.popleft()
  for z in children[a]-s:s.add(z);todo.append(z)
 return s
withdrawn_impact={i:sorted(desc([i])&newq)for i in withdrawn if desc([i])&newq}
if withdrawn_impact:fail('research_depends_transitively_on_current_withdrawn_or_pending',impacted=withdrawn_impact)
# Actual prior sources revised by main and used transitively by research: these
# are review targets even if claim statuses remain proved, not blanket failure.
anc=set(newq);todo=collections.deque(newq)
while todo:
 i=todo.popleft()
 for d in set(f[i]['dependencies'])-anc:
  if d in f:anc.add(d);todo.append(d)
ancestor_source_changes=[]
for i in sorted(anc&set(m)):
 p=m[i].get('source','');p=p.split('#')[0]if isinstance(p,str)else ''
 if p in mainchanges:ancestor_source_changes.append({'id':i,'source':p,'state':m[i]['state']})
# Exact row maps for verification inventory/epoch, main historical authoritative.
def row_union(path,key):
 bm,mm,qm=[load(s,path)for s in (B,M,Q)];bi,mi,qi=[index(x[key])for x in (bm,mm,qm)]
 changed=[i for i in set(bi)&set(qi) if qi[i]!=bi[i]]
 # Research inventory may deliberately add audit provenance to an old row;
 # never silently lose it if latest main changed same row from baseline.
 conflicts=[i for i in set(mi)&set(qi)if mi[i]!=qi[i] and bi.get(i)!=mi[i] and bi.get(i)!=qi[i]]
 if conflicts:fail('dual_parent_row_conflict',path=path,ids=sorted(conflicts))
 z={**qi,**mi}
 for i in set(mi)&set(qi):
  if mi[i]==bi.get(i) and qi[i]!=bi.get(i):z[i]=qi[i]
 return bm,mm,qm,z,changed
bi,mi,qi,inv,inv_changed=row_union('record/claim_verification_inventory.json','claims');assert set(inv)==set(f)
be,me,qe,epochs,epoch_changed=row_union('record/claim_integration_epochs.json','after_wave3')
# Errata from latest actual main. If research itself added historical rows,
# preserve those exact additional IDs also; conflicting same IDs hard stop.
e_b,e_m,e_q=[load(s,'record/errata.json')for s in (B,M,Q)];eb,em,eq=[index(x['entries'])for x in (e_b,e_m,e_q)]
if not set(eb)<=set(em):fail('latest_main_errata_removal')
if any(eq[i]!=eb[i]for i in set(eq)&set(eb)):fail('research_changed_historical_errata_rows')
err={**eq,**em};errata_renumber={}
for i in sorted((set(em)&set(eq))-set(eb)):
 if em[i]==eq[i]:continue
 # Explicit parent-authorized preservation of the already reviewed local
 # TRACE808 doc-only correction when latest actual main has occupied its ID.
 old=eq[i]
 if old.get('title')=='TRACE808 maintained verifier uses explicit exception guards' and 'TRACE808-documentation-erratum/README.md' in old.get('authority',''):
  nextid=max(int(k.rsplit('-',1)[1])for k in err if k.startswith('ERR-'))+1;newid=f'ERR-{nextid:03d}';assert newid not in err
  z=copy.deepcopy(old);z['id']=newid;err[newid]=z;errata_renumber[i]=newid
 else:fail('errata_new_id_collision',id=i)

# Explicit external source contract union. Main/research distinct new identities
# can both be retained; common rows use strict 3-way semantic field rules and
# require manual review for nontrivial simultaneous conflicting changes.
SENT=object()
def clean(x):return None if x is SENT else x
def merge3(a,b,c,loc):
 if b==c:return b
 if b==a:return c
 if c==a:return b
 if isinstance(b,dict)and isinstance(c,dict):
  base=a if isinstance(a,dict)else {};out={}
  for k in sorted(set(base)|set(b)|set(c)):
   v=merge3(base.get(k,SENT),b.get(k,SENT),c.get(k,SENT),loc+'.'+k)
   if v is not SENT:out[k]=v
  return out
 if loc=='external_dependency_extension.scope' and all(isinstance(z,str)for z in (a,b,c)) and b.startswith(a) and c.startswith(a):
  # This is the explicitly append-only reviewed source admission prose, not
  # a source theorem contract or observation. Both complete parent suffixes
  # are retained verbatim; no new applicability sentence invented.
  return a+b[len(a):]+c[len(a):]
 if loc in ('external_dependency_extension.added_ids','external_dependency_extension.source_reviews') and all(isinstance(z,list)for z in (a,b,c)) and len(set(a))==len(a) and len(set(b))==len(b) and len(set(c))==len(c) and set(a)<=set(b) and set(a)<=set(c):
  # Explicit reviewed admission identity/source-review lists: order is nonsemantic
  # under the exact set guard. Preserve actual-main order and append all review
  # entries unique to research, after proving both parents preserve base set.
  return b+[x for x in c if x not in b]
 if isinstance(b,list)and isinstance(c,list)and isinstance(a,list)and b[:len(a)]==a and c[:len(a)]==a:
  # Both append-only. Preserve exact earlier list and each unique added row.
  return b+[x for x in c[len(a):]if x not in b]
 fail('nonmonotonic_dual_contract_field',field=loc,main=clean(b),research=clean(c));return b
p='literature/external_dependencies.json';extb,extm,extq=[index(load(s,p)['dependencies'])for s in (B,M,Q)];ext={}
for i in sorted(set(extm)|set(extq)):
 if i in extm and i in extq:ext[i]=merge3(extb.get(i,SENT),extm[i],extq[i],i)
 else:ext[i]=copy.deepcopy(extm.get(i,extq.get(i)))
if not set(extb)<=set(ext):fail('external_contract_removed')
# Sealed external extension exact dynamic count. Historical base complement is
# derived from declared epoch extension, not a hardcoded current 87/88 count.
xb,xm,xq=[e['external_dependency_extension']for e in (be,me,qe)]
base_sealed=set(extb)-set(xb['added_ids']);extra_ids=set(ext)-base_sealed
assert len(base_sealed)==39 # original immutable sealed leaf, not current count
if set(xm['added_ids'])!=set(extm)-base_sealed or set(xq['added_ids'])!=set(extq)-base_sealed:fail('parent_epoch_external_admission_mismatch')
ext_epoch=merge3(xb,xm,xq,'external_dependency_extension');assert set(ext_epoch['added_ids'])==extra_ids or issues
# Explicit historical amendment arrays retained separately; merge only by
# immutable row identity plus 3-way values. Multi-amendment same ID permitted.
for path,key in [('record/external_epoch_amendments.json','amendments'),('record/wave2_promoted_claim_review_amendments.json','amendments')]:
 try:
  vals=[load(s,path)for s in (B,M,Q)];merge3(vals[0],vals[1],vals[2],path)
 except KeyError:fail('amendment_schema_needs_explicit_review',path=path)
# Metadata records merge *all* non-graph reviewed fields, including ancillary
# audit fields missing in an older research cache. No source grade fabricated.
no={'direct_claim_dependencies','transitive_claim_dependencies'}
def getcache(ref,rows):
 ptr=load(ref,'literature/metadata_audit.json');data=read(ref,ptr['cache']);assert hashlib.sha256(data).hexdigest()==read(ref,ptr['digest']).decode().split()[0]
 cache=json.loads(data);cs=index(cache['records']);out=collections.defaultdict(set)
 for i,v in rows.items():
  for d in v['dependencies']:out[d].add(i)
 for i,z in cs.items():
  d={k for k,v in rows.items()if i in v['external_dependencies']};s=set(d);todo=collections.deque(d)
  while todo:
   a=todo.popleft()
   for y in out[a]-s:s.add(y);todo.append(y)
  assert set(z['direct_claim_dependencies'])==d and set(z['transitive_claim_dependencies'])==s-d,(ref,i)
 return ptr,cache,cs
pb,bc,bcs=getcache(B,b);pm,mc,mcs=getcache(M,m);pq,qc,qcs=getcache(Q,q)
def monotone(a,b,loc):
 if a==b:return copy.deepcopy(a)
 if isinstance(a,str)and isinstance(b,str):
  if b.startswith(a):return b
  if a.startswith(b):return a
 if isinstance(a,list)and isinstance(b,list):
  if b[:len(a)]==a:return copy.deepcopy(b)
  if a[:len(b)]==b:return copy.deepcopy(a)
 if isinstance(a,dict)and isinstance(b,dict):
  z=copy.deepcopy(a)
  for k,v in b.items():z[k]=monotone(a[k],v,loc+'.'+k)if k in a else copy.deepcopy(v)
  return z
 fail('metadata_nonmonotonic_field_requires_exact_review',field=loc);return copy.deepcopy(a)
records={};mdelta=[];field_restore=[]
for i in sorted(ext):
 ma={k:v for k,v in mcs.get(i,{}).items()if k not in no};qa={k:v for k,v in qcs.get(i,{}).items()if k not in no}
 # Two exact already reviewed applications of the existing Dritschel/Rovnyak
 # identity were added on the research side only. This is not a general
 # exception to monotonicity: require unchanged base/main row, exact note,
 # preserve every historical observation, and permit only the known fields.
 ba={k:v for k,v in bcs.get(i,{}).items()if k not in no}
 if i=='EXT-DR-2009' and ma==ba and qa!=ma and 'additional_matrix_application_review' in qa:
  dr=qa['additional_matrix_application_review']; nr=dr.get('primary_comparison_note','')
  delta_fields={k for k in set(ma)|set(qa) if ma.get(k)!=qa.get(k)}
  expected_fields={'checked_on','application_review','project_sources','accepted_registry_fields','additional_matrix_application_review'}
  exact=delta_fields==expected_fields and set(ma)<=set(qa) and ma['checked_on']=='2026-10-06' and qa['checked_on']=='2026-12-27' and qa['application_review'].startswith(ma['application_review']) and qa['project_sources'][:len(ma['project_sources'])]==ma['project_sources'] and qa['source_observations']==ma['source_observations'] and qa['identity_status']==ma['identity_status'] and qa['application_status']==ma['application_status'] and dr.get('primary_comparison_sha256')=='86dbfd5a34dcbbb46367835d7bce2646ca41cc4f7a7f32ba61cfa6535ff8e955' and nr in TQ and hashlib.sha256(read(Q,nr)).hexdigest()==dr.get('primary_comparison_sha256') and [v.get('claim')for v in dr.get('additional_uses',[])]==['BGS-TRACE-1856','BGS-TRACE-1859'] and dr.get('additional_uses')==ext[i].get('additional_uses')==qa['accepted_registry_fields'].get('additional_uses')
  if not exact:fail('DR_2009_reviewed_one_sided_metadata_extension_guard_failed',fields=sorted(delta_fields))
  else:
   assert all(qa['accepted_registry_fields'].get(k)==ext[i].get(k)for k in ('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses'))
  z=copy.deepcopy(qa) if exact else monotone(ma,qa,i)
 else:z=monotone(ma,qa,i)
 for k in ma:
  if k not in qa and i in qcs:field_restore.append({'id':i,'field':k,'from':'main'})
 for k in ('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses'):
  if z.get('accepted_registry_fields',{}).get(k)!=ext[i].get(k):fail('merged_metadata_registry_field_mismatch',id=i,field=k)
 d={k for k,v in f.items()if i in v['external_dependencies']};s=desc(d);t=s-d;z['direct_claim_dependencies']=sorted(d);z['transitive_claim_dependencies']=sorted(t);records[i]=z
 changes={}
 for side,prior in [('main',mcs.get(i)),('research',qcs.get(i))]:
  if prior is None:changes[side]={'identity_added':True,'direct_adds':sorted(d),'transitive_adds':sorted(t)};continue
  od=set(prior['direct_claim_dependencies']);ot=set(prior['transitive_claim_dependencies']);dd={'direct_adds':sorted(d-od),'direct_removals':sorted(od-d),'transitive_adds':sorted(t-ot),'transitive_removals':sorted(ot-t)}
  if any(dd.values()):changes[side]=dd
 if changes:mdelta.append({'id':i,'changes':changes})
# Parent metadata top-level observation provenance must also be carried, not
# silently overwrite the main selected-cache report with an earlier research one.
provenance=monotone(mc.get('supplemental_review_provenance',{}),qc.get('supplemental_review_provenance',{}),'supplemental_review_provenance')
# Immutable parent proof/evidence paths, including research attachment paths.
def attachments(rows,tree):
 paths=set()
 for c in rows:
  for fld in ('source','evidence','proof_dependencies','verifiers','formalization'):
   vals=c.get(fld,[]);vals=[vals]if isinstance(vals,str)else vals
   for v in vals:
    p=v.split('#')[0]
    if p in tree:paths.add(p)
    else:paths.update(x for x in tree if x.startswith(p.rstrip('/')+'/'))
 return paths
assets=attachments([q[i]for i in newq],TQ);dualassets=sorted(assets&both)
if dualassets:fail('dual_changed_research_attachment_requires_exact_review',paths=dualassets)
parent_evidence_conflict=sorted(p for p in both if p.startswith(('evidence/','archive/evidence/')))
if parent_evidence_conflict:fail('dual_changed_evidence_requires_exact_review',paths=parent_evidence_conflict)
# Parent prior canonical PDF receipt: preserve immutable source link and bytes of
# receipt even if further research branch did not inherit this canonical commit.
prior=load(P,'manuscript/current_snapshot.json');pdf_main=load(M,'manuscript/current_snapshot.json');pdf_research=load(Q,'manuscript/current_snapshot.json')
# Exact guard counts are dynamic and must be inspected at freeze, never silently
# changed if new identities have no reviewed source. Plan flags both-side edits.
guards=['computations/verification/wave2_integration_audit.py','computations/maintenance/tests/test_external_epoch_preservation.py'];guard_plan={p:{'main_changed':p in mainchanges,'research_changed':p in qchanges,'both_changed':p in both}for p in guards}
# Guard source verification: exact AST equivalence except dynamic admission
# set and exact two test count constants. No weakened negative predicates.
def allow_guard(ref):
 tree=ast.parse(read(ref,guards[0]));nodes=[n for n in ast.walk(tree)if isinstance(n,ast.Assign)and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)and n.targets[0].id=='allowed'and isinstance(n.value,ast.Set)];assert len(nodes)==1
 ids={ast.literal_eval(z)for z in nodes[0].value.elts};nodes[0].value.elts=[]
 return ids,ast.dump(tree,include_attributes=False)
def count_guard(ref):
 tree=ast.parse(read(ref,guards[1]));hits=[]
 for n in ast.walk(tree):
  if isinstance(n,ast.Call)and isinstance(n.func,ast.Attribute)and n.func.attr=='assertEqual'and len(n.args)==2 and isinstance(n.args[0],ast.Call)and isinstance(n.args[0].func,ast.Name)and n.args[0].func.id=='check_external_epoch'and isinstance(n.args[1],ast.Tuple):
   v=ast.literal_eval(n.args[1]);assert len(v)==2 and v[0]==39;hits.append(v);n.args[1]=ast.Tuple(elts=[ast.Constant(39),ast.Constant(0)],ctx=ast.Load())
 assert len(hits)==2 and hits[0]==hits[1]
 return hits[0],ast.dump(tree,include_attributes=False)
try:
 ag=[allow_guard(s)for s in (B,M,Q)];cg=[count_guard(s)for s in (B,M,Q)]
 assert all(a[1]==ag[0][1]for a in ag) and all(c[1]==cg[0][1]for c in cg)
 assert all(a[0]==set(x['added_ids'])for a,x in zip(ag,(xb,xm,xq))) and all(c[0]==(39,len(x['added_ids']))for c,x in zip(cg,(xb,xm,xq)))
 assert ag[1][0]|ag[2][0]==extra_ids
 guard_plan['exact_allowed_ids_union']=sorted(extra_ids);guard_plan['exact_test_counts']=[39,len(extra_ids)];guard_plan['all_other_parent_AST_identical']=True
except Exception as exc:fail('guard_source_requires_explicit_review',error=str(exc))
ans=dict(scope='READ-ONLY exact parent source plan; no virtual merge or repository writes; re-run at actual final main and reviewed research freeze',base=B,main=M,research=Q,prior_canonical=P,base_tree=git('rev-parse',B+'^{tree}').decode().strip(),main_tree=git('rev-parse',M+'^{tree}').decode().strip(),research_tree=git('rev-parse',Q+'^{tree}').decode().strip(),counts={'base_claims':len(b),'main_claims':len(m),'research_claims':len(q),'combined_claims':len(f),'main_additions':len(newm),'research_additions':len(newq),'main_historical_changes':sum(m.get(i)!=b[i]for i in b),'main_errata':len(em),'combined_errata':len(err),'external_identities':len(ext),'sealed':len(base_sealed),'extension':len(extra_ids),'combined_scientific_edges':sum(len(v['dependencies'])for v in f.values()),'research_attachments':len(assets),'combined_metadata_delta_records':len(mdelta),'main_path_changes':len(mainchanges),'research_path_changes':len(qchanges),'dual_modified_different_paths':len(both)},new_research_ids=sorted(newq),current_main_state_changes=statechanges,withdrawn_dependency_impact=withdrawn_impact,main_changed_research_ancestor_sources=ancestor_source_changes,main_and_research_dual_changed_paths=sorted(both),metadata_fields_restore=field_restore,metadata_graph_deltas=mdelta,parent_metadata_pointers={'main':pm,'research':pq},epoch_source_reviews_preserved=len(ext_epoch.get('source_reviews',[])),exact_guard_paths=guard_plan,missing_objects_by_parent=misspaths,prior_canonical_pdf={'sha256':prior.get('pdf_sha256'),'pages':prior.get('page_count'),'receipt_blob':TP['manuscript/current_snapshot.json'][1]},errata_renumber=errata_renumber,main_pdf={'sha256':pdf_main.get('pdf_sha256'),'pages':pdf_main.get('page_count'),'receipt_blob':TM['manuscript/current_snapshot.json'][1]},research_pdf={'sha256':pdf_research.get('pdf_sha256'),'pages':pdf_research.get('page_count'),'receipt_blob':TQ['manuscript/current_snapshot.json'][1]},hard_stop_issues=issues)
Path(args.output).write_text(json.dumps(ans,ensure_ascii=False,indent=2)+'\n')
print('READ-ONLY plan',ans['counts'],'hard-stop issues',[(i['type'],i.get('field'))for i in issues])

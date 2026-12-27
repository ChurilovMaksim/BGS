#!/usr/bin/env python3
"""Resolve ONLY the audited proof/audit stack merge shape in an isolated worktree.

Prerequisite: HEAD is exact main, and git read-tree --reset -u of the
explicit-base virtual merge tree was performed in this disposable worktree.
No commit, push, fetch, remote mutation or other branch is touched here.
"""
import argparse,copy,hashlib,json,os,re,subprocess
from pathlib import Path

CONFLICTS = {
 'README.md','README.ru.md','RESULTS.md','STATUS.md',
 'computations/verification/replay_h209_margins.py','docs/corpus_atlas.md',
 'formalization/Bgs.lean','formalization/README.md','literature/metadata_audit.json',
 'manuscript/appendix_a_claim_index.tex','manuscript/registry_snapshot.tex',
 'mathematics/results.md','record/claim_verification_inventory.json',
 'record/manuscript_coverage.json','record/scientific_dependency_graph.md',
}

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--root',type=Path,required=True)
 ap.add_argument('--main',required=True)
 ap.add_argument('--research',required=True)
 ap.add_argument('--base',required=True)
 ap.add_argument('--expected-added',type=int,required=True)
 ap.add_argument('--manifest',type=Path,required=True)
 a=ap.parse_args()
 root=a.root.resolve();manifest=a.manifest.resolve()
 if root.name.startswith('bgs-consolidation') is False:raise RuntimeError('Refuse non-consolidation checkout')
 if manifest.is_relative_to(root):raise RuntimeError('Manifest must be outside local dry-run repo')
 os.chdir(root)
 def git(*args):return subprocess.check_output(['git',*args])
 def read(ref,path):return git('show',ref+':'+path)
 def load(ref,path):return json.loads(read(ref,path))
 def file(path):return json.loads(Path(path).read_text())
 def dump(path,obj):Path(path).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 assert git('rev-parse','HEAD').decode().strip()==a.main
 assert not git('diff','--name-only').strip(), 'Unexpected unstaged work in dry-run'
 assert not git('ls-files','--others','--exclude-standard').strip(), 'Unexpected untracked work'
 original_tree=git('write-tree').decode().strip()
 staged=set(git('diff','--cached','--name-only').decode().splitlines())
 conflict={p for p in staged if Path(p).is_file() and p.endswith(('.md','.py','.tex','.json','.lean')) and any(x.startswith('<<<<<<< ') for x in Path(p).read_text(encoding='utf-8').splitlines())}
 if conflict!=CONFLICTS:raise RuntimeError(f'Unexpected conflict shape: added={conflict-CONFLICTS}, missing={CONFLICTS-conflict}; manual review required')
 # Before writes: exact old-row and new-row preservation in the auto merge.
 p='record/claims.json'; base={r['id']:r for r in load(a.base,p)['claims']};old={r['id']:r for r in load(a.main,p)['claims']};research={r['id']:r for r in load(a.research,p)['claims']};merged={r['id']:r for r in file(p)['claims']}
 assert len(merged)==len(file(p)['claims'])
 added=set(research)-set(base)
 assert len(added)==a.expected_added and added.isdisjoint(old)
 assert all(merged.get(k)==v for k,v in old.items())
 assert all(merged.get(k)==research[k] for k in added)
 assert set(merged)==set(old)|added
 # Both sides of the actual H209 code conflict must have the previously
 # audited exact private-regeneration form; fail on new semantics.
 p=Path('computations/verification/replay_h209_margins.py');s=p.read_text()
 assert 'def regenerate_and_check():' in s and s.count('<<<<<<< ')==1
 begin=s.index('<<<<<<< ');middle=s.index('\n=======\n',begin);end=s.index('>>>>>>> ',middle);stop=s.index('\n',end)+1
 left,right=s[begin:middle],s[middle:end]
 assert all(x in left for x in ['tempfile.TemporaryDirectory','shutil.copy2','check=True','read_bytes','return check(regenerated)'])
 assert all(x in right for x in ['TemporaryDirectory','shutil.copyfile','check=True','read_bytes','return check(generated)'])
 replacement='''    """Regenerate exact edge matrices without mutating archived inputs."""
    source = DATA.parent
    with tempfile.TemporaryDirectory(prefix="bgs-h209-margins-") as directory:
        work = Path(directory)
        staged_generator = work / "coefficients.py"
        shutil.copy2(source / "coefficients.py", staged_generator)
        subprocess.run([sys.executable, "-B", str(staged_generator)],
                       cwd=work, check=True, stdout=subprocess.DEVNULL)
        regenerated = work / "data"
        for name in ("digits.json", "bounds.json", "error_budget.json"):
            if (regenerated / name).read_bytes() != (DATA / name).read_bytes():
                raise RuntimeError(f"Exact regeneration changed {name}")
        return check(regenerated)
'''
 s=s[:begin]+replacement+s[stop:]
 s=s.replace('import sys\nimport shutil\nimport subprocess\nfrom tempfile import TemporaryDirectory\n','import sys\n')
 p.write_text(s)
 # These two conflicts are append-only scoped Lean declarations and descriptions.
 for path in ('formalization/Bgs.lean','formalization/README.md'):
  p=Path(path);s=p.read_text();pat=r'^<<<<<<< [^\n]+\n(.*?)^=======\n(.*?)^>>>>>>> [^\n]+\n'
  t,n=re.subn(pat,lambda m:m.group(1).rstrip()+'\n\n'+m.group(2).lstrip(),s,flags=re.M|re.S)
  assert n==1 and '<<<<<<< ' not in t
  if path.endswith('.lean'):
   imports=re.findall(r'^import (.+)$',t,re.M)
   assert len(imports)==len(set(imports)), 'Duplicate formalization import'
  p.write_text(t)
 # Curated inventory: every actual main row wins exactly, no reclassification;
 # append exactly the non-overlapping research rows.
 p='record/claim_verification_inventory.json';im=load(a.main,p);ih=load(a.research,p)
 A={r['id']:r for r in im['claims']};B={r['id']:r for r in ih['claims']}
 assert set(A)==set(old) and set(B)==set(research)
 assert set(A)|added==set(merged) and added<=set(B)
 out=copy.deepcopy(im);out['claims']=[A[k] if k in A else B[k] for k in [x['id'] for x in ih['claims']]]
 raw=Path('record/claims.json').read_bytes()
 out['source_blob_sha']=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
 out['last_reconciled']=max(im['last_reconciled'],ih['last_reconciled'])
 dump(p,out)
 # Exact merged metadata, no new source observation or unreviewed external
 # applicability. Existing identity fields must be reviewed on at least one
 # side. Only exact union of already-reviewed additional_uses may combine.
 pm=load(a.main,'literature/metadata_audit.json');ph=load(a.research,'literature/metadata_audit.json')
 cm=load(a.main,pm['cache']);ch=load(a.research,ph['cache'])
 rm={r['id']:r for r in cm['records']};rh={r['id']:r for r in ch['records']}
 deps={r['id']:r for r in file('literature/external_dependencies.json')['dependencies']}
 assert set(deps)==set(rm)|set(rh)
 fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses')
 cache=copy.deepcopy(ch);cache['records']=[]
 tag='local_consolidation_'+a.main[:8]+'_'+a.research[:8]
 report=Path('record/audits/metadata_cache_refresh_20261227_'+tag+'/report.md')
 cachepath=Path('evidence/source_metadata/registry_metadata_20261227_'+tag+'.json')
 digestpath=cachepath.with_suffix('.sha256')
 for q in (report,cachepath,digestpath):
  assert not q.exists(),f'Refuse overwrite {q}'
 lines=['# Local-only exact consolidation graph impact','',f'Pinned main {a.main}; research {a.research}; common base {a.base}.',f'Immutable prior caches: {pm["cache"]}, {ph["cache"]}. This is mechanical graph reconciliation and comparison of previously reviewed data, not a new independent scientific source-applicability adjudication. Final combined review is required.','', '## Reviewed identity field selection and graph changes']
 changed=0
 cs=list(merged.values())
 for k in sorted(deps):
  dep=deps[k];left=rm.get(k);right=rh.get(k)
  if left and right:
   for fld in ('source_observations','application_status','identity_status','field_coverage'):
    if left.get(fld)!=right.get(fld):raise RuntimeError(f'Conflicting independent source observation/status {k} {fld}; review manually')
  # If only the main or research row has changed accepted use, prefer the row
  # whose full accepted fields match the exact merged registry.
  matches=[z for z in (right,left) if z and all(dep.get(f)==z['accepted_registry_fields'].get(f) for f in fields)]
  if matches:
   rec=copy.deepcopy(matches[0])
   choice='research' if matches[0] is right else 'historical main'
  else:
   if not left or not right:raise RuntimeError('Unreviewed source identity '+k)
   rec=copy.deepcopy(right);choice='exact union of prior reviewed fields'
   for f in fields:
    v=dep.get(f); lv=left['accepted_registry_fields'].get(f);rv=right['accepted_registry_fields'].get(f)
    if v!=lv and v!=rv:
     if f!='additional_uses' or not all(isinstance(z,list) for z in (v,lv,rv)):
      raise RuntimeError(f'Unreviewed merged identity field {k} {f}')
     enc=lambda xs:{json.dumps(z,sort_keys=True,ensure_ascii=False) for z in xs}
     assert enc(v)==enc(lv)|enc(rv),f'Nonunion additional_uses {k}'
    if f=='additional_uses' or v is not None:rec['accepted_registry_fields'][f]=copy.deepcopy(v)
  # Prior application reviews are preserved in immutable source caches; if
  # different, do not erase either scope in the consolidated cache.
  if left and right and left.get('application_review')!=right.get('application_review'):
   lrev=left.get('application_review');rrev=right.get('application_review')
   if not isinstance(lrev,str) or not isinstance(rrev,str):raise RuntimeError(f'Manual application review union required {k}')
   if lrev not in rrev and rrev not in lrev:
    rec['application_review']='Historical main reviewed scope: '+lrev+'\nResearch reviewed scope: '+rrev
   else:rec['application_review']=max(lrev,rrev,key=len)
  direct={c['id'] for c in cs if k in c.get('external_dependencies',[])};close=set(direct)
  while True:
   extra={c['id'] for c in cs if close.intersection(c.get('dependencies',[]))}-close
   if not extra:break
   close.update(extra)
  trans=close-direct
  prior=right or left;od=set(prior['direct_claim_dependencies']);ot=set(prior['transitive_claim_dependencies'])
  if direct!=od or trans!=ot or choice!='research':
   changed+=1
   lines.append(f'- {k}: accepted identity selection {choice}; direct additions {", ".join(sorted(direct-od)) or "none"}; direct removals {", ".join(sorted(od-direct)) or "none"}; transitive additions {", ".join(sorted(trans-ot)) or "none"}; transitive removals {", ".join(sorted(ot-trans)) or "none"}.')
  rec['direct_claim_dependencies']=sorted(direct);rec['transitive_claim_dependencies']=sorted(trans);cache['records'].append(rec)
 lines+=['',f'Exact changed attachment/identity-selection entries: {changed}; identities {len(cache["records"])}. Both prior immutable cache histories and their source observations survive. No new leaf, automatic source refresh or independent application-status upgrade.']
 report.parent.mkdir(parents=True,exist_ok=True);report.write_text('\n'.join(lines)+'\n')
 cache['previous_review']=ch.get('current_review');cache['current_review']=str(report);cache['checked_on']='2026-12-27'
 cache['scope']='LOCAL-ONLY DRY-RUN: prior reviewed source identities and source observations retained; exact historical and research graph reconciliation; final independent scope review required.'
 dump(cachepath,cache);digestpath.write_text(hashlib.sha256(cachepath.read_bytes()).hexdigest()+'  '+cachepath.name+'\n')
 pointer=copy.deepcopy(ph);pointer.update(cache=str(cachepath),digest=str(digestpath),review=str(report));dump('literature/metadata_audit.json',pointer)
 # Whole open-source/history bodies are unchanged; generated views only.
 for script in ('render_bibliography.py','render_claim_registry.py','render_errata.py','render_research_views.py','render_status.py','render_results.py','render_manuscript_scope.py','render_appendix_a.py'):
  subprocess.run(['python3',str(Path('computations/maintenance')/script)],check=True)
 for p in CONFLICTS:
  assert not any(x.startswith('<<<<<<< ') for x in Path(p).read_text().splitlines()),p
 # The index originally contained exactly the local virtual tree; no unrelated
 # edits/untracked files existed at entry. Now stage only tracked resolutions
 # and the three explicit new local metadata files.
 git('add','-u');git('add','--',str(report),str(cachepath),str(digestpath))
 assert not git('diff','--name-only').strip()
 assert not git('ls-files','--others','--exclude-standard').strip()
 final=git('write-tree').decode().strip()
 statuses=git('diff','--cached','--name-status').decode().splitlines()
 assert all(not x.startswith('D\t') for x in statuses),'Unexpected deleted path'
 ans=dict(main=a.main,research=a.research,base=a.base,virtual_tree=original_tree,resolved_tree=final,claim_count=len(merged),
          main_claims_preserved=len(old),research_claims_added=len(added),added_ids=sorted(added),metadata_identity_count=len(cache['records']),
          metadata_changed_attachment_rows=changed,metadata_review=str(report),staged_name_status=statuses,
          local_only=True,full_ci=False,final_scope_review_required=True)
 manifest.write_text(json.dumps(ans,indent=2)+'\n')
 print('LOCAL ONLY resolved tree',final,'claims',len(merged),'historical',len(old),'research additions',len(added),'metadata deltas',changed)
 print(git('diff','--cached','--shortstat').decode().strip())
 print('Run full registry and historical negative gates; no commit/merge/push performed.')

if __name__=='__main__':main()

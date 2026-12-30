import json,zipfile,hashlib,pathlib,sys,stat
R=pathlib.Path(__file__).resolve().parent;p=pathlib.Path(sys.argv[1]);sha=lambda b:hashlib.sha256(b).hexdigest();A=sha(p.read_bytes());assert A==sys.argv[2];expected=json.load(open(R/'complete-exact-plan.json'));source=expected['source_manifest'];plan=expected['plan'];digest=expected['complete_plan_sha256'];commit=sys.argv[3];tree='b27bf1983535550aa3e3893c3e5ac57274157bf9';base='add69c2cbd6f904b5b1f6b21b8335ef498c0d715';head='931d16115fc4c3765fa44ff2af52be70136b5fbd';assert commit=='a9aa8f7423763f67c3155cb672ce37f5aa1f6d6d';job_id=int(sys.argv[4]);artifact_id=int(sys.argv[5])
sys.path.insert(0,str(R.parent/'union2489/computations/maintenance'));from workspace_sharding import expanded_command,owner
with zipfile.ZipFile(p) as z:
 names=z.namelist();assert len(names)==len(set(names));assert not any(stat.S_ISLNK(v.external_attr>>16) for v in z.infolist());assert all(not pathlib.PurePosixPath(n).is_absolute() and '..' not in pathlib.PurePosixPath(n).parts for n in names)
 w_bytes=z.read('workspace.json');w=json.loads(w_bytes);assert w['input_commit']==commit and w['source_manifest']==source and w['source_tree_sha256_before']==expected['source_tree_sha256']==w['source_tree_sha256_after'] and w['source_tree_unchanged'] is True and w['git_status_before']==w['git_status_after']==[] and w['source_validation_error'] is None and w['allow_dirty'] is False
 assert w['selection']=='complete Python/C++ surface' and w['complete_plan_sha256']==digest and w['passed']==w['total']==len(w['checks'])==len(plan)==2454
 assert [x['name'] for x in w['checks']]==[x['name'] for x in plan];assert len({x['name'] for x in w['checks']})==2454
 allrows={x['name']:x for x in w['checks']};pmap={x['name']:x for x in plan}
 for entry,row in zip(plan,w['checks']):
  assert row['source']==entry['source'] and row['sha256']==source[row['source']] and row['source_unchanged'] is True and row['exit_code']==0 and row['execution_status']=='passed' and row.get('output_artifact_error') is None
  assert sha(z.read('checks/'+row['name']+'.log'))==row['log_sha256']
 for rel,h in w['artifact_file_sha256'].items():assert sha(z.read('checks/'+rel))==h,(rel,h)
 assert len(w['raw_shard_receipts'])==8
 coverage=[];counts=[];output_count=0;progress_count=0;raw_hashes=[]
 for i,d in enumerate(w['raw_shard_receipts']):
  raw=z.read(f'checks/_workspace_shard_receipts/{i}.json');assert sha(raw)==d['sha256'];raw_hashes.append(sha(raw));r=json.loads(raw);assert r['input_commit']==commit and r['source_manifest']==source and r['source_tree_sha256_before']==expected['source_tree_sha256']==r['source_tree_sha256_after'] and r['source_tree_unchanged'] is True and r['git_status_before']==r['git_status_after']==[] and r['source_validation_error'] is None and r['allow_dirty'] is False;assert r['selection']=={'mode':'workspace-shard','index':i,'count':8} and r['complete_plan_sha256']==digest and r['passed']==r['total']==len(r['checks']) and r['path_anchors']==d['path_anchors'];anchors=r['path_anchors'];counts.append(len(r['checks']))
  def path_archive(s):
   rel=pathlib.PurePosixPath(s).relative_to(pathlib.PurePosixPath(anchors['logs']));return 'checks/'+rel.as_posix()
  pb=z.read(path_archive(r['progress_receipt']));assert sha(pb)==r['progress_receipt_sha256'];events=[json.loads(line) for line in pb.splitlines()];assert events[0]['event']=='run_started' and events[-1]['event']=='checks_finished' and events[-1]['checks_and_source_pass'] is True and events[-1]['source_tree_unchanged'] is True and events[-1]['git_status_after']==[] and events[-1]['passed']==events[-1]['total']==len(r['checks'])
  completed=[event for event in events if event['event']=='check_completed'];assert len(completed)==len(r['checks']) and all(event['row']==r['checks'][event['index']] for event in completed);progress_count+=len(completed)
  for row in r['checks']:
   name=row['name'];entry=pmap[name];assert row==allrows[name] and owner(name,8,entry['producer'])==i;coverage.append(name)
   actual=list(row['command']);
   if 'staged_source' in row:assert sha(z.read(path_archive(row['staged_source'])))==row['sha256'];actual[1]=str(pathlib.PurePosixPath(anchors['root'])/entry['source'])
   assert actual==expanded_command(entry['command'],anchors),(name,actual,entry['command'])
   for out in row.get('declared_output_artifacts',[]):
    data=z.read(path_archive(out['path']));assert len(data)==out['bytes'] and sha(data)==out['sha256'];output_count+=1
   if entry['producer'] is not None:
    assert row['producer']==entry['producer'] and row['input_artifact_unchanged'] is True and sha(z.read(path_archive(row['input_artifact'])))==row['input_artifact_sha256']
 assert len(coverage)==len(set(coverage))==len(plan) and set(coverage)==set(pmap) and counts==[49,382,323,331,329,405,308,327] and progress_count==2454
 aggr=z.read('checks/_workspace_shard_receipts/aggregate_progress.jsonl');assert sha(aggr)==w['progress_receipt_sha256'];a=[json.loads(line) for line in aggr.splitlines()];assert a[0]['event']=='run_started' and a[-1]['event']=='checks_finished' and a[-1]['checks_and_source_pass'] is True and a[-1]['passed']==a[-1]['total']==2454;assert [e['row'] for e in a if e['event']=='check_completed']==w['checks']
 ex=w['explicit_replays'];eb=z.read('checks/_explicit_replay_receipt.json');assert sha(eb)==ex['receipt_sha256'];e=json.loads(eb);assert e['kind']=='explicit-replay-successful-job-files' and e['input_commit']==commit and e['source_manifest']==source and e['source_tree_sha256']==expected['source_tree_sha256'] and e['workflow_sha256']==source['.github/workflows/ci.yml'];assert len(e['logs'])==254
 for rel,h in e['logs'].items():assert sha(z.read('checks/_explicit_replays/'+rel))==h,(rel,h)
 sup=z.read('fixed-map-replay/verification.json');assert sha(sup)==e['supplement_sha256']==ex['supplement_sha256'] and len(sup)>0
 receipt=dict(status='PASS',scope='Independent verification of exact full hosted aggregate ZIP, every executable row/portable invocation, all aggregate/log/source/output/receipt hashes and explicit replay artifacts. No proof claim inferred from a job pass.',run_id=52774538674,aggregate_job_id=job_id,artifact_id=artifact_id,artifact_sha256=A,artifact_bytes=p.stat().st_size,workspace_json_sha256=sha(w_bytes),job_checkout_commit=commit,job_checkout_tree=tree,job_checkout_parents=[base,head],actual_verified_PR_head=head,actual_verified_main=base,plan_sha256=digest,source_manifest_sha256=expected['source_tree_sha256'],source_files=len(source),checks_passed=w['passed'],checks_total=w['total'],exact_invocation_rows=len(plan),shard_counts=counts,shard_receipt_sha256=raw_hashes,shard_progress_rows=progress_count,workspace_artifact_hashes_verified=len(w['artifact_file_sha256']),declared_output_hashes_verified=output_count,aggregate_progress_sha256=sha(aggr),explicit_replay_logs_verified=len(e['logs']),explicit_replay_receipt_sha256=sha(eb),supplement_sha256=sha(sup),zip_entries=len(names),source_clean=True)
 (R/'aggregate_verification.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2))

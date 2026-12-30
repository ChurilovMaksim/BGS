from pathlib import Path
import hashlib,tarfile,json,subprocess
T=Path(__file__).resolve().parent;W=T.parent
s=lambda b:hashlib.sha256(b).hexdigest();k='signed_giant62/RadicalNegativeOutsideFinite.lean';x=(W/k).read_bytes()
with tarfile.open(W/'pipeline-2548/originals-2553-2556.tar.gz') as t:old=t.extractfile(k).read()
assert old.count(b'(hu:')==1 and old.replace(b'(hu:',b'(_hu:')==x
m=W/'signed_giant62/radical-negative-outside-evidence.sha256';assert s(m.read_bytes())=='b62cef4126dc603d057a0df8bb5a56ea48301f47b9aba14064bc5b5fb6fedbc6';a={k:h for h,k in (l.split() for l in m.read_text().splitlines())};assert all(s((m.parent/k).read_bytes())==h for k,h in a.items())
z=subprocess.run([str(W/'toolchain/lean-4.33.1-linux/bin/lean'),'-DwarningAsError=true','-j1',str(W/k)],capture_output=True,check=True)
assert not z.stderr and b'sorryAx' not in z.stdout and b'warning:' not in z.stdout and s(z.stdout)==a['RadicalNegativeOutsideFinite.log']
db=json.load(open(T/'verified_inputs.json'));row=db['2555'];row.update({'signed_giant62/'+k:h for k,h in a.items()});row['signed_giant62/'+m.name]=s(m.read_bytes());(T/'maintained-verified-inputs.json').write_text(json.dumps(db,indent=2,sort_keys=True)+'\n')
v={'claim':2555,'scope':'Same mathematical proof/author numeric/independent reviews; only one Lean unused binder hu to _hu changed. Warning failure in original preserved.','old_lean_sha256':s(old),'new_lean_sha256':s(x),'new_manifest_sha256':s(m.read_bytes()),'actual_strict_lean_stdout_sha256':s(z.stdout),'pn':len(z.stdout.splitlines()),'telemetry':'-DwarningAsError=true -j1','exit':z.returncode};(T/'2555_strict_successor_replay.json').write_text(json.dumps(v,indent=2)+'\n');print(v)

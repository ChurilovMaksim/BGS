import json, hashlib, subprocess, re, time
from pathlib import Path
ROOT=Path('/tmp/bgs-audit-integrate')
BASE=Path('/workspace/shared/bgs-editor-root-disclosures-cycle14-pass2')
BASE.mkdir(exist_ok=True)
LEAN='/workspace/shared/bgs-lean-toolchain-4331/lean-4.33.1-linux/bin/lean'
rows=json.loads(Path('/tmp/bgs-lean-census-cycle14/disclosure-candidates.json').read_text())
result=[]
t0=time.monotonic()
for rel,link_count,n,ns,claims,names in rows:
 if time.monotonic()-t0>155:break
 p=ROOT/rel
 old=p.read_bytes()
 if not old.endswith(b'\n'):raise RuntimeError('missing final newline '+rel)
 suffix=('\n-- Named axiom disclosures for the existing finite proofs; no proposition changes.\n'
         'set_option pp.fullNames true\n'+'\n'.join('#print axioms '+ns+'.'+name for name in names)+'\n').encode()
 out=BASE/Path(rel).name;out.write_bytes(old+suffix)
 log=BASE/(out.stem+'.log')
 try:
  r=subprocess.run([LEAN,'-M','1500','-j','1',str(out)],capture_output=True,timeout=25)
  code=r.returncode; content=r.stdout+r.stderr
 except subprocess.TimeoutExpired as e:
  code=124;content=(e.stdout or b'')+(e.stderr or b'')
 log.write_bytes(content)
 # This validates all printed names and ordinary axioms; no upgrades to source claims.
 parsed={}
 for m in re.finditer(r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",content.decode(errors='replace'),re.S):
  parsed[m[1]]=[] if m[2] is None else [x.strip() for x in m[2].split(',')]
 wanted={ns+'.'+n for n in names}
 ok=code==0 and set(parsed)==wanted and all(set(x)<={'propext','Classical.choice','Quot.sound'} for x in parsed.values())
 report={'path':rel,'claim_file_links':claims,'old_sha256':hashlib.sha256(old).hexdigest(),
         'candidate_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'original_prefix_exact':out.read_bytes().startswith(old),
         'log_sha256':hashlib.sha256(content).hexdigest(),'exit':code,'verified':ok,'prints':parsed,'expected_names':sorted(wanted)}
 result.append(report)
 (BASE/'receipt.json').write_text(json.dumps({'scope':'exact existing source bytes as prefix; only axiom disclosure commands added; proof bodies and propositions unchanged','rows':result},indent=2)+'\n')
 print('PASS' if ok else 'NOT_INTEGRATE',rel,len(names),code,'elapsed',round(time.monotonic()-t0,1),flush=True)

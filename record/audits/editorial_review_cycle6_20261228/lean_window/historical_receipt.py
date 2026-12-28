"""Exact #602 declaration evidence for TRACE307 and selected historical dependencies."""
import argparse,hashlib,gzip,json,re,subprocess
from pathlib import Path
OUT=Path(__file__).parent
LOCAL_BASE='5c0c76d42f563e32f05784f3ae1c9e4cdb0a881f'
PUBLIC_BASE='dff7d777ea67dccc2321a131e4eda2824e0898d9'
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[4])
parser.add_argument('--base',default=PUBLIC_BASE,help='Exact public commit, or equivalent local tree')
parser.add_argument('--check',action='store_true')
args=parser.parse_args();R=args.root;BASE=args.base
A=R/'record/audits/editorial_review_cycle3_20261228/lean_ci_source_receipt_602'
r=json.load(open(A/'receipt.json')); log=gzip.decompress((A/'github_lean_job.log.gz').read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*a): return subprocess.check_output(['git','-C',str(R),*a])
def get(p,h):return git('show',h+':'+p)
def need(ok,msg):
 if not ok:raise ValueError(msg)
need(sha(log)==r['log_utf8_sha256'],'log SHA')
need(git('rev-parse',BASE+'^{tree}').decode().strip()=='3403cb003468684789ede4a7957fc35e0f9de41d','current base tree')
need(git('rev-parse',r['head']+'^{tree}').decode().strip()==r['tree'],'historical head tree')
lines=log.decode().splitlines()
need(any(f"Build completed successfully ({r['lake_jobs']} jobs)." in l for l in lines),'job status')
rows={c['id']:c for c in json.loads(get('record/claims.json',BASE))['claims']}
def mapping(cid,path,names,scope):
 p='formalization/Bgs/'+path+'.lean'; b=get(p,BASE); hs=sha(b)
 need(hs==r['module_sha256'][p] and hs==sha(get(p,r['head'])),'source mismatch '+p)
 mod=p.removeprefix('formalization/').removesuffix('.lean').replace('/','.')
 builds=[(i,l) for i,l in enumerate(lines,1) if re.search(r'\bBuilt '+re.escape(mod)+r'(?:\s|$)',l)]
 need(builds,'module not built '+mod)
 entries=[];t=b.decode()
 for n in names:
  name=n.rsplit('.',1)[-1]
  dm=re.search(r'^theorem '+re.escape(name)+r'(?=\s|\()',t,re.M); need(dm,'unknown theorem '+n)
  ns=re.findall(r'^namespace (\S+)',t[:dm.start()],re.M)[-1];need(ns+'.'+name==n,'namespace mismatch '+n)
  end=t.find(':= by',dm.end())
  if end<0:end=t.find(':=',dm.end())
  disclosures=[(i,l) for i,l in enumerate(lines,1) if f"'{n}'" in l and f'{p.removeprefix("formalization/")}:' in l]
  need(disclosures and all('depends on axioms:' in l or 'does not depend on any axioms' in l for _,l in disclosures),'missing exact individual axiom disclosure '+n)
  entries.append(dict(declaration=n,source_line=t[:dm.start()].count('\n')+1,statement=t[dm.start():end].strip(),axiom_log=disclosures))
 source=rows[cid]['source']
 return dict(claim_id=cid,claim_file_link=p in rows[cid]['formalization'],primary_source=source,source_sha256=sha(get(source,BASE)),lean_source=p,lean_sha256=hs,module_build=builds,scope=scope,declarations=entries)
M=[
mapping('BGS-TRACE-307','Trace307ScalarStability',['Bgs.Trace307ScalarStability.'+n for n in ('quotient_error','quotient_disk','product_disk','cube_disk','pair_minus_product_disk','residual_slack','aggregate_slack')],'Robust §2 quotient/disk and final scalar inequalities; not entire historical or fresh 1560-row chain certificate.'),
mapping('BGS-TRACE-307','LineN15Arith',['Bgs.LineN15.'+n for n in ('epsc_bound','kapd_bound','kap_slack','dint_round')],'Exact rational derived roundoff constants under standing CA-fp model and final arithmetic; not independent libm or raw input revalidation.'),
mapping('BGS-TRACE-309','LineN11Arith',['Bgs.LineN11.'+n for n in ('Lam_re','Lam_im','ReL_lo','chunk_le','bound1289','bound5000')],'Exact arithmetic on gas parameter and rational powers; full isotropic coding bijection and cluster expansion not derived by these finite inequalities.'),
mapping('BGS-TRACE-311','LineN12Arith',['Bgs.LineN12.'+n for n in ('cond_bracket','cell_add','quad_edge','n_types')],'Arithmetic of adapted norm inputs and classified row counts (1550 = 1350+200, excludes 10 singles, so consistent with 1560 actual original rows). Not a matrix-norm proof.'),
mapping('BGS-TRACE-311','LineN13Arith',['Bgs.LineN13.'+n for n in ('quad_edge','cond13','rateD')],'Rational numerical margins for adapted norm/step bound. Lyapunov matrix and interval operator enclosures remain separate.'),
mapping('BGS-TRACE-335','LineN21Arith',['Bgs.LineN21.'+n for n in ('tau_lt','den_tau_pos','RA_up','ST_up','PertST','Rem_up')],'Exact scalar margins for stronger true-functional conversion. No full vector/projection operator estimate; the independent fresh N21 audit recertifies them separately from missing old H2 directions.'),
mapping('BGS-TRACE-326','LineN21Arith',['Bgs.LineN21.'+n for n in ('delta_true_sum','budget','kp_budget_200_fails')],'Exact aggregate arithmetic with explicit supplied component bounds; not all-chain verification. Independent fresh N21 upper is below cap; no need for historical old H2 coordinates.')
]
out=dict(schema='bgs-trace307-historical-constituents-v1',base=LOCAL_BASE,public_base=PUBLIC_BASE,base_tree='3403cb003468684789ede4a7957fc35e0f9de41d',head=r['head'],tested_merge=r['tested_merge'],tree=r['tree'],log_sha256=sha(log),scope='exact historical #602 compiled source & matched individual disclosure only, no new compiler run',direct_dependencies=rows['BGS-TRACE-307']['dependencies'],direct_consumers=[c['id'] for c in rows.values() if 'BGS-TRACE-307' in c.get('dependencies',[])],mappings=M)
artifact=OUT/'historical_receipt.json'
if args.check:
 need(json.loads(artifact.read_text())==json.loads(json.dumps(out,ensure_ascii=False)),'historical receipt changed')
else:
 artifact.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('PASS',len(M),'module/claim rows;',sum(len(m['declarations']) for m in M),'names;',sum(bool(d['axiom_log']) for m in M for d in m['declarations']),'individual prints')

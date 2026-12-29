#!/usr/bin/env python3
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import hashlib,json,subprocess,argparse
from cycle35_input import ck,gauge,pi_lo
from prefix_rational import row,H
R=Path(__file__).resolve().parent;O=R.parent/'outputs'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(s):return json.loads((O/s).read_text())
parser=argparse.ArgumentParser();parser.add_argument('--repo',type=Path,required=True);a=parser.parse_args();repo=a.repo.resolve()
manifest=json.loads((R/'source-scope-hashes.json').read_text());base=manifest['historical_baseline']
ck(subprocess.check_output(['git','-C',str(repo),'show','-s','--format=%T',base]).decode().strip()==manifest['historical_tree'],'historical baseline tree')
for f,d in manifest['historical_sources'].items():
 ck(hashlib.sha256(subprocess.check_output(['git','-C',str(repo),'show',base+':'+f])).hexdigest()==d,'historical source mismatch '+f)
for f,d in manifest['new_proof_source'].items():ck((repo/f).is_file() and sha(repo/f)==d,'new proof source mismatch '+f)

# Mandatory provenance: original cycle35 and cycle36, and cycle37 raw archive.
for p,d,fname in [
 ('record/audits/editorial_review_cycle35_20261228/native_finite','d2c74d3d724785361a33ec578e6fe1f20d853fa40786e7cb0bf943190542c18a','agent-SHA256SUMS'),
 ('record/audits/editorial_review_cycle36_20261228/native_balanced','9856a833949dfe34186b3c82413009f1f505c867043a06b027591c10f149d76e','agent-SHA256SUMS'),
 ('record/audits/editorial_review_cycle37_20261229/native_raw','ae43e69a9673fb1ea2ad96b5439d59984b0a5415d74ad34271f6e34aa27eaef4','SHA256SUMS')]:
 p=repo/p;ck((p/fname).is_file(),'required archived manifest missing '+str(p));ck(sha(p/fname)==d,'archive seal mismatch')
 for line in (p/fname).read_text().splitlines():
  h,name=line.split(None,1);f=p/name.strip();ck(f.is_file() and sha(f)==h,'archive member mismatch '+str(f))
 p37=p
ck((R/'cycle35_input.py').read_bytes()==(p37/'cycle35_input.py').read_bytes(),'exact rational input');ck((R/'arb_input.py').read_bytes()==(p37/'arb_input.py').read_bytes(),'exact Arb input')
for x,y in [('prefix-rational.json','prefix-rational_O.json'),('prefix-arb256.json','prefix-arb384_O.json')]:ck((O/x).read_bytes()==(O/y).read_bytes(),'normal/-O mismatch')
r=read('prefix-rational.json');s=read('prefix-arb256.json')
for x,y in zip(r['levels'],s['levels'],strict=True):
 ck(x['n']==y['n'] and x['bare_e12'][0]<=y['bare_e12'][0] and x['bare_e12'][1]>=y['bare_e12'][1],'bare interval')
 for key in ('linear_ceil_e12','remainder_ceil_e12','complete_upper_ceil_e12'):ck(x[key]==y[key],'independent cap '+key)
 for key in ('all_layer_lower_floor_e12','best_lower_floor_e12'):ck(0<=y[key]-x[key]<=1,'directed lower agreement '+key)
 for u,v in zip(x['layers'],y['layers'],strict=True):ck(u['j']==v['j'] and u['positive_count']==v['positive_count'] and 0<=v['lower_floor_e12']-u['lower_floor_e12']<=1,'layer match')
# Exact independent occupancy tests on ordinary nested clock components;
# no simulation of the actual U and no inferred large-N limit.
rng=Random(381848);cnt=0;weighted=0;tail=0
for n in (1,2,3):
 N=41**n;T=5*41**(n-1);b=8*n+1;rho=Q(N,T)
 d=[int(k==0)+8*sum(k%(41**j)==0 for j in range(n)) for k in range(T)]
 # Construct independently by explicitly painting the 8 copies of each shorter clock.
 dd=[0]*T;dd[0]=1
 for j in range(n):
  for k in range(0,T,41**j):dd[k]+=8
 ck(dd==d and sum(d)==N and max(d)==b,'nested occupancy')
 p=[0]
 for t in d+d:p.append(p[-1]+t)
 tests=((a,k) for a in range(T) for k in range(T+1)) if n<=2 else ((rng.randrange(T),rng.randrange(T+1)) for _ in range(5000))
 for a,k in tests:ck(p[a+k]-p[a]<=rho*k+b,'half-open arc occupancy');cnt+=1
 for _ in range(100):
  a=rng.randrange(T);j=rng.randrange(1,min(T,100)+1)
  for c in (Q(0),Q(1,4),Q(2,5)):
   f=[1/(Q(k)-c) for k in range(1,j+1)]; exact=sum(d[(a+k)%T]*f[k] for k in range(j));ck(exact<=rho*sum(f)+b*f[0],'partial summation control');weighted+=1
  z=Q(rng.randrange(0,T*4+1),4);j0=int(z+1)+1;end=(T-1)//2
  if j0<=end:
   j=min(80,end-j0+1);f=[1/(Q(k)-z) for k in range(j0,j0+j)];exact=sum(d[(a+k)%T]*v for k,v in zip(range(j0,j0+j),f));ck(exact<=(rho*sum(Q(1,k) for k in range(1,j+1))+b),'shifted tail');tail+=1
# Strict row actual dimensions incl exact sample second-derivative bound.
for n in (30,31,32):
 N=41**n;m=(N-1)//4;ck(Q(m*(m+1),2*N*N)<Q('.032'),'exact derivative height');row(n)
def bad(fn,needle):
 try:fn()
 except ArithmeticError as e:ck(needle in str(e),'unexpected negative guard');return needle
 raise ArithmeticError('negative control accepted')
neg=[bad(lambda:gauge(32,tau=Q(1,10**79)),'literal pin'),bad(lambda:gauge(32,L=10**40),'gauge regime'),bad(lambda:gauge(33,L=10**24,ratio=16),'gauge regime')]
print(json.dumps({'negative_controls':neg,'all_archive_members_verified':True,'exact_occupancy_controls':cnt,'weighted_partial_summation_controls':weighted,'shifted_tail_controls':tail,'independent_endpoint_caps_match':True,'lower_arb_tighter_by_at_most_1e-12':True,'normal_optimized_identical':True},sort_keys=True,indent=2))

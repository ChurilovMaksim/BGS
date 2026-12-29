#!/usr/bin/env python3
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import argparse,hashlib,json,subprocess,sys
from cycle35_input import ck,gauge
from mixed_rational import PARAM
R=Path(__file__).resolve().parent;O=R.parent/'outputs'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);repo=p.parse_args().repo.resolve()
M=json.loads((R/'source-scope-hashes.json').read_text());base=M['historical_baseline']
ck(subprocess.check_output(['git','-C',str(repo),'show','-s','--format=%T',base]).decode().strip()==M['historical_tree'],'historical baseline tree')
for f,d in M['historical_sources'].items():ck(hashlib.sha256(subprocess.check_output(['git','-C',str(repo),'show',base+':'+f])).hexdigest()==d,'historical source mismatch '+f)
for f,d in M['new_proof_sources'].items():ck((repo/f).is_file() and sha(repo/f)==d,'new proof source mismatch '+f)
paths=[('record/audits/editorial_review_cycle35_20261228/native_finite','d2c74d3d724785361a33ec578e6fe1f20d853fa40786e7cb0bf943190542c18a','agent-SHA256SUMS'),('record/audits/editorial_review_cycle36_20261228/native_balanced','9856a833949dfe34186b3c82413009f1f505c867043a06b027591c10f149d76e','agent-SHA256SUMS'),('record/audits/editorial_review_cycle37_20261229/native_raw','ae43e69a9673fb1ea2ad96b5439d59984b0a5415d74ad34271f6e34aa27eaef4','SHA256SUMS'),('record/audits/editorial_review_cycle38_20261229/native_prefix','269d3fe23892de95ad0ed3fdf284d7de3967dec77dadcf79caa2eac68ef36022','SHA256SUMS'),('record/audits/editorial_review_cycle39_20261229/native_raw_upper','e7f945ec7432ef85e293dc44d785bdb8e8405e56aa865f0840fc9771659be928','SHA256SUMS')]
for p,d,fn in paths:
 p=repo/p;ck((p/fn).is_file(),'required predecessor missing '+str(p));ck(sha(p/fn)==d,'archive seal mismatch')
 for line in (p/fn).read_text().splitlines():
  h,f=line.split(None,1);f=p/f.strip();ck(f.is_file() and sha(f)==h,'archive member mismatch '+str(f))
 if 'cycle37_' in str(p):raw=p
 if 'cycle39_' in str(p):upper=p
for f in ('cycle35_input.py','arb_input.py','raw_taylor.py'):ck((R/f).read_bytes()==(raw/f).read_bytes()==(upper/'upper'/f).read_bytes(),'immutable predecessor input '+f)
for f in ('mixed-rational_O.json','mixed-arb256.json','mixed-arb384_O.json'):ck((O/f).read_bytes()==(O/'mixed-rational.json').read_bytes(),'complete independent current output mismatch '+f)
# Fresh rerun of prior rational upper at both optimization modes; hashes already bind its independent Arb output.
for mode in ([],['-O']):
 p=subprocess.run([sys.executable]+mode+[str(upper/'upper/upper_rational.py')],capture_output=True,check=True);ck(p.stdout==(upper/'outputs/upper-rational.json').read_bytes(),'prior rational upper replay')
for mode,bits,filename in [([],256,'upper-arb256.json'),(['-O'],384,'upper-arb384_O.json')]:
 p=subprocess.run([sys.executable]+mode+[str(upper/'upper/upper_arb.py'),'--bits',str(bits)],capture_output=True,check=True);ck(p.stdout==(upper/'outputs'/filename).read_bytes(),'prior directed Arb upper replay')
old=json.loads((raw/'outputs/raw.json').read_text());v39=json.loads((upper/'outputs/upper-rational.json').read_text());new=json.loads((O/'mixed-rational.json').read_text())
for a,b,c in zip(old['levels'],v39['levels'],new['levels'],strict=True):ck(a['n']==b['n']==c['n'] and a['best_lower_floor_e12']<c['upper_e12']<b['complete_upper_ceil_e12']<a['complete_upper_ceil_e12'],'strict nested raw upper; lower unchanged')
# Exact adversarial signed-pair tests with quartic phase roots, no transcendental rounding.
# x values are quarter-turns; actual phase lifts may include arbitrary many full turns.
rng=Random(401013);cos=(1,0,-1,0);sin=(0,1,0,-1);cases=0;pairs=0;negatives=0;lift=0
for N in (41,97):
 weights=[(m,max(Q(0),4-16*abs(Q(m,N)-Q(3,2)))**2) for m in range(5*N//4+1,7*N//4+1)]
 K=[sum(w*cos[(m*q)%4] for m,w in weights)/N for q in range(4)]
 dK=[-sum(m*w*sin[(m*q)%4] for m,w in weights)/N**2 for q in range(4)]
 ck(dK[0]==0 and max(K)==K[0] and K[2]<K[0],'exact same-center strict sign witness')
 # Entire equal-bare-center array: dropping signed nonpositive pairs is correct only for upper.
 bare=[0]*N;dynamic=[0]*(N//2)+[2]*(N-N//2);actual=sum(K[(dynamic[a]-dynamic[b])%4] for a in range(N) for b in range(N))/N;baseline=N*K[0]
 ck(actual<baseline and all(dK[0]==0 for _ in range(N)),'equal-center-only absolute/lower countercontrol');negatives+=1
 for _ in range(12):
  basep=[rng.randrange(4) for _ in range(N)];u=[rng.randrange(-12,13)+4*rng.randrange(-100,101) for _ in range(N)];v=[rng.randrange(-8,9) for _ in range(N)];x=[a+b for a,b in zip(u,v)]
  fin=[(a+d)%4 for a,d in zip(basep,x)];rawval=sum(w*(sum(cos[(m*q)%4] for q in fin)**2+sum(sin[(m*q)%4] for q in fin)**2)/N**2 for m,w in weights)
  pairval=sum(K[(fin[a]-fin[b])%4] for a in range(N) for b in range(N))/N;ck(rawval==pairval,'complete all-pair normalization')
  # Coefficients of pi/2 in first-order expansion of real paired statistic.
  linear=sum(dK[(basep[a]-basep[b])%4]*(x[a]-x[b]) for a in range(N) for b in range(N))
  split=2*sum(x[a]*sum(dK[(basep[a]-q)%4] for q in basep) for a in range(N));lin_u=2*sum(u[a]*sum(dK[(basep[a]-q)%4] for q in basep) for a in range(N));lin_v=2*sum(v[a]*sum(dK[(basep[a]-q)%4] for q in basep) for a in range(N));ck(linear==split==lin_u+lin_v,'real derivative factor, separate dynamic/static')
  signed_equal=sum(K[(fin[a]-fin[b])%4]-K[0] for a in range(N) for b in range(N) if basep[a]==basep[b]);ck(signed_equal<=0,'same-center upper sign under arbitrary lifts')
  for a in range(N):
   for b in range(a+1,N):
    c=a if abs(x[a])>=abs(x[b]) else b;ck(abs(x[a]-x[b])<=2*abs(x[c]),'charged endpoint increment');pairs+=1
    if basep[a]==basep[b]:ck(K[(fin[a]-fin[b])%4]-K[0]<=0,'equal-center one-sided exact');lift+=1
  cases+=1
# Independent scalar mixed majorant on crossover grids with exact equality and far-tail controls.
count=0;equals=0
for a,b,q in [*PARAM.values(),(1,1,Q(101,100)),(3,7,Q(3,2)),(4,11,Q(2))]:
 C=2*b;D=4*a;c=Q(C,D);alpha=C*q;beta=Q(a)*q*q/(q-1)
 for i in range(61):
  for j in range(61):
   s=c*Q(i,30);t=c*Q(j,30);phi=min(D*(s+t)**2,C*(s+t));ck(phi<=alpha*s+beta*t*t,'mixed rational grid');count+=1
 t=2*(q-1)*c/q;s=c-t;ck(s>=0 and min(D*(s+t)**2,C*(s+t))==alpha*s+beta*t*t,'optimal mixed coefficient equality');equals+=1
 for z in (Q(10**6),Q(10**12)):
  ck(C*(z+c)<=alpha*z+beta*c*c,'arbitrary rare displacement');count+=1
# Verify signed uniform clock derivative cancellation and residual geometry independently.
occ=0;weighted=0;uniform=0
for n in (1,2,3):
 N=41**n;T=5*41**(n-1);rho=Q(1,5);B=8*n+1-8;J=(T-1)//2;ds=[0]*T;ds[0]=1
 for j in range(1,n):
  for k in range(0,T,41**j):ds[k]+=8
 ck(sum(ds)==N-8*T,'residual exact mass');p=[0]
 for x in ds*3:p.append(p[-1]+x)
 for a,k in (((a,k)for a in range(T)for k in range(J+1)) if n<=2 else ((rng.randrange(T),rng.randrange(J+1))for _ in range(5000))):
  a+=T;ck(p[a+k+1]-p[a-k]-ds[a%T]<=2*rho*k+B,'residual symmetric occupancy');occ+=1
 for _ in range(80):
  a=rng.randrange(T);j=rng.randrange(1,min(80,J)+1);f=[1/Q(k*k)for k in range(1,j+1)];ck(sum((ds[(a+k)%T]+ds[(a-k)%T])*t for k,t in zip(range(1,j+1),f))<=2*rho*sum(f)+B*f[0],'residual weighted row');weighted+=1
 # Exact antisymmetric rational test kernel, cancellation over each cyclic translate.
 odd=[0]+[j*j+17*j for j in range(1,J+1)]+[-(j*j+17*j)for j in range(J,0,-1)]
 for a in (range(T) if n<=2 else (rng.randrange(T)for _ in range(100))):
  ck(sum(odd[(a-j)%T]for j in range(T))==0,'uniform longest-clock odd derivative cancellation');uniform+=1
# Strict altered literal/gauge negative controls.
def bad(fn,needle):
 try:fn()
 except ArithmeticError as e:ck(needle in str(e),'wrong negative guard');return needle
 raise ArithmeticError('negative unexpectedly accepted')
neg=[bad(lambda:gauge(32,tau=Q(1,10**79)),'literal pin'),bad(lambda:gauge(33,L=10**24,ratio=16),'gauge regime'),bad(lambda:gauge(32,L=10**40),'gauge regime')]
print(json.dumps({'prior_cycle39_rational_replayed_normal_and_O':True,'prior_cycle39_arb256_384_replayed_normal_and_O':True,'archive_members_verified':True,'independent_current_outputs_byte_identical':True,'quartic_phase_cases':cases,'charged_pair_controls':pairs,'same_center_lift_controls':lift,'strict_equal_center_absolute_lower_negative':negatives,'mixed_scalar_controls':count,'mixed_exact_equality_controls':equals,'residual_symmetric_occupancy_controls':occ,'residual_weighted_controls':weighted,'uniform_longest_cancellation_controls':uniform,'negative_controls':neg},sort_keys=True,indent=2))

"""Independent exact finite mechanisms for e10b5027/64a61c97. No asymptotic native finite simulation is claimed."""
from pathlib import Path
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from math import comb
import numpy as np, hashlib, json
p=Path(__file__).resolve().parent.parent.parent
s=p/'neumann_20270101/native_noncommon/hard'; main=p/'relay-audit/source727/mathematics/fixed-map'
C=Counter()
def ck(k,x,n=1):
 if not x: raise ValueError(k)
 C[k]+=n
for fn,h in {'native_phase_uniform_three_leg_hardening_and_explicit_macro_columns.md':'e10b502769beecec428a3135ba3d1e9934bec9031fc9d706b1c269f697fc6a71','native_once_counted_signed_majority_all_offsets_below_pressure.md':'64a61c97996a96da5e07881ac2106b51ab20b5fafb9a435bf0fce09acb1356aa'}.items():
 ck('source_pins',hashlib.sha256((s/fn).read_bytes()).hexdigest()==h)
for fn,h in {'native_lossless_collision_approximate_entanglement_breaking_log_time.md':'89933e61a487352657e758b1f3bc48d41965a952','native_lossless_collision_uniform_traceless_gap_endpoint_mixing.md':'75f87da273a96e6a6088410ac8fe1a2f7688f14b','native_unbalanced_bipartite_collision_channels_and_shift_overlap.md':'ecf79f3fe1aaf77330a202085242c32548cf1060','native_uniform_moving_aperture_chronological_nuclear_decay.md':'ab4e2525a7f2200d758acafd38f36dbeaaff2eb6','native_global_primitive_selftrack_coverage_obstruction.md':'9bc601c731c93aa37e2daac5cc75d45902d6bb11'}.items():
 b=(main/fn).read_bytes();ck('dependency_git_pins',hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
# Exact ring Z[i]: all these integer numerators are small enough for exact complex128 (+ and * only).
E=np.eye(2,dtype=complex);H=np.array([[1,1],[1,-1]],dtype=complex);P=(np.diag([1,0]),np.diag([0,1]));T=lambda *xs:np.kron(np.kron(xs[0],xs[1]),xs[2]); Z0=np.zeros((8,8),dtype=complex)
S4=np.eye(4,dtype=complex).reshape(2,2,2,2).transpose(1,0,2,3).reshape(4,4);SW=np.kron(E,S4)
def dig(seed,side,t):return np.diag([1j**((t*t+seed+side*t)%4),1j**((2*seed+side*t*t+t+side)%4)])
def step(seed,side,t,a,two=False):
 D=dig(seed,side,t)
 return P[a]@H@(D@D if two else D)
def word(seed,side,w,two=False):
 M=E
 for t,a in enumerate(w):M=step(seed,side,t,a,two)@M
 return M
def fro2(M):return int(np.vdot(M,M).real)
for n in range(2,7):
 words=list(product(range(2),repeat=n));rows=list(product(range(2),repeat=2))
 for seed in range(8):
  ks=[[word(seed,j,w) for w in words] for j in range(3)]
  for j in range(3):
   V=np.stack([a.reshape(-1) for a in ks[j]],axis=1); G=V@V.conj().T
   ck('chronological_completed_choi_exact',np.array_equal(G,2**(n-1)*np.eye(4)))
  W=np.eye(8,dtype=complex)
  for t in range(n):
   # One digit on X per date, not one digit per incident edge.
   g=sum((T((P[l]@P[r])@H@dig(seed,0,t),step(seed,1,t,l).conj(),step(seed,2,t,r).conj()) for l,r in rows),Z0.copy())
   W=g@W
  Wrep=sum((T(ks[0][i],ks[1][i].conj(),ks[2][i].conj()) for i,_ in enumerate(words)),Z0.copy())
  ck('edgewise_product_vs_full_word_exact',np.array_equal(W,Wrep));ck('rank_reshuffle_sharp_dimension_bound',fro2(W)<=4*2**(3*(n-1)))
  Wwrong=sum((T(word(seed,0,w,True),ks[1][i].conj(),ks[2][i].conj()) for i,w in enumerate(words)),Z0.copy())
  C['double_digit_negative']+=int(not np.array_equal(W,Wwrong))
  # Three unrelated free digit strips; pair the two target strips only once.
  fx=H@dig(seed,2,n)@H;fy=dig(seed,1,n+1)@H;fz=H@dig(seed,0,n+2)@H
  a=np.trace(T(fx,fy.conj(),fz.conj())@W@SW)
  b=sum(np.trace(fx@X)*np.conj(np.trace(fz@Y2@fy@Y1)) for X,Y1,Y2 in zip(*ks))
  bad=sum(np.trace(fx@X)*np.conj(np.trace(fy@Y1)*np.trace(fz@Y2)) for X,Y1,Y2 in zip(*ks))
  ck('one_original_target_trace_chronology',a==b);C['independent_target_negative']+=int(a!=bad)
  for z in range(n+1):
   # Signed alignment hardening with Richardson; exact scalar P, no false p^H replacement.
   aff=Q(99,101)**(z+1)
   for high in range(1,7):
    R=sum((-1)**(j+1)*comb(high,j)*aff**j for j in range(1,high+1))
    ck('richardson_nonnegative_exact_remainder',1-R==(1-aff)**high>=0)
# Finite strict-majority common windows; all starts, all allowed long lengths (longer than minimal need not be separate).
def best(bits):
 if all(bits):return len(bits)
 v=maxv=0
 for b in bits+bits:
  v=(v+1 if b else 0);maxv=max(v,maxv)
 return maxv
for m in range(3,62):
 for l in range(m//2+1,m):
  h=2*l-m;c=h//10
  for a in range(m):
   inter=[i<l and (i-a)%m<l for i in range(m)]
   ck('majority_shared_arc',2*best(inter)>=h)
   trim=[c<=i<l-c and c<=(i-a)%m<l-c for i in range(m)]
   ck('two_interior_exponential_collars',best(trim)>=max(0,(h+1)//2-2*c))
   for t in range(1,min(4,l)+1):
    if a<=t and t<m//2:
     ck('close_start_near_full_majority_overlap',best(inter)>=l-t)
for m in range(4,82,2):
 l=m//2;ck('critical_half_disjoint_negative',not any(i<l and (i-l)%m<l for i in range(m)))
# Categorical Boolean differences reconstruct any complete arbitrary list at bounded multiplicity, not every list truncates at K.
for m in range(1,9):
 allv=list(product(range(3),repeat=m));Hfun={v:(0 if not any(v) else (sum((j+3)**2*(c+sum(v))**4 for j,c in enumerate(v))%109)-56) for v in allv}
 def subv(v):
  S=[j for j,c in enumerate(v) if c]
  for choices in product((0,1),repeat=len(S)):
   w=list(v)
   for j,e in zip(S,choices):
    if not e:w[j]=0
   yield tuple(w),len(S)-sum(choices)
 coeff={v:sum((-1)**dc*Hfun[w] for w,dc in subv(v)) for v in allv};K=min(3,m)
 for v in allv:
  ok=sum(coeff[w] for w,dc in subv(v));cut=sum(coeff[w] for w,dc in subv(v) if sum(bool(c) for c in w)<=K)
  ck('categorical_complete_reconstruction',ok==Hfun[v]);ck('only_high_multiplicity_remainder',cut==ok or sum(bool(c) for c in v)>K)
  C['truncating_all_offsets_without_envelope_negative']+=int(cut!=ok)
# Integer adjugate replay of real target-template construction for genuine inverse-cat roots, gluing a homoclinic defect to a d-periodic point.
I=(1,0,0,1);L=(3,-4,-2,3)
def mul(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def act(A,x):return (A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def red(x):return tuple(t%1 for t in x)
def cen(x):return tuple((t+Q(1,2))%1-Q(1,2) for t in x)
M=[I]
for j in range(70):M.append(mul(M[-1],L))
def root(k,u):
 A,B,C,D=M[k];A-=1;D-=1;det=A*D-B*C
 return (Q(D*u[0]-B*u[1],det),Q(A*u[1]-C*u[0],det))
def tr(k,v):return act(M[k],v)
for m in (12,18,24,30,36,48,60):
 for d in range(1,9):
  if m%d:continue
  for k in ((1,0),(0,1),(3,-1),(1,4)):
   z0=red(root(d,k));res=red(root(m,(k[1]+1,2*k[0]+1))); y=red(add(z0,res))
   ck('true_original_group_and_template',red(tr(m,y))==y and red(tr(d,z0))==z0)
   for t in range(m):
    w=red(tr(t,y));a=cen(sub(tr(d,w),w));z=red(sub(w,root(d,a)))
    ck('affine_template_in_exact_Gd',red(tr(d,z))==z)
    pert=cen(tr(t,res)); pert2=cen(tr(t+d,res));zknown=red(tr(t,z0))
    if max(map(abs,pert+pert2))<Q(1,20) and sub(tr(d,pert),pert)==a:
     ck('exact_interior_template_recovery',z==zknown)
# Explicit rational margin, no use of floating log for instability tests.
for n in range(1,301):
 r=Q(1,2)+Q(n,600);b=12*n+1
 for s1 in (1,b-1,b,b+1,19*b-1,61*b+3):
  ck('one_body_block_rate_room',Q(2,5)*n*(s1//b)>=Q(s1,100)-Q(2,5)*n)
 ck('positive_envelope_below_column',Q(3,2*10**8)+Q(6,10**7)+Q(1,10**6)<r*Q(1,10**4))
ck('nontrivial_grade',Q(1,4)*Q(1001,1000)**2<Q(26,100))
ck('half_median_collars',Q(1,8)+2*Q(1,5)<1)
ck('damage_controls_present',all(C[k]>0 for k in ('double_digit_negative','independent_target_negative','truncating_all_offsets_without_envelope_negative','exact_interior_template_recovery')))
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items()))},sort_keys=True,indent=2))

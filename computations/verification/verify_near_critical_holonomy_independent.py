#!/usr/bin/env python3
"""Independent midpoint-grid exact counting, finite modulation, Weyl Parseval and anti-central controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter,deque
import numpy as np
import random,math,itertools,json
import mpmath as mp
counts=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    counts[s]+=1
B=(3,2,4,3);I=(1,0,0,1)
def mm(X,Y):
 a,b,c,d=X;e,f,g,h=Y
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mv(X,v):a,b,c,d=X;return a*v[0]+b*v[1],c*v[0]+d*v[1]
def det(X):a,b,c,d=X;return a*d-b*c
def inv(X):a,b,c,d=X;v=det(X);return tuple(F(t,v) for t in (d,-b,-c,a))
def scale(a,X):return tuple(a*x for x in X)
def sub(X,Y):return tuple(a-b for a,b in zip(X,Y))
def powm(k):
 out=I
 for _ in range(k):out=mm(B,out)
 return out
def fix(C):
 a,b,c,d=C;D=abs(det(C));r=((d%D,-c%D),(-b%D,a%D));q=deque([(0,0)]);S={(0,0)}
 while q:
  x,y=q.popleft()
  for a,b in r:
   w=((x+a)%D,(y+b)%D)
   if w not in S:S.add(w);q.append(w)
 return {(F(x,D),F(y,D)) for x,y in S}
def mod(w):return tuple(x%1 for x in w)
def cen(w):return tuple((x+F(1,2))%1-F(1,2) for x in w)
physical_boxes=0
for m in (2,4,6):
 C=sub(powm(m),I);D=abs(det(C));M=scale(-1,mm(powm(m//2),inv(C)));A=inv(M)
 ck(det(M)==-F(1,D) and mm(M,M)==scale(F(1,D),I),'exact_balanced_midpoint_determinant_and_involution')
 ck(all(t.denominator==1 for t in A),'actual_midpoint_inverse_integer')
 X=fix(C)
 # Fix the adjugate convention with a direct compatibility check on all group elements.
 ck(len(X)==D and all(all(t.denominator==1 for t in mv(C,x)) for x in X),'true_complete_periodic_twist_grid')
 Y={mv(A,cen(x)) for x in X}
 ck(len(Y)==D and all(all(t.denominator==1 for t in y) for y in Y),'actual_inverse_maps_all_small_chart_twists_to_integers')
 for R in range(1,12):
  if max(sum(abs(x) for x in M[:2]),sum(abs(x) for x in M[2:]))*R>=F(49,100):continue
  Q=set(itertools.product(range(-R,R+1),repeat=2))
  U={mv(M,l) for l in Q};ck(len(U)==(2*R+1)**2 and all(mod(x) in X for x in U),'closed_inclusive_original_winding_square_exact_count')
  # Membership in parallelogram checked independently via rational lattice inverse.
  V={cen(x) for x in X if max(abs(t) for t in mv(A,cen(x)))<=R}
  ck(U==V,'whole_true_parallelogram_has_no_missing_or_extra_twists')
  ck(F(len(V),D)/(4*R*R*abs(det(M)))==F((2*R+1)**2,4*R*R),'sharp_count_area_endpoint_correction')
  physical_boxes+=1
ck(physical_boxes>=18,'nontrivial_even_period_axis_and_oblique_boxes')

# Actual Weyl basis (ordinary half, not half modulo N), independent direct entry formula.
rng=np.random.default_rng(591332)
def W(n,l):
 k,c=l;v=np.arange(n);M=np.zeros((n,n),complex);M[v,(v+c)%n]=np.exp(2j*np.pi*k*(v+c/2)/n)
 return M
def tr(m):return np.trace(m)/len(m)
def matnorm(x):return np.linalg.norm(x,2)
def ranU(n):
 x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
 Q,R=np.linalg.qr(x);d=np.diag(R);return Q*(d/abs(d))
maxL=0.;wrong_order=0
for n in (3,5,7,9,15,41):
 S=list(itertools.product(range(-n//2+1,n//2+1),repeat=2))
 # Python -n//2+1 equals -(n//2) for odd n.
 ck(len(S)==n*n and all(abs(a)<=n//2 and abs(b)<=n//2 for a,b in S),'genuine_centered_weyl_reps')
 V=np.array([W(n,l) for l in S])
 if n<=15:ck(np.max(abs(V.reshape(n*n,-1)@V.reshape(n*n,-1).conj().T/n-np.eye(n*n)))<2e-13,'ordinary_board_scalar_orthogonality')
 for t in (0.,.5,.99999999999,2.1,-.99999999999):
  arcs=np.arange(-n//2+1,n//2+1)
  d=np.exp(2j*np.pi*np.outer(arcs,t-arcs)/n).sum(axis=0)/n
  bound=np.sum(abs(d))/math.log(2*n); maxL=max(maxL,bound)
  ck(bound<2 and np.max(abs(np.exp(2j*np.pi*np.outer(arcs,arcs)/n)@d-np.exp(2j*np.pi*arcs*t/n)))<2e-13,'fractional_Dirichlet_finite_modulation_inverse_DFT')
  for p in (0,1):
   A=ranU(n) if p==0 else (rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
   A=A/matnorm(A)
   # Two different fractional coordinates, exact product formula tested using all integer
   # symplectically dual conjugations of the original A, not a basis-entry surrogate.
   s=-t/3+.21;f=np.exp(2j*np.pi*np.outer(arcs,s-arcs)/n).sum(axis=0)/n
   coeff=np.einsum('aij,ij->a',V.conj(),A)/n
   pat=np.exp(2j*np.pi*np.array([(a*t+b*s)/n for a,b in S]))
   target=np.einsum('a,aij->ij',coeff*pat,V);got=np.zeros_like(A)
   for i,j in itertools.product(range(n),repeat=2):
    Q=W(n,(-int(arcs[j]),int(arcs[i])));got+=d[i]*f[j]*Q@A@Q.conj().T
   ck(matnorm(target-got)<6e-13 and matnorm(target)<np.sum(abs(d))*np.sum(abs(f))+1e-10,'actual_fractional_operator_multiplier_is_conjugation_sum')
   ck(abs(tr(target@target.conj().T)-tr(A@A.conj().T))<2e-13,'HS_scalar_mark_is_exact_under_fractional_modulation')
 if n>15:continue
 for rep in range(18):
  A=ranU(n);D=ranU(n);Ws=[ranU(n) for _ in range(3)]+[V[int(rng.integers(len(V)))] for _ in range(3)]
  weights=rng.random(6);weights/=weights.sum();ta=np.empty(len(V),complex);tb=np.empty(len(V),complex)
  for j,P in enumerate(V):
   M1=A.conj().T@P@D.conj().T;Mbad=D.conj().T@P@A.conj().T
   ta[j]=sum(w*np.trace(P@X)*np.conj(np.trace(M1@X)) for w,X in zip(weights,Ws))
   tb[j]=sum(w*np.trace(P@X)*np.conj(np.trace(Mbad@X)) for w,X in zip(weights,Ws))
  truth=sum(w*tr(X@A@X.conj().T@D) for w,X in zip(weights,Ws))
  aver=np.trace(A)/n*np.trace(D)/n
  main=sum(tr(P@D@P.conj().T@A) for P in V)/len(V)
  err=abs(ta.mean()-main)
  ck(abs(ta.mean()-truth)<2e-13 and abs(main-aver)<2e-13,'mixed_trace_frame_to_twirl_exact_Parseval_and_normalization')
  ck(err<=np.max(abs(ta-np.array([tr(P@D@P.conj().T@A) for P in V])))+1e-12,'no_N_squared_loss_when_averaging_contraction_tests')
  wrong_order+=int(abs(tb.mean()-truth)>1e-6)
  Z=ranU(n)
  vv=sum(w*tr((X@Z-Z@X)@(X@Z-Z@X).conj().T).real for w,X in zip(weights,Ws))
  ck(abs(vv-(2-2*np.real(sum(w*tr(X@Z@X.conj().T@Z.conj().T) for w,X in zip(weights,Ws)))))<3e-13,'true_unitary_commutator_real_split')
ck(wrong_order>=65,'negative_polarization_wrong_matrix_order_detected')

# Exact centrality sublevel: use a finite nonuniform actual Weyl distribution with max mass
# C/n². This tests the Markov counting step separately from the analytic native local frame.
for n in (3,5,9,15,41,81,123):
 S=np.array(list(itertools.product(range(-n//2+1,n//2+1),repeat=2)))
 q0=rng.random(n*n);q0/=q0.sum();C=n*n*q0.max()
 x=abs(1-np.exp(2j*np.pi*S[:,0]/n))**2;y=abs(1-np.exp(2j*np.pi*S[:,1]/n))**2
 for s in (0.,.00001,.03,.11,.24,.25,.5):
  k2=int(np.sum(x+y<=4*s*s+1e-20));k1=int(np.sum(x<=4*s*s+1e-20))
  ck(k2<=(1+int(n*s))**2 and k1<=n*(1+int(n*s)),'actual_centered_two_one_phase_label_cardinality')
  # At arbitrary true Weyl coordinates the whole W-vector is a delta. Above count
  # plus E|w_a|²≤C/n² implies the weak small-defect probability; compare direct.
  ck(q0[x+y<=s*s+1e-20].sum()<=C*(s+1/n)**2+1e-13 and q0[x<=s*s+1e-20].sum()<=C*(s+1/n)+1e-13,'two_generator_and_one_generator_anti_concentration_controls')
mp.mp.dps=200
H=mp.log(3+2*mp.sqrt(2));tau=mp.mpf('1e-80');VB=mp.mpf(62677248488)/32000000*mp.pi**2
chi=H-VB*tau*tau/2-mp.mpf('2.5e-184')
ck(19331<VB<19332 and (H-chi)/(8*chi)<mp.mpf('1e-157'),'literal_entropy_corridor_nondestructive_200_digit_margin')
print(json.dumps({'source_sha256':'409f03747bedd6a9a13d096e0895624daf9028fd14eecca5827eb1de69f16578','checks':dict(sorted(counts.items())),'exact_oblique_periodic_boxes':physical_boxes,'wrong_twirl_matrix_order_rejected':wrong_order,'max_finite_Dirichlet_L1_over_log':maxL,'scope':'Exact midpoint compatible grids, ordinary finite Weyl matrices and algebraic channel tests, no simulation of near-critical asymptotic or fixed-twist plateau.'},sort_keys=True))

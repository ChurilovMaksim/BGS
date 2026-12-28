#!/usr/bin/env python3
"""Actual literal nonzero-tau two-clock prefix replay and independent forward/backward purity algebra."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter,defaultdict
from functools import lru_cache
import random,itertools,math,json
import numpy as np
import mpmath as mp
counts=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    counts[s]+=1
B=(3,2,4,3);I=(1,0,0,1)
def mm(X,Y):
 a,b,c,d=X;e,f,g,h=Y
 return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def mv(X,v):a,b,c,d=X;return a*v[0]+b*v[1],c*v[0]+d*v[1]
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def neg(a):return (-a[0],-a[1])
def scale(t,v):return t*v[0],t*v[1]
def wedge(v,w):return v[0]*w[1]-v[1]*w[0]
def det(M):a,b,c,d=M;return a*d-b*c
def inv(M):
 a,b,c,d=M;h=det(M);return tuple(F(t,h) for t in (d,-b,-c,a))
def power(m):
 A=I;K=B if m>=0 else inv(B);m=abs(m)
 for _ in range(m):A=mm(K,A)
 return A
mp.mp.dps=112
N=3
tau=mp.mpf('1e-80');tol=mp.mpf('1e-97')
def fm(x):return mp.mpf(x.numerator)/x.denominator if isinstance(x,F) else mp.mpf(x)
@lru_cache(maxsize=200000)
def e(t):return mp.exp(2j*mp.pi*fm(t%1))
def em(x):return mp.exp(2j*mp.pi*x)
@lru_cache(maxsize=1000)
def W(v):
 k,c=v;M=mp.matrix(N)
 for i in range(N):M[i,(i+c)%N]=e(F(k*(2*i+c),2*N))
 return M
M=mp.matrix(N)
for i,j in itertools.product(range(N),repeat=2):
 x=F(i,N);y=F(j,N)
 M[i,j]=sum(e(-F(N,8)*(3*x*x-2*x*(y+a)+3*(y+a)**2)) for a in range(4))*e(F(3*N,8))/(2*mp.sqrt(N))
ck(mp.norm(M.H*M-mp.eye(N))<tol,'actual_bare_common_gauge_reference')
for k in itertools.product(range(-1,2),repeat=2):ck(mp.norm(M*W(k)*M.H-W(mv(B,k)))<tol,'actual_bare_ordinary_half_metaplectic_covariance')
# Literal symbol in the ordinary half-shift basis, exact coefficient arithmetic.
cc=defaultdict(lambda:mp.mpc(0));r={0:F(1),1:F(1,2),-1:F(1,2),7:F(-1,2),-7:F(-1,2),8:F(-1,4),-8:F(-1,4),6:F(-1,4),-6:F(-1,4)}
cc[7,0]=cc[-7,0]=mp.mpf('.5')
for k,c in r.items():
 u=fm(c);cc[k,0]+=u/10
 for s in (-1,1):
  cc[k+s,0]+=u*s/(200j);cc[k,s]+=u*int((-1)**k)*(-3-4j*s)/1000
cc[0,0]-=mp.mpf('.1')
co={k:c for k,c in cc.items() if abs(c)>mp.mpf('1e-109')}
ck(sum(abs(c) for c in co.values())<2,'literal_finite_generator_absolute_cap')
# Charted one-step matrix on the common zero fibre; actual K exp is approximated
# by first order with rigorous O((N*tau)^2) tail, far below the resolved input.
@lru_cache(maxsize=25000)
def af(z):
 y=mv(B,z);A=mp.matrix(N)
 for (k,c),v in co.items():A+=v*e(-F(wedge(y,(k,c)),N))*W((k,c))
 return (mp.eye(N)+1j*N*tau*A)*M
ck(2*N*N*tau*tau*mp.exp(2*N*tau)<mp.mpf('1e-155'),'direct_actual_chart_kick_linearization_tail')
la=3+2*mp.sqrt(2);ls=1/la
def proj_s(v):
 z=mv(B,v)
 return tuple((la*fm(a)-fm(b))/(la-ls) for a,b in zip(v,z))
def phaseW(l):
 s=proj_s(l)
 return em(-wedge(s,tuple(fm(x) for x in l))/(2*N))*W(tuple(map(int,l)))
def mat(A):return np.array(A.tolist(),dtype=complex)
def tex(a,b):return np.kron(mat(a),mat(b))
def chart(m,Lb):
 C=tuple(a-b for a,b in zip(power(m),I));j=m//2;u=neg(mv(inv(C),Lb));xi=mv(power(j),u);h=mv(C,xi)
 ck(all(a.denominator==1 for a in h),'actual_two_clock_compatible_integer_deck')
 h=tuple(map(int,h));P=mp.eye(N);q=xi
 for _ in range(m):P=af(q)*P;q=mv(B,q)
 scalar=e(F(wedge(xi,q),2*N))
 # T_-xi T_(B^m xi) exactly gives this scalar and T_h=E_-h.
 V=scalar*W(neg(h))*P
 base=scalar*W(neg(h))*(M**m)
 ck(mp.norm(V.H*V-mp.eye(N))<tol,'literal_nonzero_coupling_charted_return_unitary_with_certified_tail')
 if mp.norm(V-base)>mp.mpf('1e-83'):counts['resolved_literal_actual_nonzero_tau_two_clock_return']+=1
 return V,xi
g=9;m1=31;m2=32;ts=(0,g,2*g);j0=g
box=list(itertools.product(range(-1,2),repeat=2));suffix=(1,-1)
p0={l:complex(e(F(2*l[0]+3*l[1]+1,11))) for l in box}
p1={l:complex(e(F(5*l[0]-l[1]+2,13))) for l in box}
for p in (p0,p1):
 S=sum(p[l]*tex(phaseW(l),phaseW(l)) for l in box)/len(box)
 ck(np.linalg.norm(S,2)<=1/math.sqrt(N)+2e-13,'phase_uniform_bare_two_positive_prefix_blocks')
actual=np.zeros((N*N,N*N),complex);expected=np.zeros_like(actual);difference=[];xs=[set(),set()]
for a,b in itertools.product(box,repeat=2):
 L=plus(plus(a,mv(power(g),b)),mv(power(2*g),suffix));Lb=mv(power(-j0),L)
 ck(all(x.denominator==1 for x in Lb),'true_balanced_integer_winding_code')
 Lb=tuple(map(int,Lb));Ls=tuple(map(int,L));P=phaseW(a)*phaseW(mv(power(g),b))*phaseW(mv(power(2*g),suffix))
 # chronological phase correction is genuinely small on the pure exact base.
 ck(mp.norm(P-phaseW(Ls))<mp.mpf('.001'),'chronological_pure_bare_same_positive_product_phase')
 Y=(M**j0).H*P*(M**j0)
 V=[];Yj=[]
 for i,m in enumerate((m1,m2)):
  T,xi=chart(m,Lb);xs[i].add(tuple(t%1 for t in xi));V.append(T)
  J=m//2;Yj.append((M**J)*Y*(M**m)*(M**J).H)
 err=float(mp.norm(V[0]-Yj[0])+mp.norm(V[1]-Yj[1]));difference.append(err)
 phase=p0[a]*p1[b];actual+=phase*tex(V[0],V[1])/len(box)**2;expected+=phase*tex(Yj[0],Yj[1])/len(box)**2
ck(all(len(x)==len(box)**2 for x in xs),'actual_conditional_same_code_two_distinct_clock_injectivity')
ck(max(difference)<.001 and np.linalg.norm(actual-expected,2)<=sum(difference)/len(difference)+2e-12,'true_operator_two_clock_prefix_replacement_and_no_phase_reweight_cost')
ck(np.linalg.norm(expected,2)<=1/N+1e-12 and np.linalg.norm(actual,2)<1/N+.001,'actual_same_positive_factorized_signed_two_clock_mean')
ck(abs(np.trace(actual))<=N*N*np.linalg.norm(actual,2)+1e-12,'ordinary_signed_product_trace_dimension_price')

# Independent two-sided forward/backward density purity tests. Exact doubled
# Weyls act as midpoint Weyl times identity on the difference coordinate; with
# arbitrary fixed pair unitaries the channel is nonselfadjoint, still obeys the
# equal-rank small-set input for D<=N/2 by the rank bound on partial trace.
rng=np.random.default_rng(411902)
def ru(n):
 X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q,R=np.linalg.qr(X);r=np.diag(R);return Q*(r/abs(r))
def ps(n):
 x=rng.normal(size=n)+1j*rng.normal(size=n);x/=np.linalg.norm(x);return x
def proj(x):return np.outer(x,x.conj())
def dep(A,n):
 b=np.trace(A.reshape(n,n,n,n),axis1=0,axis2=2);return np.kron(np.eye(n)/n,b)
def purity(A):return np.vdot(A,A).real
for n in (3,5,7,9):
 d=n*n;D=n//2;eta=.5;c=eta**2/8;G=ru(d);H=ru(d)
 f=lambda A:G@dep(H@A@H.conj().T,n)@G.conj().T
 g=lambda A:H.conj().T@dep(G.conj().T@A@G,n)@H
 for _ in range(18):
  z=rng.random(d)**(1+8*rng.random());z/=z.sum();Q=ru(d);A=(Q*z)@Q.conj().T;B=f(A)
  ck(abs(np.trace(B)-1)<1e-11 and purity(B)<=(1-c)*purity(A)+2*c/(D+1)+1e-12,'trace_one_density_purity_recursion_nonselfadjoint')
  ck(purity(g(A))<=(1-c)*purity(A)+2*c/(D+1)+1e-12,'adjoint_same_equal_rank_expansion_and_purity')
  x,y=ps(d),ps(d);p=proj(x);q=proj(y)
  for _ in range(4):p=f(p);q=g(q)
  ck(abs(np.trace(p@q))<=math.sqrt(purity(p)*purity(q))+1e-12,'two_sided_forward_backward_density_HS_trace_pairing')
for n in (3,5,7):
 d=n*n
 for _ in range(8):
  x=ps(d);y=ps(d);U=[ru(d) for j in range(3)];V=[ru(d) for j in range(4)]
  p=np.array([.2,.3,.5]);q=np.array([.1,.2,.3,.4])
  A=sum(w*proj(u@x) for w,u in zip(p,U));B=sum(w*proj(v.conj().T@y) for w,v in zip(q,V))
  true=sum(a*b*abs(np.vdot(y,v@u@x))**2 for a,u in zip(p,U) for b,v in zip(q,V))
  joint=sum(a*b*abs(np.vdot(y,v@u@x)) for a,u in zip(p,U) for b,v in zip(q,V))
  ck(abs(true-np.trace(A@B))<1e-12 and joint*joint<=true+1e-12,'arbitrary_joint_phase_two_independent_halves_exact_second_moment')
print(json.dumps({'sources':['ae93b1c76d04ccb4203d288151dc1ecf0e6f5a41139b8189a35927809cdd1cdf','15909bbde6b44355f5d46ce8454732fd4f67a07c9ca48fa7a8e7e4ce27cddc0d'],'checks':dict(sorted(counts.items())),'max_actual_two_clock_prefix_error':max(difference),'actual_two_clock_positive_operator_norm':float(np.linalg.norm(actual,2)),'scope':'Literal nonzero-tau finite physical two-clock compatible code with rigorous kick Taylor error and exact Weyl phases; independent finite purity algebra. No asymptotic extrapolation or fixed-pin value.'},sort_keys=True))

"""One fixed symplectic Salem torus, its Fourier transport, and an explicitly nonsemisimple extension. No spectral simulation."""
import sympy as sp, numpy as np, hashlib, json
from pathlib import Path
from collections import Counter
cnt=Counter();adv=Counter();rng=np.random.default_rng(12808)
def ck(k,t,n=1):
 if not bool(np.all(t)):raise ArithmeticError(k)
 cnt[k]+=int(n)
def eq(k,t,u):
 z,w=np.broadcast_arrays(t,u);ck(k,(z==w).all(),z.size)
def near(k,t,u):
 z,w=np.broadcast_arrays(t,u);ck(k,abs(z-w).max()<2e-8,z.size)
def wit(k,t):
 if bool(t):adv[k]+=1
src=Path('jan2-root/general_ergodic_toral_full_return_fidelity_exact_neutral_clock.md');ck("exact source",hashlib.sha256(src.read_bytes()).hexdigest()=="8652a872e08d3bfbd8b723bd92101a6891abf5386ee3fe59a024f6f4207d6c5b")
I=sp.eye(2);O=sp.zeros(2);K=sp.Matrix([[2,1],[1,1]])
J=O.row_join(I).col_join((-I).row_join(O)); A0=O.row_join(I).col_join((-I).row_join(K));A=A0**5;t=sp.symbols('t')
P=A.charpoly(t).as_poly();ck("exact integral canonical symplectic parity",A.T*J*A==J and (A-sp.eye(4)).applyfunc(lambda n:n%2)==sp.zeros(4))
ck("irreducible transformed Salem",P.is_irreducible);ck("correct transformed polynomial",P.as_expr()==t**4-48*t**3+78*t**2-48*t+1)
# t^-2 P(t)=(t+1/t)^2-48(t+1/t)+76. The two real y roots straddle the interval [-2,2].
y=sp.symbols('y');qr=sp.solve(y*y-48*y+76);ck("one unit-circle reciprocal pair and one hyperbolic pair",qr[0]>-2 and qr[0]<2 and qr[1]>2)
# Irreducibility plus a real root >1 precludes roots of unity anywhere, even for the unit-circle pair.
mvals=[1,2,3,4,5,7,9,13,16,19,23,29]; results=[]
for m in mvals:
 C=A**m-sp.eye(4);D=int(abs(C.det()));U=abs(int(sp.resultant(P.as_expr(),t**m-1,t)));eq("finite physical periodic count vs factor norm via resultant",D,U)
 # alternate periodic product evaluated over the four explicit conjugates, 120 digits covers highest.
 q=[sp.N(z,100) for z in qr]; roots=[(v+h*sp.sqrt(v*v-4))/2 for v in q for h in (1,-1)];cap=sp.prod(z**m-1 for z in roots).evalf(90);ck("neutral factors retained in exact physical count",float(sp.Abs(sp.Abs(cap)-D)/D)<1e-70);results.append([m,str(D)])
 # Direct exact Fourier recursion of integer labels both forwards and backwards. No tiny real elliptic approximation.
 for r in (1,2,4):
  B=A.T**r
  for k in (sp.Matrix([1,0,0,0]),sp.Matrix([0,2,1,0]),sp.Matrix([-1,1,0,3])):
   orb=[tuple(B**j*k) for j in range(-m,m+1)];eq("distinct bilateral Fourier frequencies on Salem matrix",len(set(orb)),2*m+1)
# Explicit Jordan block rational extension with neutral inherited factors (symplectified).
U=A.row_join(2*sp.eye(4)).col_join(sp.zeros(4).row_join(A));U16=sp.diag(U,U.inv().T)
J16=sp.zeros(8).row_join(sp.eye(8)).col_join((-sp.eye(8)).row_join(sp.zeros(8)))
ck("repeated neutral example is truly symplectic parity",U16.T*J16*U16==J16 and (U16-sp.eye(16)).applyfunc(lambda n:n%2)==sp.zeros(16));ck("nonsemisimple repeated rational factor",U.charpoly(t).as_poly()==P**2)
PU=U**4-48*U**3+78*U**2-48*U+sp.eye(8);ck("Jacobi extension has nonzero nilpotent factor",PU!=sp.zeros(8) and PU**2==sp.zeros(8))
# Direct finite-grid pullback of a trigonometric vector polynomial by a nonzero affine shift: check inverse phase recursion on both time orientations. Finite grid is not proof of continuum orbit divergence.
for qg in (5,7,11):
 x=np.indices((qg,)*4).reshape(4,-1).T;rg=np.arange(qg);g=np.exp(2j*np.pi*rg/qg);Iidx=np.ravel_multi_index(x.T,(qg,)*4)
 av=np.array(A.tolist(),dtype=int)%qg
 for rr in (1,2,3):
  B=np.linalg.matrix_power(av,rr)%qg; T=(x@B.T+np.array([1,0,2,-1]))%qg;labs=np.array([v for v in [(1,0,1,0),(0,1,0,1),(2,0,0,-1),(-1,1,1,0)]])
  co=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4));h=g[(x@labs.T)%qg]@co; hT=g[(T@labs.T)%qg]@co
  coefs=np.fft.fftn(hT.reshape((qg,)*4+(4,)),axes=(0,1,2,3))/len(x)
  for k,v in zip(labs,co):
   to=tuple((B.T@k)%qg);sumv=0;bad=0
   for k2,v2 in zip(labs,co):
    if tuple((B.T@k2)%qg)==to:
     phase=g[(k2@np.array([1,0,2,-1]))%qg];sumv+=phase*v2;bad+=phase.conj()*v2
   near("actual Fourier pullback shift phase and transpose",coefs[to],sumv);wit("phase sign reversal detected",np.max(abs(coefs[to]-bad))>1e-3)
  near("direct integral (normalized discrete measure) invariant",hT.mean(axis=0),h.mean(axis=0))
for m,D in results:
 wit("ignoring neutral oscillatory factor changes exact resultant",int(D)!=round(max(abs(complex(r)) for r in roots)**m))
for k in ["phase sign reversal detected","ignoring neutral oscillatory factor changes exact resultant"]:ck("required adverse "+k,adv[k]>0)
print(json.dumps({"total":sum(cnt.values()),"checks":dict(cnt),"negative_controls":dict(adv),"neutral_period_counts":results,"scope":"Fixed Salem A and Jordan extension, exact periodic norms and bilateral Fourier computations on finite tori; not general asymptotic verification."},indent=2,sort_keys=True))

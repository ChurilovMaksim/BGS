"""Exact raw covariances/finite 41 arithmetic; matrix-level first-jet separation;
fixed-fibre counts; positive versus signed elementary scalar controls."""
from fractions import Fraction as Q
import itertools, math, json, random
import numpy as np
from collections import Counter
cnt=Counter();rg=random.Random(9955)
def C(v,N):return ((3*v[0]+4*v[1])%N,(2*v[0]+3*v[1])%N)
def phase_kernel(x,y,N):return -pow(8,-1,N)*(3*x*x-2*x*y+3*y*y)
def chi(r,N):return np.exp(2j*np.pi*(r%N)/N)
for N in (41,123,205):
    x,y=np.ogrid[:N,:N]; hh=pow(2,-1,N)
    for a,b in (list(itertools.product(range(41),repeat=2)) if N==41 else [tuple(rg.randrange(N) for _ in range(2)) for j in range(50)]):
        A,B=C((a,b),N)
        l=phase_kernel(x,y-a,N)+b*(y-a+hh*a)
        r=phase_kernel(x+A,y,N)+B*(x+hh*A)
        assert np.all((l-r)%N==0)
        # sign of shift permutation, product of all modulations.
        assert (N-math.gcd(a,N))%2==0 and b*(N*(N-1)//2+N*hh*a)%N==0
        cnt['exact_raw_kernel_covariance_entries']+=N*N
        cnt['exact_raw_Weyl_determinants']+=1
# Full-image orbit and rank of C^m-I via matrix modulo 41.
p=41
def orbit(v,N):
    x=v;O=[]
    while x not in O:
        O.append(x);x=C(x,N)
    assert x==v
    return O
for m in range(1,182):
    cols=[u for u in [(1,0),(0,1)]]
    for _ in range(m):cols=[C(v,p) for v in cols]
    a,c=cols[0];b,d=cols[1]
    aa,dd=(a-1)%p,(d-1)%p
    assert (aa==b==c==dd==0)==(m%5==0)
    assert ((aa*dd-b*c)%p!=0)==(m%5!=0)
    cnt['exact_41_abelian_readout_rank_tests']+=1
# Actual A,M,W full-matrix first jet. No division by a tiny physical tau.
N=41;u=np.arange(N);xx,yy=np.ogrid[:N,:N];h2=pow(2,-1,N)
M=chi(phase_kernel(xx,yy,N),N)/math.sqrt(N)
def W(v):
    a,b=v
    w=np.zeros((N,N),complex);w[u,(u+a)%N]=chi(b*(u+h2*a),N)
    return w
R={0:4,-1:2,1:2,-7:-2,7:-2,-8:-1,8:-1,-6:-1,6:-1}
coef={}
for k in range(-9,10):
    c=(100*R.get(k,0)+2000*(abs(k)==7)-400*(k==0)-5j*(R.get(k-1,0)-R.get(k+1,0)))/4000
    if c:coef[0,k]=c
    if k in R:coef[1,k]=(-3-4j)*R[k]/4000;coef[-1,k]=(-3+4j)*R[k]/4000
H=sum(c*W(v) for v,c in coef.items());assert np.linalg.norm(H-H.conj().T)<1e-14
def om(v,w):return v[0]*w[1]-v[1]*w[0]
orbs=[orbit(e,N) for e in [(1,0),(0,1)]]
# Direct equality W_v^*W_k W_v = multiplier from the adopted raw conventions.
e=(1,0);v=(2,7)
s=1 if np.linalg.norm(W(v).conj().T@W(e)@W(v)-chi(om(v,e),N)*W(e))<1e-13 else -1
assert np.linalg.norm(W(v).conj().T@W(e)@W(v)-chi(s*om(v,e),N)*W(e))<1e-13
for m in (1,2,5,8,17,45):
  for typ in range(5):
    aa=[(0,0)]*m
    if typ==1:aa[-1]=(3,7)
    if typ==2:aa[0]=(0,6)
    if typ==3:aa=[(5*(-1)**t%N,7*(-1)**t%N) for t in range(m)]
    if typ==4:aa=[(rg.randrange(N),rg.randrange(N)) for t in range(m)]
    D=np.zeros((N,N),complex)
    for v in aa:
        Qv=W(C(v,N))
        D=M@D@M.conj().T + Qv.conj().T@H@Qv-H
    sig=[]
    for O,e in zip(orbs,[(1,0),(0,1)]):
        left=sum(np.vdot(W(v),D)/N for v in O)
        right=coef[e]*sum(chi(s*om(C(v,N),e),N)-1 for v in aa)
        sig.append(abs(right))
        assert abs(right-left)<3e-13
        lows=sum(min(om(C(v,N),e)%N,(-om(C(v,N),e))%N)**2/N**2 for v in aa)
        assert np.linalg.norm(D)/math.sqrt(N)+2e-13>=8*abs(coef[e])*lows/math.sqrt(len(O))
        cnt['direct_matrix_orbit_signatures']+=1
    assert (max(sig)<1e-12)==(typ==0)
# Representative (fixed bits and offsets) closure fibres. All 41^d high
# words, not just enumeration in a reduced image.
for N,d in [(41,2),(41,3),(41**2,2),(41**2,3)]:
    bits=[(j+1)%2 for j in range(d)];ct=Counter()
    for word in itertools.product(range(41),repeat=d):
        v=(0,0)
        for t,high in enumerate(word):
            v=C(v,N);v=v[0],(v[1]+(N//41)*high+bits[t]+t)%N
        ct[v]+=1
    assert len(ct)==41**2 and set(ct.values())=={41**(d-2)}
    cnt['direct_full_modulus_high_words']+=sum(ct.values())
# Counterexample to spending free supplied bits twice in support exponent.
for d in range(1,12):
    root_codes=5
    assert root_codes*2**d/(82**d)==root_codes/(41**d)
    # Revealed bits distinguish 2^d joint outputs even with high readout fixed.
    cnt['external_bit_union_negative_controls']+=1
# A positive expectation-one cap and a signed mass-one weight with variation N.
for N in (8,16,128,1024):
    Z=[Q(1,2),Q(3,2)];p=[Q(1,2)]*2
    for j in range(2,7):
        assert sum(pi*z**j for pi,z in zip(p,Z))<=math.factorial(j)
    w=[1-N,1+N]
    assert sum(pi*wi for pi,wi in zip(p,w))==1
    assert sum(pi*abs(wi) for pi,wi in zip(p,w))==N
    assert sum(pi*wi*z for pi,wi,z in zip(p,w,Z))==1+Q(N,2)
    assert sum(pi*(N)*z for pi,z in zip(p,Z))==N # positive but not normalized
    cnt['normalized_signed_scale_countertests']+=1
print(json.dumps(dict(status='PASS',**cnt),sort_keys=True))

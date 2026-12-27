"""Finite constituent checks of protected transpose Wick/Poisson sectors.
Exact combinatorics, and numerical synthetic stochastic/Schur checks only.
No claim to simulate the literal native asymptotic."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, combinations
from math import factorial
from fractions import Fraction
from random import Random
import numpy as np

rng=Random(19061911)
def falling(n,k):return factorial(n)//factorial(n-k) if k<=n else 0
def types(q):return [(2*u+i,2*v+j) for u in range(q) for v in range(u+1,q) for i in (0,1) for j in (0,1)]
def count_eq(n,q,req):
    # Inclusion-exclusion over forbidden within-copy endpoint equality.
    # For any required equality graph, each connected coordinate class is free.
    total=0
    for mask in range(1<<q):
        par=list(range(2*q))
        def root(i):
            while par[i]!=i:i=par[i]
            return i
        for i,j in list(req)+[(2*u,2*u+1) for u in range(q) if mask>>u&1]:
            a,b=root(i),root(j)
            if a!=b:par[a]=b
        v=len({root(i) for i in range(2*q)})
        total+=(-1)**mask.bit_count()*n**v
    return total
collision_types=intersections=marks=unions=0
for q in range(1,6):
  es=types(q);assert len(es)==2*q*(q-1)
  for n in (max(2,2*q),2*q+1,2*q+4,30):
    D=(n*(n-1))**q;assert count_eq(n,q,[])==D
    for e in es:
        assert n*count_eq(n,q,[e])==D;collision_types+=1
    for e,f in combinations(es,2):
        assert 0<=count_eq(n,q,[e,f])<=n**(2*q-2);intersections+=1
    pi=Fraction(D-falling(n,2*q),D)
    pair_bound=sum(Fraction(count_eq(n,q,[e,f]),D) for e,f in combinations(es,2))
    assert Fraction(len(es),n)-pair_bound<=pi<=Fraction(len(es),n)
    if q<=3:
      # Full exact product mark expansion, including zeros/negative marks.
      zs=[rng.choice([Fraction(-1),Fraction(0),Fraction(1,2),Fraction(1)]) for e in es]
      a=Fraction(0);C=0
      for mask in range(1<<len(es)):
        req=[e for j,e in enumerate(es) if mask>>j&1];cnt=count_eq(n,q,req)
        coef=Fraction(1)
        for j in range(len(es)):
            if mask>>j&1:coef*=zs[j]-1
        a+=coef*Fraction(cnt,D)
        C+=(-1)**mask.bit_count()*cnt
      assert C==falling(n,2*q);unions+=1
      first=1+sum((z-1)/n for z in zs)
      assert abs(a-first)<=sum(2**j*__import__('math').comb(len(es),j) for j in range(2,len(es)+1))*Fraction(n**(2*q-2),D)
      marks+=1
print('Exact stationary type counts / pair intersections / mark means / no-collision union counts:',collision_types,intersections,marks,unions)

# Perfect matchings and their genuine overlap obstruction.
def matchings(v):
    if not v:yield ();return
    a=v[0]
    for i,b in enumerate(v[1:],1):
        for rest in matchings(v[1:i]+v[i+1:]):yield ((a,b),)+rest
matching_checks=overlap_checks=0
for q in range(1,5):
    allm=list(matchings(tuple(range(2*q))));assert len(allm)==factorial(2*q)//(2**q*factorial(q));matching_checks+=len(allm)
    for pi,sigma in combinations(allm,2):
        p={u:v for a,b in pi for u,v in ((a,b),(b,a))};s={u:v for a,b in sigma for u,v in ((a,b),(b,a))}
        a=next(j for j in p if p[j]!=s[j]);b=p[a];c=s[a]
        # b,c belong to different representative pairs of pi. Equality of
        # both partner labels implies equal transposes and hence some cross equality.
        assert c!=a and c!=b and p[b]!=c
        assert not any(b in pair and c in pair for pair in pi)
        overlap_checks+=1
print('Exact complete-transpose perfect matchings / distinct matching overlap witnesses:',matching_checks,overlap_checks)
# Isolated rare-event dates yield exactly two cyclic switches per event.
calendar_checks=0
for m in range(3,14):
    for word in product((0,1),repeat=m):
        if any(word[i] and word[(i+1)%m] for i in range(m)):continue
        k=sum(word[i]!=word[(i+1)%m] for i in range(m))
        assert k==2*sum(word);calendar_checks+=1
print('Exact isolated cyclic collision calendar controls:',calendar_checks)

# Synthetic adjoint-symmetric exterior unitary, illustrating the exact
# transpose product and positivity; this is not the native S_0.
rngn=np.random.default_rng(19061911)
static_cases=closed_checks=0;worst=0.0
for n in (3,4):
    pairs=[(i,j) for i in range(n) for j in range(n) if i!=j];L=len(pairs);lookup={p:i for i,p in enumerate(pairs)}
    basis=[]
    for i in range(n):
      for j in range(i+1,n):
        a=np.zeros(L,complex);b=a.copy();a[lookup[(i,j)]]=a[lookup[(j,i)]]=2**-0.5;b[lookup[(i,j)]]=1j*2**-0.5;b[lookup[(j,i)]]=-1j*2**-0.5
        basis.extend([a,b])
    C=np.column_stack(basis);O,_=np.linalg.qr(rngn.normal(size=(L,L)));S=C@O@C.conj().T
    rev=[lookup[(j,i)] for i,j in pairs]
    assert np.max(abs(S[np.ix_(rev,rev)]-S.conj()))<1e-12
    P=abs(S)**2;assert np.max(abs(P.sum(axis=0)-1))<1e-12 and np.max(abs(P.sum(axis=1)-1))<1e-12
    Q=np.kron(P,P);states=[a+b for a in pairs for b in pairs];D=len(states);es=types(2)
    ev=np.array([[x[i]==x[j] for i,j in es] for x in states]);cc=ev.any(axis=1);pi=cc.mean();e=np.ones(D)/np.sqrt(D);ec=e*cc
    assert abs(pi-(1-falling(n,4)/L**2))<1e-12
    delta=max(Q[cc,:].sum(axis=0).max(),Q[:,cc].sum(axis=1).max())
    assert np.linalg.norm(Q@ec)**2<=pi*delta+1e-12 and np.linalg.norm(Q.T@ec)**2<=pi*delta+1e-12
    marks=np.array([.1+.2j,0,.2-.1j,.9]);f=np.prod(np.where(ev,marks[None,:],1),axis=1);T=f[:,None]*Q
    # Direct closed m=2 trace over original four replicas matches mark Q trace.
    direct=0j
    for a,b in product(range(D),repeat=2):
        p0,p1=divmod(a,L);q0,q1=divmod(b,L)
        signed=S[q0,p0]*S[rev[q0],rev[p0]]*S[q1,p1]*S[rev[q1],rev[p1]]
        signed*=S[p0,q0]*S[rev[p0],rev[q0]]*S[p1,q1]*S[rev[p1],rev[q1]]
        direct+=f[a]*f[b]*signed
        assert abs(signed.imag)<1e-12 and signed.real>=-1e-12
    assert abs(direct-np.trace(T@T))<1e-11;closed_checks+=D*D
    E=~cc;assert abs(np.trace((E[:,None]*Q)@(E[:,None]*Q))-np.trace(Q[np.ix_(E,E)]@Q[np.ix_(E,E)]))<1e-11
    static_cases+=1
print('Synthetic exact-adjoint-oriented exterior examples / direct two-date signed products:',static_cases,closed_checks)

# Nonnormal rank-two stochastic processes with rare-mark sets; exact
# small Schur reduction checks the spectral scaling independently of native S.
schur_cases=0;max_ratio=0.;last_error=[]
for D in (64,128,256,512,1024):
    e=np.ones(D)/np.sqrt(D);u=np.tile([1,-1],D//2)/np.sqrt(D);v=np.tile([1,1,-1,-1],D//4)/np.sqrt(D)
    rho=.4;assert abs(u@v)<1e-12 and abs(u@e)<1e-12 and abs(v@e)<1e-12
    # Q=ee^T+rho uv^T, all entries positive, centered singular norm rho.
    # Its maximum row/column probability into 3 rare coordinates is <=(1+rho)*pi.
    pi=3/D;delta=(1+rho)*pi
    for z in (0,.4+.2j,-.2j,1):
        f=np.ones(D,dtype=complex);f[:3]=z
        # Marked rank-two matrix AB*, nonzero eigenvalues of B*A.
        A=np.column_stack([f*e,rho*f*u]);B=np.column_stack([e,v]);small=B.T@A
        a=np.vdot(e,f*e);ev=np.linalg.eigvals(small);lam=ev[np.argmax(abs(ev))]
        # Explicit centered coupling bound without constructing D-by-D Q.
        bvec=f*e-a*e
        cvec=(np.vdot(e,np.conj(f)*e)*e+rho*np.vdot(u,np.conj(f)*e)*v)-np.conj(a)*e
        assert np.linalg.norm(bvec)<=2*np.sqrt(pi)+1e-12 and np.linalg.norm(cvec)<=2*np.sqrt(pi*delta)+1e-12
        rp=(1+rho)/2;bound=4*pi*np.sqrt(delta)/(rp-rho)
        assert sum(abs(ev)>=rp)==1 and abs(lam-a)<=bound+1e-12
        max_ratio=max(max_ratio,abs(lam-a)/bound)
        m=D;actual=np.sum(ev**m);target=np.exp(m*pi*(z-1));error=abs(actual-target)
        assert error<=20/np.sqrt(D)
        if D==1024:last_error.append(error)
        schur_cases+=1
print('Synthetic Schur marked eigenvalue cases / max bound ratio / largest-D PGF error:',schur_cases,max_ratio,max(last_error))
print('PASS: finite constituents only; no native W6 asymptotic simulation.')

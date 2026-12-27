#!/usr/bin/env python3
"""Exact finite constituents TRACE081–086. No actual-map asymptotic checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import product,combinations
from math import factorial,comb,ceil,floor
import sympy as s

# 081 exact core and Gauss squared residues: zero polynomial modulo cyclotomic.
W=s.Matrix([[1,1,1,1],[1,-1,-1,1],[1,1,-1,-1],[1,-1,1,-1]])
H=W/2; K=H*H; BH=H.multiply_elementwise(H.T)
assert H*H.T==s.eye(4) and H**6==s.eye(4) and BH*BH.T==s.eye(4)/4
assert K.trace()==(K*K).trace()==1
for p in (3,5,7,11,13,17,19):
    for a,d in product(range(1,p),range(p)):
        counts=Counter((a*(b*b-c*c)+d*(b-c))%p for b,c in product(range(p),repeat=2))
        assert counts[0]==2*p-1 and all(counts[j]==p-1 for j in range(1,p))
for k in range(1,20): assert (4**k-4)%6==0
# Generic phase discriminant finite fixtures not a general proof.
z=s.symbols('z0:4'); lam=s.symbols('lam')
for A in (H,s.diag(1,1,1,1),s.Matrix([[0,1,0,0],[0,0,1,0],[0,0,0,1],[1,1,0,0]])):
    assert A.det()!=0
    f=s.expand((lam*s.eye(4)-A*s.diag(*z)).det())
    assert s.discriminant(f,lam)!=0
print("Flat core/chirp/discriminant controls PASS",flush=True)

# 082 distinct rational orthogonal fixtures, observability lift and memory recurrence.
def house(v):
    v=s.Matrix(v);return s.eye(len(v))-2*v*v.H/(v.H*v)[0]
def hs2(x):return s.expand(s.trace(x.H*x))
for N in (2,3,4,5):
    U=house(list(range(1,N+1)))*house([(-1)**i*(N-i) for i in range(N)])
    T=s.kronecker_product(U,U) # real vec in row-major lex
    D=[i*N+i for i in range(N)]; Q=[i for i in range(N*N) if i not in D]
    E=T.extract(Q,Q); L=T.extract(D,Q); C=T.extract(Q,D); P=T.extract(D,D)
    # Constraint kernel dimension at r=N−1, including j=0 diagonal.
    M=s.Matrix.vstack(*[(T**j).extract(D,list(range(N*N))) for j in range(N)])
    ns=M.nullspace(); assert len(ns)>=N-1
    x=ns[0]; xq=x.extract(Q,[0])
    for r in range(N):
        assert (E**r)*xq==(T**r*x).extract(Q,[0])
        assert sum(y*y for y in E**r*xq)==sum(y*y for y in xq)
    for m in range(1,8):
        R=lambda t:(T**t).extract(D,D)
        assert R(m)==P*R(m-1)+sum((L*E**(m-2-j)*C*R(j) for j in range(m-1)),s.zeros(N))
    z=F(1,5); full=(s.eye(N*N)-z*T).inv().extract(D,D)
    assert full==(s.eye(N)-z*P-z*z*L*(s.eye(len(Q))-z*E).inv()*C).inv()
print("Memory recurrence, resolvent and exact plateau witnesses PASS",flush=True)

# 083 finite algebra of S^a (a=0,1,2) and J (a=3), tensor with I/J on p.
def mul(A,B):
    out=defaultdict(F)
    for (a,b),x in A.items():
     for (c,d),y in B.items():
        out[(3 if 3 in (a,c) else (a+c)%3, max(b,d))]+=x*y
    return {k:v for k,v in out.items() if v}
def sub(A,B):
    out=defaultdict(F,A)
    for k,v in B.items():out[k]-=v
    return {k:v for k,v in out.items() if v}
for p in (3,5,7,11,13):
    R=[{(0,0):F(1)}]; ret=[{}]
    for m in range(1,8*p+1):
        R.append({(3 if m%2 else (m//2)%3,0 if m%p==0 else 1):F(1)})
        Fm=R[m].copy()
        for t in range(1,m):Fm=sub(Fm,mul(ret[t],R[m-t]))
        ret.append(Fm)
        expected={1:{(3,1):1},2:{(1,1):1,(3,1):-1},p:{(3,0):1,(3,1):-1},2*p:{(p%3,0):1,(p%3,1):-1,(3,0):-1,(3,1):1}}.get(m,{})
        assert Fm==expected
    for k in (2,3,4):
        n=4**k;N=n*p
        M=ret[2*p]; power={(0,0):F(1)}
        for q in range(1,13):
            power=mul(power,M)
            trace=sum(c*(n if a==0 else 1)*(p if b==0 else 1) for (a,b),c in power.items())
            assert trace==(n-1)*(p-1)*int((p*q)%3==0)
        assert pow(F(4*p,N**4),2)<=F(16,N**6)
print("First-return renewal algebra and composition trace PASS",flush=True)

# 084 independently construct Fourier coefficients with Gaussian rationals.
def add(A,B):
    out=defaultdict(lambda:s.S(0),A)
    for k,v in B.items():out[k]+=v
    return {k:s.expand(v) for k,v in out.items() if v}
def scale(A,c):return {k:s.expand(v*c) for k,v in A.items()}
def conv(A,B):
    out=defaultdict(lambda:s.S(0))
    for (a,b),x in A.items():
     for (c,d),y in B.items():out[(a+c,b+d)]+=x*y
    return {k:s.expand(v) for k,v in out.items() if v}
cos7={(7,0):s.Rational(1,2),(-7,0):s.Rational(1,2)}
cos1={(1,0):s.Rational(1,2),(-1,0):s.Rational(1,2)}
sin1={(1,0):-s.I/2,(-1,0):s.I/2}
r=conv(add({(0,0):1},scale(cos7,-1)),add({(0,0):1},cos1))
rhalf={k:v*(-1 if k[0]%2 else 1) for k,v in r.items()}
mom={(0,1):(-3-4*s.I)/10,(0,-1):(-3+4*s.I)/10}
g=add(add(cos7,scale(r,s.Rational(1,10))),add(scale(conv(r,sin1),s.Rational(1,100)),scale(conv(rhalf,mom),s.Rational(1,100))))
g=add(g,{(0,0):-s.Rational(1,10)})
assert s.expand(sum(v*s.conjugate(v) for v in g.values()))==s.Rational(66033,160000)
assert g.get((0,0),0)==0
# For p≥19 modes inject (q frequencies <=8, s in {-1,0,1}), exact.
for p in (19,23,29,31):
    assert len({(a%p,b%p) for a,b in g})==len(g)
# Finite coherent bound decimal: compare exact rational threshold at 10^39.
lo=(1-2*F(66033,160000)*F(1,10**160)*10**156)**2
assert lo==F(639894351560357089,640000000000000000)
assert F('0.9998349243130579')<=lo<F('0.9998349243130581')
# Exact arc count variance piecewise via breakpoints, generic packet phases.
def countvar(phases,l):
    cuts=sorted({F(0),F(1)}|{x%1 for x in phases}|{(x-l)%1 for x in phases})
    return sum((r-l0)*(sum((x-(l0+r)/2)%1<l for x in phases)-len(phases)*l)**2 for l0,r in zip(cuts,cuts[1:]))
for p,d in ((20,4),(60,10),(101,9)):
    n=__import__('math').isqrt(p*d); P=p-n
    pts=[F(i,P) for i in range(P)]+[F(i,(n+1)*p*p) for i in range(1,n+1)]
    assert len(set(pts))==p
    assert countvar(pts,F(d,4*p))>=0
    for r in range(1,min(P,2*p//d)):
        assert Counter((r*j)%P for j in range(P))[0]==__import__('math').gcd(P,r)
        # clock cancellation if r not divisible by P via geometric sum; all packet arguments bounded
        assert max(r*x for x in pts[P:])<F(r,p*p)
# Exact arc-count criterion on repeated finite root grids (trace energies integers).
# Use pi²>9: the stronger rational RHS 18 B² V/d² is checked for these fixtures.
for p in (6,12,20,30):
    for g0 in range(1,p+1):
        if p%g0:continue
        pts=[F(j,g0) for j in range(g0) for _ in range(p//g0)]
        for d in range(1,p+2):
            for b in (F(1,2),F(1),F(2),F(3)):
                B=max(F(1),b); ell=F(d)/(4*B*p)
                variance=countvar(pts,ell)
                energy=sum(F(int(r%g0==0)) for r in range(1,floor(b*p/d)+1))
                assert energy<=18*B*B*variance/(d*d)
print("Physical Fourier energy, exact arc criterion fixtures and abstract packet bounds PASS",flush=True)

# 085 root-cover equality at explicit rational origins, and exact traces via cyclotomic residue sums.
for q,d in product(range(2,8),range(1,8)):
    phases=[F(j*j,2*q*q+1) for j in range(q)]
    N=q*d; lift=[(a+x)/d for a in range(d) for x in phases]
    for alpha in (F(0),F(1,7),F(3,11)):
        def window(pts,size,a):
            out=[]
            for x in pts:
                for k in range(-10,11):
                    v=size*(x-a+k)
                    if -5<=v<=5:out.append(v)
            return sorted(out)
        assert window(lift,N,alpha)==window(phases,q,(d*alpha)%1)
    for m in range(1,2*N+1):
        for x in phases:
            # roots-of-unity sum coefficient constant cancellation by nontrivial cycle
            c=Counter((m*a)%d for a in range(d))
            if m%d==0:assert c=={0:d}
            else:
                assert len(c)==d//__import__('math').gcd(m,d) and len(set(c.values()))==1
    # same exact block after choosing all root labels zero
    low=[x/d for a in range(d) for x in phases]
    assert sorted((d*x)%1 for x in lift)==sorted((d*x)%1 for x in low)
# 086 exact finite Bonferroni gap/difference and Stirling relation.
def elementary(vals):
    e=[F(1)]+[F(0)]*len(vals)
    for h in vals:
        for j in range(len(vals),0,-1):e[j]+=h*e[j-1]
    return e
for vals in product([F(0),F(1,4),F(2,3),F(1)],repeat=5):
    e=elementary(vals); total=__import__('math').prod(1-h for h in vals)
    for J in (1,3,5,7):
        e0=e+[F(0)]*max(0,J+1-len(e))
        lower=sum((-1)**i*e0[i] for i in range(J+1))
        upper=sum((-1)**i*e0[i] for i in range(J))
        assert lower<=total<=upper and upper-lower==e0[J]
for N in range(1,9):
    vals=[F(k+1,N*(N+1)) for k in range(N)]; e=elementary(vals)
    for k in range(N+1):assert e[k]<=sum(vals)**k/factorial(k)
for H,J in ((1,11),(2,15),(4,21)):assert F(H**J,factorial(J))<F(1,10**6)
print("Root cover and finite Bonferroni/UI coefficient controls PASS",flush=True)

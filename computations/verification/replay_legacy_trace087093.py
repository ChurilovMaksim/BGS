#!/usr/bin/env python3
"""Exact finite constituent audit TRACE087–093; no physical moment claim."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import product, permutations, combinations
from collections import Counter, defaultdict
from math import factorial,comb,prod
import sympy as s

# 087 exact sixth Fejer-spike constant (integer counts via generating polynomials).
def conv(A,B):
    C=defaultdict(int)
    for a,x in A.items():
     for b,y in B.items(): C[a+b]+=x*y
    return dict(C)
for M in (2,3,4,9,16,25,36):
    A={j:1 for j in range(M)}; P={0:1}
    for _ in range(6):P=conv(P,A)
    coeff=sum(v*v for v in P.values())
    # coefficient of (1+x+...+x^(M−1))^12 at 6(M−1)
    target=sum((-1)**j*comb(12,j)*comb(6*(M-1)-j*M+11,11) for j in range(13) if 6*(M-1)-j*M>=0)
    assert coeff==target
    assert F(coeff,M**12)>0
# Exact sinc^12 integral/pi is density of sum of 12 uniforms[-1,1] at 0 times 2.
assert F(sum((-1)**j*comb(12,j)*(6-j)**11 for j in range(7)),factorial(11))==F(655177,1663200)
# Exact exponential polynomial via Laurent polynomials over integer eigenvalues/rational matrix.
M=s.Matrix([[3,4],[-4,3]])/5; z=s.symbols('z')
U=s.diag(z**2,z**-1)*M
for m in range(1,7):
    t=s.expand(s.trace(U**m))
    assert all(-m<=term.as_powers_dict().get(z,0)<=2*m for term in s.Add.make_args(t))
    Y=s.expand(t*t.subs(z,z**-1))
    assert all(abs(term.as_powers_dict().get(z,0))<=3*m for term in s.Add.make_args(Y))
# Sixth cumulant coefficient combinatorics: partitions represented by canonical restricted growth words.
def partitions(n):
    def go(a):
        if len(a)==n:yield tuple(a);return
        for x in range(max(a)+2 if a else 1):yield from go(a+[x])
    yield from go([])
assert Counter(tuple(sorted(Counter(a).values())) for a in partitions(6) if 1 not in Counter(a).values())=={(6,):1,(2,4):15,(3,3):10,(2,2,2):15}
print("Parameter bandwidth, sinc/Fejer and sixth cumulant arithmetic PASS",flush=True)

# 088 and 093 independent word enumeration; BEST and Gaussian Wick collision law.
def table(x,N):
    nu=[0]*(N*N)
    for a,b in zip(x,x[1:]+x[:1]):nu[a*N+b]+=1
    return tuple(nu)
def best(nu,N,m):
    rs=[sum(nu[a*N+b] for b in range(N)) for a in range(N)]
    act=[a for a in range(N) if rs[a]]
    L=s.Matrix([[rs[a]*int(a==b)-nu[a*N+b] for b in act]for a in act])
    t=int(L[1:,1:].det()) if len(act)>1 else 1
    return F(m*t*prod(factorial(rs[a]-1) for a in act),prod(factorial(v) for v in nu))
def hweights(N,m):return [factorial(N+m-j-1)//factorial(N-j-1) for j in range(min(N,m))]
def F1(N,m):
    h=lambda m:sum(hweights(N,m))
    c=lambda m:sum((m-1-2*j)*w for j,w in enumerate(hweights(N,m)))
    w=hweights(N,m); u=w[0]-(w[-1] if m<=N else 0)
    E=m*(m-1)*h(m);K=m*c(m)
    J=m*m*(m-1)*h(m-1)+m*(N*h(m)+c(m)-u)+2*m*m*(N*h(m-1)+c(m-1))
    Z=4*m*m*sum((N+m-2-j)**2*w for j,w in enumerate(hweights(N,m-2)))
    return F(2*(N*N+4*N+2)*(E+K)-4*J+(N+2)*Z,2*h(m)*N*(N+1)*(N+2)*(N+3))
def F2(N,m):return F(2*m*((N+5)*m*(m+1)-(N+2)*(N+3)),(N+1)*(N+2)*(N+3)*(m+2))
for N in (1,2,3,4):
 for m in range(1,8 if N<=3 else 6):
    D=Counter(table(x,N) for x in product(range(N),repeat=m))
    B=sum(v*v for v in D.values()); G=sum(v*v*prod(factorial(k) for k in nu) for nu,v in D.items())
    W=sum(v*v*prod(factorial(k) for k in nu)*sum(comb(k,2) for k in nu) for nu,v in D.items())
    assert G==factorial(m)*(comb(N+m,m+1)-comb(N,m+1))
    if N>=2 and m>=3:assert F(W,G)==F1(N,m)
    if m>=N+2 and N>=2:assert F(W,G)==F2(N,m)
    if m==2:assert 1-F(B,G)==F(1,2*N)
    if N>=3 and 3<=m<=N:assert 0<=1-F(B,G)<=F(m*(m-1),N*(N+1))+F(15*m,N*N)
    for nu,v in D.items():
        assert v==best(nu,N,m)
        rs=[sum(nu[a*N+b]for b in range(N))for a in range(N)]
        assert F(v,m)<=prod(factorial(x)for x in rs)
        e=sum(max(r-2,0)for r in rs)-sum(comb(k,2)for k in nu)
        assert F(v,m)>=F(2)**e
for N in range(2,15):
 for m in range(N+2,3*N+5):assert F1(N,m)==F2(N,m)
# Rational loop law, repeated edge formula including adjacency and wrap.
P=[[F(1,2),F(1,3),F(1,6)],[F(1,6),F(1,2),F(1,3)],[F(1,3),F(1,6),F(1,2)]]
Pmat=s.Matrix(P); C=F(3,2)
for m in range(3,8):
    loops=[(x,prod(P[a][b]for a,b in zip(x,x[1:]+x[:1])))for x in product(range(3),repeat=m)]
    Z=sum(w for x,w in loops);assert Z==s.trace(Pmat**m)
    for k in range(1,m):
        got=sum(w for x,w in loops if (x[0],x[1])==(x[k],x[(k+1)%m]))/Z
        if k in (1,m-1): expected=sum(P[a][a]**2*(Pmat**(m-2))[a,a] for a in range(3))/Z
        else:expected=sum(P[a][b]**2*(Pmat**(k-1))[b,a]*(Pmat**(m-k-1))[b,a]for a,b in product(range(3),repeat=2))/Z
        assert got==expected and got<=C**3/(Z*9)
print("Rooted BEST, nonflat edge collision, Gaussian moment and exact F1/F2 PASS",flush=True)

# 089 independent perfect matching cycle counts and signed reconnection cancellation.
def matchings(xs):
    if not xs:yield ();return
    for i in range(1,len(xs)):
        for rest in matchings(xs[1:i]+xs[i+1:]):yield ((xs[0],xs[i]),)+rest
def cycles(p):
    seen=set();k=0
    for x in range(len(p)):
        if x in seen:continue
        k+=1
        while x not in seen:seen.add(x);x=p[x]
    return k
for j in range(1,7):
    total=good=0
    for mat in matchings(tuple(range(2*j))):
        total+=1; tau=list(range(2*j))
        for a,b in mat:tau[a]=b;tau[b]=a
        good+=int(cycles([(x+1)%(2*j)for x in tau])==1)
        if j<=5:
            sg=0
            for subset in product((0,1),repeat=j):
                tau=list(range(2*j))
                for on,(a,b) in zip(subset,mat):
                    if on:tau[a]=b;tau[b]=a
                sg+=(-1)**cycles([(x+1)%(2*j)for x in tau])
            assert sg==0
    assert F(good,total)==(F(1,j+1) if j%2==0 else 0)
# Weighted equality-join lemma (11) checked by independent union-find on permutations.
def joins(sigma,blocks):
    N=len(sigma); par=list(range(N))
    def root(x):
        while par[x]!=x:x=par[x]
        return x
    def union(x,y):par[root(x)]=root(y)
    for j,k in enumerate(sigma):union(j,k)
    for block in blocks:
        for k in block[1:]:union(block[0],k)
    return len({root(j)for j in range(N)})
for m in range(3,8):
    for x in (F(1,2),F(1,7)):
        am=prod(1+j*x for j in range(m))
        for blocks in (((0,1,2),),((0,1),(2,m-1)) if m>=4 else ((0,1),)):
            k=sum(len(b)for b in blocks);rank=k-len(blocks)
            got=sum(x**(m-joins(p,blocks))for p in permutations(range(m)))
            assert got<=am*factorial(k)*x**rank
N,m=100003,316
fall=[1]
for j in range(m):fall.append(fall[-1]*(N-j))
GG=sum((F(fall[m-k]*factorial(m),N**m*factorial(m-2*k)*factorial(k)*(k+1))for k in range(m//2+1)),F(0))
A=prod(F(N+j,N)for j in range(m))
assert GG-24*comb(m,2)*A/N**2>F('1.04023')
assert GG+6*comb(m,3)*A/N**2<F('1.04558')
print("Harer-Zagier finite matchings and cycle-cover cancellation PASS",flush=True)
# 090 exact Toeplitz ratio expectation identity and finite Hardy endpoint weights.
for N in range(1,11):
 for a,b in ((F(2,3),F(1,3)),(F(4,5),F(1,2)),(F(9,10),F(3,4))):
    d=(a-b)*(1-a*b)/(a*(1-b*b))
    R=s.Matrix(N,N,lambda i,j:b**abs(int(i)-int(j)))
    det=(s.eye(N)-d*R).det()
    target=(b/a)**N*(1+(a-b)**2/(1-b*b)*(1-a**(2*N))/(1-a*a)) # normalized ratio
    assert det==target
    x,y=a**N,b**N; A=(1-x*y)/(1-y*y);D=(x-y)/(1-y*y)
    ws=[a**k-A*b**k-D*b**(N-k)for k in range(N+1)]
    assert ws[0]==ws[-1]==0 and all(w>0 for w in ws[1:-1])
    for k in range(1,N):assert b**(-2*k)+b**(-2*(N-k))<1+b**(-2*N)
# 091 exact Hardy norm rational geometric cases: p(z)=(1−z)^N.
# Rational power-series recurrence, solve finite discrete Lyapunov equation for infinite tail.
def poly_mul(a,b):return [sum(a[i]*b[j]for i in range(len(a))for j in range(len(b))if i+j==k)for k in range(len(a)+len(b)-1)]
def hnorm(num,den):
    n=len(den)-1
    fs=[]
    for k in range(n+1):
        fs.append((num[k]if k<len(num)else 0)-sum(den[j]*fs[k-j]for j in range(1,min(k,n)+1)))
    T=s.zeros(n)
    for j in range(n):T[0,j]=-den[j+1]
    for j in range(1,n):T[j,j-1]=1
    state=s.Matrix(list(reversed(fs[1:])))
    # norm of all positive coefficients: first n-1 separately, then state first coordinate
    W=s.eye(n*n)-s.kronecker_product(T.T,T.T)
    target=s.zeros(n*n,1);target[0]=1
    G=s.Matrix(n,n,list(W.inv()*target))
    return fs[0]**2+sum(x*x for x in fs[1:-1])+(state.T*G*state)[0]
for N in range(1,5):
 for signs in (tuple([1]*N),tuple((-1)**i for i in range(N))):
    p=[F(1)]
    for v in signs:p=poly_mul(p,[1,-v])
    a,b=F(3,4),F(1,2); den=[p[k]*b**k for k in range(N+1)]
    num=[p[k]*a**k for k in range(N+1)]
    x,y=a**N,b**N;A=(1-x*y)/(1-y*y);D=(x-y)/(1-y*y)
    er=[p[k]*(a**k-A*b**k-D*b**(N-k))for k in range(N+1)]
    assert hnorm(num,den)==1+(x-y)**2/(1-y*y)+hnorm(er,den)
    fn=[F(k,N)*den[k]for k in range(N+1)]
    rr=[fn[k]+y*y/(1-y*y)*den[k]-p[-1]*y/(1-y*y)*den[N-k]for k in range(N+1)]
    assert hnorm(fn,den)==y*y/(1-y*y)+hnorm(rr,den)
print("Toeplitz ratios and exact radial/Abel Hardy norm identities PASS",flush=True)
# 092 symbolic alternating clock positive Abel remainder.
z,c=s.symbols('z c',real=True)
expr=(z/(1-z)-(z*c+z*z)/(1+2*z*c+z*z))/2-z*z/(1-z*z)
target=z*(1-z)*(1-c)/(2*(1+z)*(1+2*z*c+z*z))
assert s.factor(expr-target)==0
# Deleted clock exact rational Abel formula at r rational; direct geometric decomposition.
for N in range(2,11):
 for r in (F(1,2),F(3,4)):
    L=F(1,N*N)*r*r/(1-r*r)+(1-F(1,N*N))*r**(2*(N+1))/(1-r**(2*(N+1)))
    assert L>r**(2*N)/(1-r**(2*N))
# exact Fourier minorant convolution symbolic integration t in (0,1)
t,u,s0=s.symbols('t u s',positive=True)
integral=s.integrate((1+u)*s.exp(-2*s0*(t-u)),(u,-1,0))+s.integrate((1-u)*s.exp(-2*s0*(t-u)),(u,0,t))+s.integrate((1-u)*s.exp(-2*s0*(u-t)),(u,t,1))
H=s.exp(-2*s0*t)-s0*s0/s.sinh(s0)**2*integral
target=(s.sinh(2*s0*(1-t))-2*s0*(1-t))/(2*s.sinh(s0)**2)
assert s.simplify((H-target).rewrite(s.exp))==0
# F4 independent symbolic expansion of F2 at scale alpha=m/N.
a,x=s.symbols('a x',positive=True)
N=1/x;m=a/x
Fscaled=2*m*((N+5)*m*(m+1)-(N+2)*(N+3))/((N+1)*(N+2)*(N+3)*(m+2))
assert s.simplify(s.limit(Fscaled,x,0)-2*a*a)==0
assert s.simplify(s.limit((Fscaled-2*a*a)/x,x,0)+2*(a*a+a+1))==0
# Independently enumerate exact sphere pairings for arbitrary pair-symmetric complex tensors.
for N in (2,3):
    idx=list(product(range(N),repeat=2))
    def H(a,b,c,d):
        l=a*N+b;r=c*N+d
        i,j=sorted((l,r))
        return s.Integer((i+3*j+2)%7-3)+s.I*((2*i+j+1)%5-2)
    norm=lambda x:s.expand(x*s.conjugate(x))
    E=sum(norm(H(a,b,c,d)) for a,b,c,d in product(range(N),repeat=4))
    K=s.expand(sum(H(a,b,c,d)*s.conjugate(H(c,b,a,d)) for a,b,c,d in product(range(N),repeat=4)))
    T={(c,d):sum(H(a,a,c,d)for a in range(N))for c,d in idx}
    S={(b,c):sum(H(a,b,c,a)for a in range(N))for b,c in idx}
    J=sum(norm(T[c,d]+S[d,c])for c,d in idx)
    A=sum(T[a,a]for a in range(N)); B=sum(S[a,a]for a in range(N)); Z=norm(A+B)
    fourth=0
    for perm in permutations(range(4)):
        for pos in product(range(N),repeat=4):
            a,c,f,h=pos; b,d,e,g=[pos[i]for i in perm]
            fourth+=H(a,b,c,d)*s.conjugate(H(e,f,g,h))
    assert s.expand(fourth)==2*E+2*K+4*J+Z
    third=0
    for perm in permutations(range(3)):
        for pos in product(range(N),repeat=3):
            a,c,h=pos;d,e,g=[pos[i]for i in perm]
            for b in range(N):third+=H(a,b,c,d)*s.conjugate(H(e,b,g,h))
    assert s.expand(third)==E+K+J
# CUE low Abel mode expansion exact symbolic series.
I=(s.sinh(2*s0)-2*s0-s.Rational(4,3)*s0**3)/(8*s0**2*s.sinh(s0)**2)
assert s.series(I,s0,0,7).removeO()==s0/30-s0**3/126+19*s0**5/14175
print("Positive Abel minorant/clock and Gaussian first-moment expansion PASS",flush=True)

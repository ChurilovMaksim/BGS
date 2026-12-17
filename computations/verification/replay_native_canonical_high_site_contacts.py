"""Exact finite fixtures for the canonical high synchronous-contact cutoff.

No floats, randomness, optional libraries or assert statements. This checks the
marker coefficients, finite synthetic chirps, and rational envelope arithmetic;
the original-map asymptotic estimate is proved separately, not sampled here.
"""
from fractions import Fraction as F
from math import factorial

def ck(ok, label):
    if not ok:
        raise ArithmeticError(label)

def add(x,y): return (x[0]+y[0],x[1]+y[1])
def cj(x): return (x[0],-x[1])
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def sc(n,x): return (n*x[0],n*x[1])
Z=(0,0)
ONE=(1,0)
def gsum(xs):
    out=Z
    for x in xs: out=add(out,x)
    return out
def mm(A,B):
    BT=list(zip(*B))
    return [[gsum(mul(a,b) for a,b in zip(ar,bc) if a!=Z and b!=Z) for bc in BT] for ar in A]
def ma(A,B): return [[add(a,b) for a,b in zip(ar,br)] for ar,br in zip(A,B)]
def tr(A): return gsum(A[i][i] for i in range(len(A)))
def I(n): return [[ONE if a==b else Z for b in range(n)] for a in range(n)]
def O(n): return [[Z]*n for _ in range(n)]
def sub(A,rows,cols): return [[A[i][j] for j in cols] for i in rows]
def hh(v):
    d=sum(x*x for x in v)
    return [[((d if i==j else 0)-2*v[i]*v[j],0) for j in range(len(v))] for i in range(len(v))]
def adj(U): return [list(r) for r in zip(*[[cj(a) for a in u] for u in U])]
def word_fixture(config,M):
    v, w, phase, perm=config
    n=len(v); d=sum(x*x for x in v)*sum(x*x for x in w)
    U=mm(hh(v),hh(w))
    unit=((1,0),(0,1),(-1,0),(0,-1))
    U=[[mul(unit[phase[a]],U[perm[a]][b]) for b in range(n)] for a in range(n)]
    ck(mm(U,adj(U))==[[sc(d*d,x) for x in r] for r in I(n)],'Gaussian rational unitary')
    pairs=[(x,y) for x in range(n) for y in range(n)]
    P=[i for i,(x,y) in enumerate(pairs) if x==y]
    Q=[i for i,(x,y) in enumerate(pairs) if x!=y]
    V=[[mul(U[x][a],cj(U[y][b])) for a,b in pairs] for x,y in pairs]
    Pset=set(P)
    VP=[[x if i in Pset else Z for x in r] for i,r in enumerate(V)]
    VQ=[[x if i not in Pset else Z for x in r] for i,r in enumerate(V)]
    D=sub(V,Q,Q)
    B=sub(V,P,Q)
    C=sub(V,Q,P)
    ret=[O(n),sub(V,P,P)]
    BC=B
    for g in range(2,M+1):
        ret.append(mm(BC,C))
        BC=mm(BC,D)
    direct=[[I(n*n)]]
    for m in range(1,M+1):
        old=direct[-1]; new=[]
        for k in range(m+1):
            A=mm(VQ,old[k]) if k<m else O(n*n)
            if k: A=ma(A,mm(VP,old[k-1]))
            new.append(A)
        direct.append(new)
    rst=[I(n)]+[O(n) for _ in range(M)]
    positive=negative=nonzero=checks=0
    for k in range(1,M+1):
        out=[O(n) for _ in range(M+1)]
        for m in range(k,M+1):
            for g in range(1,m-k+2): out[m]=ma(out[m],mm(ret[g],rst[m-g]))
            a=tr(direct[m][k]); b=tr(out[m])
            ck(sc(k,a)==sc(m,b) and a[1]==0 and b[1]==0,'exact signed m/k identity')
            checks+=1;nonzero+=a[0]!=0;positive+=a[0]>0;negative+=a[0]<0
        rst=out
    for m in range(1,M+1):
        Dm=I(len(Q))
        for _ in range(m): Dm=mm(Dm,D)
        ck(tr(Dm)==tr(direct[m][0]),'zero visit compression')
    return checks,nonzero,positive,negative

configs=[
    ((1,2,1),(1,1,3),(0,1,3),(1,2,0)),
    ((2,1,2),(1,2,-1),(1,0,2),(0,2,1)),
    ((1,2,3),(1,1,1),(0,2,1),(2,1,0)),
    ((1,1,2),(2,1,1),(1,2,3),(0,1,2)),
    ((1,2,0,1),(2,0,1,1),(0,1,2,3),(1,2,3,0)),
    ((1,1,3,2),(1,-2,1,1),(2,1,3,0),(0,3,1,2)),
]
sumfix=[sum(xs) for xs in zip(*(word_fixture(c,10) for c in configs))]
ck(sumfix[3]>0 and sumfix[2]>0,'nonvacuous signed fixtures')
print('actual Gaussian rational adjoints: marker / nonzero / positive / negative',sumfix)

def chirp_fixture(q):
    ell=(q+1)//2
    sq={x*x%q for x in range(q)}
    d=next(a for a in range(2,q) if a not in sq)
    def fm(x,y): return ((x[0]*y[0]+d*x[1]*y[1])%q,(x[0]*y[1]+x[1]*y[0])%q)
    def fp(x,k):
        v=(1,0)
        for _ in range(k): v=fm(v,x)
        return v
    a,b=next((a,b) for a in range(q) for b in range(1,q)
        if (a*a-d*b*b)%q==1 and fp((a,b),ell)==(1,0)
          and all(fp((a,b),j)!=(1,0) for j in range(1,ell)))
    ck(all(fp((a,b),j)[1]!=0 for j in range(1,ell)),'odd anisotropic rotations')
    u=pow(2*d*b%q,-1,q)
    ex=[[(u*(a*x*x-2*x*y+a*y*y))%q for y in range(q)] for x in range(q)]
    # Work in Z[X]/(X^q−1); compare cyclotomic values modulo (1+...+X^(q−1)).
    def equiv(x,y): return len({a-b for a,b in zip(x,y)})==1
    def abs_sq(x):
        return [sum(x[j]*x[(j+k)%q] for j in range(q)) for k in range(q)]
    K=[[[int(e==ex[x][y]) for e in range(q)] for y in range(q)] for x in range(q)]
    count=0
    for j in range(1,ell+1):
        if j<ell:
            for x in range(q):
                for y in range(q):
                    ck(equiv(abs_sq(K[x][y]),[q**(j-1)]+[0]*(q-1)),'exact chirp flatness')
                    count+=1
        else:
            ck(equiv(abs_sq(K[0][0]),[q**ell]+[0]*(q-1)),'scalar phase modulus')
            for x in range(q):
                for y in range(q):
                    ck(equiv(K[x][y], K[0][0] if x==y else [0]*q),'period scalar')
                    count+=1
        if j==ell: break
        B=[[[0]*q for _ in range(q)] for _ in range(q)]
        for x in range(q):
            for z in range(q):
                for y in range(q):
                    a=ex[x][z]
                    for e,val in enumerate(K[z][y]): B[x][y][(a+e)%q]+=val
        K=B
    return count
fc=[chirp_fixture(q) for q in (5,13,17)]
print('exact cyclotomic chirp entries q=5,13,17:',fc)

# Kernel estimates for f(t)=t w(t) exp(t), w(t)=16(1−4|t−3/2|)^2_+.
e2=sum(F(2**j,factorial(j)) for j in range(13))
e2+=F(2**13,factorial(13))/(1-F(2,14))
ck(e2<8,'rigorous e^2 ceiling')
h0=F(7,4)*16
h1=16+F(7,4)*128
h2=2*128+F(7,4)*512
jump=F(3,2)*256
tv=e2*(F(1,2)*(h0+2*h1+h2)+jump)
ck(tv<10000,'damped slope total variation')
ck(F(16)*2*F(1,4)*F(1,3)==F(8,3),'canonical integral')
def w(t): return 16*max(0,1-4*abs(t-F(3,2)))**2
for N,ell in [(125,3),(13**3,7),(17**3,9)]:
    K=N//(2*ell)
    H=sum(w(F(m,N))*(1+(N-1)*ell*(m%ell==0))
          for m in range((5*N+3)//4,(7*N)//4+1))/N**2
    ck(abs(H-F(8,3))< F(64*ell,N),'canonical tensor-tail Riemann fixture')
print('exact rational guards: TV(f-prime) < 10000, tent integral 8/3, three collapsed high tails')

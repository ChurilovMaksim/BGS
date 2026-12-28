"""Finite exact arithmetic checks for the spectral non-isolation packet.

None of these checks asserts a Sine limit, Dirac operator theorem, or native
growth. Standard library only. Assertions are not allowed to vanish.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as Q
import itertools
import math
import random


# Gaussian rational arithmetic; never invoke floating-point linear algebra.
class G:
    __slots__ = ("x", "y")
    def __init__(self, x=0, y=0):
        if isinstance(x, G):
            self.x, self.y = x.x, x.y
        else:
            self.x, self.y = Q(x), Q(y)
    def __add__(self, w):
        w = G(w)
        return G(self.x+w.x, self.y+w.y)
    __radd__=__add__
    def __neg__(self): return G(-self.x,-self.y)
    def __sub__(self,w): return self+-G(w)
    def __rsub__(self,w): return G(w)+-self
    def __mul__(self,w):
        w=G(w); return G(self.x*w.x-self.y*w.y,self.x*w.y+self.y*w.x)
    __rmul__=__mul__
    def star(self): return G(self.x,-self.y)
    def sq(self): return self.x*self.x+self.y*self.y
    def __truediv__(self,w):
        w=G(w); u=self*w.star(); r=w.sq()
        return G(u.x/r,u.y/r)
    def __eq__(self,w):
        w=G(w); return self.x==w.x and self.y==w.y
    def __bool__(self): return bool(self.x or self.y)
    def __pow__(self,n):
        if n<0:return self.star()**(-n)  # only applied to unit nodes
        a=self; v=G(1)
        while n:
            if n&1:v=v*a
            a=a*a; n//=2
        return v

def roots_poly(Z):
    c=[G(1)]
    for z in Z:
        new=[G() for _ in range(len(c)+1)]
        for k,a in enumerate(c):
            new[k]-=z*a;new[k+1]+=a
        c=new
    return c

def ev(c,z):
    a=G()
    for b in reversed(c):a=a*z+b
    return a

def inverse(x):
    n=len(x); b=[list(row)+[G(int(i==j)) for j in range(n)] for i,row in enumerate(x)]
    for j in range(n):
        k=next(k for k in range(j,n) if b[k][j]);b[j],b[k]=b[k],b[j]
        p=b[j][j];b[j]=[t/p for t in b[j]]
        for k in range(n):
            if k!=j and b[k][j]:
                p=b[k][j];b[k]=[u-p*v for u,v in zip(b[k],b[j])]
    return [row[n:] for row in b]

def trace(M):return sum(M[i][i] for i in range(len(M)))

def unit(s):
    s=Q(s);return G((1-s*s)/(1+s*s),2*s/(1+s*s))

def gram(TZ,n):
    return [[sum((a.star()*b)**k for k in range(n))/n for b in TZ] for a in TZ]

def run():
    rng=random.Random(743291)
    arrays=[]
    for n in range(2,8):
        for h in range(3):
            s=sorted(rng.sample(range(-24,28),n))
            arrays.append([unit(Q(v,7+h)) for v in s])
    arrays += [[G(1),G(0,1),G(-1),G(0,-1)], [G(1),unit(Q(1,10**5)),G(-1),G(0,-1)]]
    cards=local=cancels=moment=0
    for Z in arrays:
        n=len(Z)
        assert all(z.sq()==1 for z in Z) and all(Z[i]!=Z[j] for i in range(n) for j in range(i))
        P=roots_poly(Z); QQ=[roots_poly(Z[:j]+Z[j+1:]) for j in range(n)]; Dp=[ev(QQ[j],Z[j]) for j in range(n)]
        rr=[Q(1)/w.sq() for w in Dp]; S=sum(rr); pp=[w/S for w in rr]
        assert sum(Z[j]**(n-1)/Dp[j] for j in range(n))==1 and n*S>=1
        L=[[v/Dp[j] for v in QQ[j]] for j in range(n)]
        for j in range(n):
            for i,z in enumerate(Z):
                assert ev(L[j],z)==int(i==j);cards+=1
        G0=gram(Z,n); H=inverse(G0)
        for j in range(n):
            assert H[j][j]==n*sum(v.sq() for v in L[j])
            for size in range(1,n):
                ids=[(j+a)%n for a in range(size)]
                sub=[[G0[a][b] for b in ids] for a in ids]
                d1=inverse(sub)[0][0]
                assert d1.y==0 and 1<=d1.x<=H[j][j].x
                local+=1
        T=[[sum(pp[j]*Z[j]**(a-b) for j in range(n)) for b in range(n)] for a in range(n)]
        h=trace(inverse(T))/n
        eb=sum(Q((2*k-n)**2,4)*v.sq() for k,v in enumerate(P))
        assert h==sum(H[j][j]/pp[j] for j in range(n))/(n*n)==2*S*eb/n
        assert h.y==0 and h.x>=1
        if n>=3:
            assert h.x>=n*S*(1+Q((n-2)**2,n*n)*sum(Z).sq())
        assert sum(sum(v.sq() for v in Qj) for Qj in QQ)==2*eb
        # Exact integrand cancellation in the CUE Palm insertion identity.
        vd=math.prod((a-b).sq() for j,a in enumerate(Z) for b in Z[:j])
        for j in range(n):
            zz=Z[:j]+Z[j+1:]
            minor=math.prod((a-b).sq() for k,a in enumerate(zz) for b in zz[:k])
            assert rr[j]*vd==minor;cancels+=1
        # Finite direct numeric adversaries: clock and rare near-collision.
        if n==4 and Z[0]==G(1) and Z[2]==G(-1):
            if Z[1]==G(0,1):assert h==1 and all(H[j][j]==1 for j in range(n))
            else:assert h.x>10**7 and H[0][0].x>10**7
    # Coefficient norms of CUE via explicit Laurent-polynomial orthogonality:
    # e_k times Vandermonde is a single alternating determinant. Check
    # all cancellations as multivariate integer polynomial coefficients.
    for n in range(1,7):
        perms=list(itertools.permutations(range(n)))
        def parity(p):return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        for k in range(n+1):
            coeff={}
            for p in perms:
                sg=parity(p)
                for S in itertools.combinations(range(n),k):
                    x=tuple(v+int(i in S) for i,v in enumerate(p))
                    coeff[x]=coeff.get(x,0)+sg
            nz={x:v for x,v in coeff.items() if v}
            assert len(nz)==math.factorial(n) and sum(v*v for v in nz.values())==math.factorial(n)
            target=tuple(t for t in range(n+1) if t!=n-k)
            assert all(tuple(sorted(t))==target for t in nz);moment+=1
    for n in range(1,301):
        raw=sum(Q((2*k-n)**2,4)*(1 if k in (0,n) else 2) for k in range(n+1))
        assert 2*raw/n==Q(n*n+2,3)
    assert Q((48612+49788)*10,161)-Q(24*10,159)>6100
    print("PASS exact arrays",len(arrays),"cardinal evaluations",cards,"local-to-all monotonicities",local,"CUE cancelled minors",cancels,"exact exterior alternants",moment,"Haar means",300)
    print("No asymptotic or external theorem was inferred from these finite cases.")

if __name__=="__main__":run()

"""Exact finite controls: compressed Jacobi log and joint clock weights."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product, permutations

def require(v,label):
    if not v:raise RuntimeError(label)
def mul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return sum(A[i][i] for i in range(len(A)))
def powers(A,n):
    p=[[[F(i==j) for j in range(len(A))] for i in range(len(A))]]
    for _ in range(n):p.append(mul(p[-1],A))
    return p
def sm(a,b,n):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(n+1)]
def det_series(G,n):
    out=[F(0)]*(n+1)
    for p in permutations(range(len(G[0]))):
        a=[F(1)]+[F(0)]*n
        for i,j in enumerate(p): a=sm(a,[H[i][j] for H in G],n)
        e=(-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
        out=[x+e*y for x,y in zip(out,a)]
    return out
def formal_test():
    Y=[[F(i==j)-F(2*a*b,30) for j,b in enumerate((1,2,3,4))] for i,a in enumerate((1,2,3,4))]
    n=10; yp=powers(Y,n)
    for p in (1,2,3):
        C=[[[U[i][j] for j in range(p)] for i in range(p)] for U in yp]
        B=[row[p:] for row in Y[p:]]
        bp=powers(B,n)
        g=det_series(C,n)
        z=[F(0)]*(n+1)
        for j in range(1,n+1):z[j]=j*g[j]-sum(g[i]*z[j-i] for i in range(1,j))
        require(all(z[j]==tr(yp[j])-tr(bp[j]) for j in range(1,n+1)),'Jacobi coefficients')
    print('30 exact compressed Jacobi coefficients')

def clock_test():
    Aj=(((2,1),(-1,3)),((0,4),(1,-2)))
    s=F(3,5);weight=F(2,7)
    for h in range(1,5):
        seq=list(product(range(2),repeat=h))
        allc=defaultdict(int);noc=defaultdict(int);meet=defaultdict(int)
        for x,y in product(seq,repeat=2):
            for m,p in product(seq,repeat=2):
                v=1
                for j in range(h):
                    v*=Aj[m[j]][x[j]][x[(j+1)%h]]*Aj[p[j]][y[j]][y[(j+1)%h]]
                mp,mm=h+sum(m),h+sum(p)
                allc[mp-mm,mp]+=v
                if all(a!=b for a,b in zip(x,y)):noc[mp-mm,mp]+=v
                elif mp==mm:meet[mp]+=v
        left=weight**h*sum(v*s**m for m,v in meet.items())
        right=weight**h*sum((allc[0,m]-noc[0,m])*s**m for m in range(h,2*h+1))
        require(left==right,'joint clock equality')
        print(f'h={h}: joint exact contact contribution {left}')

if __name__=='__main__':formal_test();clock_test()

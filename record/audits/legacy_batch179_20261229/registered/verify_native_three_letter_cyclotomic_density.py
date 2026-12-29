"""Independent exact regressions for the K=3 striped physical edge certificate.

Odd split fields replay the literal physical matrices, including raw aliases;
a separate polynomial calculation in F_2[X]/Phi_N then checks the universal
separation certificate without trying to reduce any kick denominator at 2.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from functools import cache
from math import isqrt


def field(n):
    p=4*n+1
    while p==5 or any(p%i==0 for i in range(2,isqrt(p)+1)):
        p+=4*n
    ds=[d for d in range(1,n) if n%d==0]
    g=next(t for t in range(2,p) if pow(t,n,p)==1 and all(pow(t,d,p)!=1 for d in ds))
    ii=next(t for t in range(2,p) if t*t%p==p-1)
    return p,[pow(g,i,p) for i in range(n)],ii


def physical(n,b):
    p, e, ii = field(n)
    v, h, i8=pow(2,-1,n), n//3, pow(8,-1,n)
    grid=range(n)
    def phase(t): return e[t%n]
    def q(a,k): return a*pow(k,-1,p)%p
    def cs(t): return q(phase(t)+phase(-t),2)
    def sn(t): return q(phase(t)-phase(-t),2*ii)
    def r(t): return (1-cs(7*t))*(1+cs(t))%p
    def f(t): return (2*phase(t)-2*phase(7*t)-phase(-8*t))%p
    def mat(func): return [[func(i,j)%p for j in grid] for i in grid]
    def mul(A,B):
        cols=list(zip(*B))
        return [[sum(a*b for a,b in zip(row,col))%p for col in cols] for row in A]
    def com(A,B):
        ab,ba=mul(A,B),mul(B,A)
        return mat(lambda i,j:ab[i][j]-ba[i][j])
    def kick(i,j):
        if i==j:
            return cs(7*i)+q(r(i),10)+q(r(i)*sn(i),100)-q(1,10)
        for a in (1,-1):
            if j==(i+a)%n:
                return q((-3-4*a*ii)*r(i+a*v),1000)
        return 0
    A=mat(kick)
    def bare(i,j): return -i8*(3*i*i-2*i*j+3*j*j)
    P=mat(lambda i,j:phase(bare(i,j)+b*j))
    Pi=mat(lambda i,j:q(phase(-bare(j,i)-b*i),n))
    D=mat(lambda i,j:phase(h*i) if i==j else 0)
    W=mul(P,mul(D,Pi)); assert W==mat(lambda i,j:phase(3*h*(i+4*h*v)) if j==(i+4*h)%n else 0)
    # Ad_{T(a,d)} and hence the actual scalar-relator jet in position space.
    def adj(A,a,d):
        return mat(lambda i,j:phase(d*(i-j))*A[(i+a)%n][(j+a)%n])
    DA=adj(A,0,h)
    Y=mat(lambda i,j:DA[i][j]-A[i][j])
    WY=adj(Y,4*h,3*h)
    J=mat(lambda i,j:WY[i][j]-Y[i][j])
    def project(u,w):
        V=mat(lambda i,j:0)
        for k in range(3):
            for l in range(3):
                M=adj(adj(J,0,h*l),4*h*k,3*h*k)
                c=q(phase(-h*(u*k+w*l)),9)
                V=mat(lambda i,j:V[i][j]+c*M[i][j])
        return V
    matrices={}
    for a,d in ((1,1),(1,-1),(-1,1)):
        u,w=(4*d-3*a)%3,(-a)%3
        c=(phase(h*u)-1)*(phase(h*w)-1)*q(-3-4*a*ii,4000)%p
        assert c
        V=project(u,w)
        V=mat(lambda i,j:q(V[i][j],c))
        assert V==mat(lambda i,j:f(d*(i+a*v)) if j==(i+a)%n else 0)
        matrices[a,d]=V
    ap,minus_star=matrices[1,1],matrices[-1,1]
    # In a split odd field the arithmetic adjoint also inverts roots, not
    # merely a matrix transpose. The (-1,1) stripe is A_-^* with this convention.
    L=com(ap,minus_star)
    F=[f(i+v) for i in grid]
    assert L==mat(lambda i,j:F[i]**2-F[(i-1)%n]**2 if i==j else 0)
    lamb=[(2*F[i]**2-F[(i-1)%n]**2-F[(i+1)%n]**2)%p for i in grid]
    assert com(L,ap)==mat(lambda i,j:lamb[i]*F[i] if j==(i+1)%n else 0)
    return p


def divrem(a,b):
    assert b
    q=0
    while a and a.bit_length()>=b.bit_length():
        d=a.bit_length()-b.bit_length()
        a^=b<<d; q ^= 1<<d
    return q,a


def polydiv_exact(a,b):
    q,r=divrem(a,b)
    assert r==0
    return q


@cache
def cyclo(n):
    f=(1<<n)^1
    for d in range(1,n):
        if n%d==0:
            f=polydiv_exact(f,cyclo(d))
    return f


def poly_gcd(a,b):
    while b:
        a,b=b,divrem(a,b)[1]
    return a


def char_two(n):
    phi=cyclo(n); half=pow(2,-1,n)
    def power(k): return divrem(1<<(k%n),phi)[1]
    def mul(a,b):
        t=0
        while b:
            if b&1: t^=a
            a<<=1; b>>=1
        return divrem(t,phi)[1]
    # Directly reduce the signed integer polynomial 2z-2z^7-z^-8.
    def f(j):
        return power(j+half)^power(j+half)^power(7*(j+half))^power(7*(j+half))^power(-8*(j+half))
    F=[f(j) for j in range(n)]
    sq=[mul(t,t) for t in F]
    lam=[sq[(j-1)%n]^sq[(j+1)%n] for j in range(n)]
    c=power(16)^power(-16)
    assert poly_gcd(c,phi)==1
    assert all(lam[j]==mul(c,power(-16*(j+half))) for j in range(n))
    assert len(set(lam))==n and all(F)
    assert all(poly_gcd(val,phi)==1 for val in F)
    # Distinct after evaluation at EVERY primitive N-th root in characteristic 2,
    # stronger than non-equality as polynomial residue classes in the product ring.
    assert all(poly_gcd(lam[0]^lam[j],phi)==1 for j in range(1,n))
    # Omitting alias summands before reduction need not preserve characteristic-two edges.
    naive_one_frequency = power(half)^power(half)
    assert naive_one_frequency == 0 and F[0] != naive_one_frequency
    return phi.bit_length()-1


def main():
    for n,b in ((3,0),(3,2),(9,1),(15,2),(21,4),(27,7),(33,8),(45,12)):
        p=physical(n,b)
        print(f"PASS physical F_{p}: N={n}, b={b}, three actual Fourier projections and both brackets.")
    for n in range(3,520,6):
        char_two(n)
    print("PASS 87 odd dimensions divisible by 3 (3..519): exact cyclotomic characteristic-two separation.")
    print("Scope: finite raw and algebraic kernels, no positive uniform spectral gap or BGS claim.")


if __name__=="__main__":
    main()

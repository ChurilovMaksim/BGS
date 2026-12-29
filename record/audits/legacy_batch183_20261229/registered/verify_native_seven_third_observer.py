"""Finite exact native stripes, joint fibres, determinant quotient and third Cartan checks."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import deque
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


def physical(n):
    p,e,ii=field(n)
    v,h=pow(2,-1,n),n//7
    g=range(n)
    def E(t):return e[t%n]
    def F(a,n):return a*pow(n,-1,p)%p
    def cs(t):return F(E(t)+E(-t),2)
    def sn(t):return F(E(t)-E(-t),2*ii)
    def r(t):return (1-cs(7*t))*(1+cs(t))%p
    def mat(f):return [[f(i,j)%p for j in g] for i in g]
    def mul(A,B):
        cols=list(zip(*B))
        return [[sum(a*b for a,b in zip(row,col))%p for col in cols] for row in A]
    def minus(A,B):return mat(lambda i,j:A[i][j]-B[i][j])
    def kick(i,j):
        if i==j:return cs(7*i)+F(r(i),10)+F(r(i)*sn(i),100)-F(1,10)
        for a in (1,-1):
            if j==(i+a)%n:return F((-3-4*a*ii)*r(i+a*v),1000)
        return 0
    def adj(A,a,d):return mat(lambda i,j:E(d*(i-j))*A[(i+a)%n][(j+a)%n])
    A=mat(kick)
    Y=minus(adj(A,0,h),A); J=minus(adj(Y,4*h,3*h),Y)
    def project(a,d):
        u,w=(4*d-3*a)%7,(-a)%7
        R=mat(lambda i,j:0)
        for k in range(7):
            for l in range(7):
                m=adj(adj(J,0,h*l),4*h*k,3*h*k)
                c=F(E(-h*(u*k+w*l)),49)
                R=mat(lambda i,j:R[i][j]+c*m[i][j])
        return R
    def normalize(a,d):
        u,w=(4*d-3*a)%7,(-a)%7
        fac=(E(h*u)-1)*(E(h*w)-1)*F(-3-4*a*ii,1000*(2 if d==0 else 4))%p
        R=project(a,d)
        R=mat(lambda i,j:F(R[i][j],fac))
        def amplitude(i):
            t=i+a*v
            return E(d*t)*(2-E(7*t)-E(-7*t))
        assert R==mat(lambda i,j:amplitude(i) if j==(i+a)%n else 0)
        return R
    pos=normalize(1,0); neg=normalize(-1,0)
    zpos=normalize(1,1); zneg=normalize(-1,-1)
    for k,Y,Z in ((0,pos,neg),(1,zpos,neg),(-1,pos,zneg)):
        diag=minus(mul(Y,Z),mul(Z,Y))
        def f(i):
            t=i+v
            return E(k*t)*(2-E(7*t)-E(-7*t))**2
        assert diag==mat(lambda i,j:f(i)-f(i-1) if i==j else 0)
        B=minus(mul(diag,pos),mul(pos,diag))
        assert B==mat(lambda i,j:(2*f(i)-f(i+1)-f(i-1))*pos[i][j])
    assert sum(pos[i][(i+1)%n]==0 for i in g)==7
    return p


def divrem(a,b):
    q=0
    while a and a.bit_length()>=b.bit_length():
        d=a.bit_length()-b.bit_length()
        a^=b<<d; q^=1<<d
    return q,a


def gcd(a,b):
    while b:a,b=b,divrem(a,b)[1]
    return a


@cache
def cyclo(n):
    p=(1<<n)^1
    for d in range(1,n):
        if n%d==0:
            p,rem=divrem(p,cyclo(d)); assert rem==0
    return p


def fibres(n):
    phi=cyclo(n); half=pow(2,-1,n)
    def power(k):return divrem(1<<(k%n),phi)[1]
    def mixed(j,k):
        # z^k g(z)^2 in char 2 has exponents k+-14; compute second difference directly.
        return (power((j+half-1)*(k+14))^power((j+half-1)*(k-14))
                ^power((j+half+1)*(k+14))^power((j+half+1)*(k-14)))
    vals=[tuple(mixed(j,k) for k in (0,1,-1)) for j in range(n)]
    collision_pairs=0
    for i in range(n):
        collision=[]
        for j in range(n):
            if i==j:continue
            g=phi
            for x,y in zip(vals[i],vals[j]):
                g=gcd(g,x^y)
                if g==1:break
            if g!=1:
                if (i+half)%(n//7) and (j+half)%(n//7):
                    # On a real two-edge residue collision both stripes are needed;
                    # their 2x2 determinant is g_i*g_j*(z_j-z_i), a unit at that root.
                    for candidate in (power(7*(i+half))^power(-7*(i+half)),
                                      power(7*(j+half))^power(-7*(j+half)),
                                      power(i+half)^power(j+half)):
                        assert gcd(g,candidate)==1
                collision.append(g);collision_pairs+=1
        # A nontrivial common factor would yield 3 distinct labels with equal
        # triple at some primitive root. Checking shared components is stronger
        # than only inspecting equality as vectors modulo the product Phi_N.
        for j,g in enumerate(collision):
            assert all(gcd(g,k)==1 for k in collision[:j])
    assert gcd(power(14)^power(-14),phi)==1
    assert gcd(power(15)^power(-15)^power(13)^power(-13),phi)==1
    return collision_pairs//2


def quotient(h):
    n=7*h; v=pow(2,-1,n)
    I=[[(j*h-v+t)%n for t in range(1,h+1)] for j in range(7)]
    b0=[sum(3*(y-4*h+4*h*v) for y in row)%7 for row in I]
    b1=[sum(row)%7 for row in I]
    zero=(0,(0,)*7); generators=((-4%7,tuple(b0)),(0,tuple(b1)))
    def product(g,f):
        t,a=g; s,b=f
        return (t+s)%7,tuple((b[j]+a[(j+s)%7])%7 for j in range(7))
    d,e=generators
    assert product(d,e)==product((0,(4*h*h%7,)*7),product(e,d))
    seen={zero}; pending=deque([zero])
    while pending:
        t=pending.popleft()
        for u in generators:
            w=product(t,u)
            if w not in seen:
                seen.add(w);pending.append(w)
    assert len(seen)==(7 if h%7==0 else 343)
    for x in seen:
        val=zero
        for _ in range(7):val=product(val,x)
        assert val==zero
    return len(seen)


def cartan(h):
    n=7*h
    def wt(i,j):
        v=[int(k==i)-int(k==j) for k in range(n)]
        return tuple(v[k]-v[k//h*h+h-1] for k in range(n) if k%h!=h-1)
    keys={wt(i,j) for i in range(n) for j in range(n) if i!=j}
    return len(keys)==n*(n-1) and not any(all(t==0 for t in s) for s in keys)


def main():
    for n in (21,35,49,63):
        p=physical(n)
        print(f"PASS raw F_{p}: N={n}, 4 physical stripes, 3 diagonal brackets and edge derivatives.")
    for n in (21,35,49,63,77,91,105,119,133,147,189,245):
        coll=fibres(n)
        if n==63:assert coll==7
        print(f"PASS F2 cyclotomic N={n} all primitive-root triple fibres ≤2; {coll} possible pairs.")
    for h in (1,3,5,7,9,11,13,21,49):
        quotient(h)
    assert not cartan(1) and not cartan(2)
    assert all(cartan(h) for h in (3,5,7,9,11))
    print("PASS 9 determinant quotients (orders/exponents), 5 complete 3-date block Cartans, h=1,2 guards.")
    print("Scope: finite algebraic kernels, not a dimension-uniform spectral gap or BGS.")


if __name__=="__main__":
    main()

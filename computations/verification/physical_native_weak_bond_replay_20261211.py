#!/usr/bin/env python3
"""Cyclotomic integer words and interval-certified literal one/two-hop traces.
No numpy/mpmath/scipy. Native M, A bonds; fixed positive 10^-80; proof's
large-N clock estimates are analytic, not inferred from these finite cases.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import factorial

def cycadd(z,x,D,t=1,c=0):
    for k,v in x.items():
        h=(k+c)%D
        z[h]=z.get(h,0)+t*v
def mul(x,y,D):
    z={}
    for k,v in x.items():cycadd(z,y,D,v,k)
    return {k:v for k,v in z.items() if v}
def negfreq(x,D): return {(-k)%D:v for k,v in x.items()}
def mon(k,D): return {k%D:1}

# Fixed-point interval arithmetic with exact integer endpoints. pi by
# alternating Machin, elementary sin/cos with rational outward bounds.
DEN=10**62
def ceildiv(a,b):return -((-a)//b)
def enclose(a):return a.numerator*DEN//a.denominator,ceildiv(a.numerator*DEN,a.denominator)
def prod(a,b):
    v=[s*t for s in a for t in b]
    return min(v)//DEN,ceildiv(max(v),DEN)
def pl(a,b):return a[0]+b[0],a[1]+b[1]
def zz(a):return -a[1],-a[0]
def sc(a,t):
    v=[x*t for x in a];return min(v),max(v)
def div(a,t):return a[0]//t,ceildiv(a[1],t)
def atan_inv(n):
    v=sum((F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(90)),F())
    return enclose(v)[0],enclose(v+F(1,181*n**181))[1]
PI=pl(sc(atan_inv(5),16),sc(atan_inv(239),-4))
def sincos(k,d):
    k=(k+d//2)%d-d//2
    x=div(sc(PI,2*k),d);xx=prod(x,x)
    v=(DEN,DEN);w=x;cv=v;sv=w
    for j in range(1,46):
        v=div(zz(prod(v,xx)),(2*j-1)*2*j)
        w=div(zz(prod(w,xx)),2*j*(2*j+1))
        cv=pl(cv,v);sv=pl(sv,w)
    assert F(22,7)**91/factorial(91)<F(1,DEN)
    return (cv[0]-1,cv[1]+1),(sv[0]-1,sv[1]+1)
def evaluate(vector,D,den):
    re=(0,0);im=(0,0)
    for k,c in vector.items():
        e,f=sincos(k,D);re=pl(re,sc(e,c));im=pl(im,sc(f,c))
    return div(re,den),div(im,den)
def decimalbounds(b,places=11):
    q=10**places
    return (F(b[0]*q//DEN,q),F(ceildiv(b[1]*q,DEN),q))
def leading(N,m):
    assert m%2==0 and N%2 and N!=7
    D=4*N;h=pow(2,-1,N)
    s=(2*N+7)//14             # nearest integer to N/7
    x=(s-h)%N;y=(x+1)%N
    # r(s/N)=(2-zeta^(7s)-zeta^(-7s))*(2+zeta^s+zeta^(-s))/4.
    A={0:2};cycadd(A,mon(28*s,D),D,-1);cycadd(A,mon(-28*s,D),D,-1)
    G={0:2};cycadd(G,mon(4*s,D),D);cycadd(G,mon(-4*s,D),D)
    bnum=mul(mul(A,G,D),{0:-3,N:-4},D)
    bonds=[(x,y,bnum),(y,x,negfreq(bnum,D))]
    # Initial vectors e_x,e_y; multiply bare M whose entries are
    # cyclotomic monomials divided by sqrt(N). Keep the latter out front.
    inv8=pow(8,-1,N)
    exp=[[(-4*inv8*(3*i*i-2*i*j+3*j*j))%D for j in range(N)]for i in range(N)]
    v={k:[({0:1} if i==k else {})for i in range(N)] for k in (x,y)}
    power=[]
    for hstep in range(m+1):
        power.append({(a,b):v[b][a] for a in (x,y) for b in (x,y)})
        nv={}
        for k,vec in v.items():
            w=[{}for _ in range(N)]
            for i,j in ((i,j)for i in range(N)for j in range(N)):
                cycadd(w[i],vec[j],D,c=exp[i][j])
            nv[k]=w
        v=nv
    first={};second={}
    for i,j,B in bonds:
        term=mul(B,power[m][j,i],D)
        cycadd(first,term,D,N*m,N)     # i times N*m
        for k,l,C in bonds:
            for hstep in range(m):
                term=mul(mul(B,power[hstep][j,k],D),mul(C,power[m-hstep][l,i],D),D)
                cycadd(second,term,D,-N*N*m)
    firstparts=evaluate(first,D,4000*N**(m//2))
    secparts=evaluate(second,D,2*4000**2*N**(m//2))
    # For |z|=1 ||A_cut+zB||<4. One time-order expansion with total
    # mass mN*4*tau; Cauchy's coefficient bound on the same |z| circle.
    tau=F(1,10**80)
    bound1=N*(4*m*N)**2*tau # e^(4mN tau)<2 => tail <= x²
    bound2=F(N*(4*m*N)**3,3)*tau  # tail < x³/3
    for bound in (bound1,bound2): assert bound<F(1,DEN)
    # Both enclosures now apply to the FULL literal finite shells after
    # scaling by tau or tau², not only to a formal leading Taylor term.
    a=tuple(decimalbounds((u-1,v+1))for u,v in firstparts)
    b=tuple(decimalbounds((u-1,v+1))for u,v in secparts)
    return x,a,b

if __name__=="__main__":
    if not __debug__: raise RuntimeError("run without Python optimization")
    witness={(9,8):(1,10068,10069,10**6),
             (11,10):(0,-1193,-1192,10**6),
             (13,14):(0,-1269,-1268,10**6),
             (17,18):(0,-177739,-177737,10**6)}
    for (N,m),(axis,lo,hi,q) in witness.items():
        x,a,b=leading(N,m)
        assert F(lo,q)<b[axis][0]<=b[axis][1]<F(hi,q)
        def fmt(iv):
            u,v=iv
            def decimal(t):
                n=t*10**11;assert n.denominator==1
                n=n.numerator;sign="-" if n<0 else ""
                return f"{sign}{abs(n)//10**11}.{abs(n)%10**11:011d}"
            return "["+decimal(u)+","+decimal(v)+"]"
        print(f"N={N} m={m} marked native edge {x}->{(x+1)%N}:")
        print("  a1/tau   real",fmt(a[0]),"imag",fmt(a[1]))
        print("  a2/tau^2 real",fmt(b[0]),"imag",fmt(b[1]))
    # Geometry: exact rational distances to all zeros and graph support
    # for seven-cut and extended subsets, including modular representatives.
    checks=0
    for n in range(15,324,2):
        hh=pow(2,-1,n)
        for L in (1,2,3):
            def dist14(j): return min(min((14*j-k*n)%(14*n),(k*n-14*j)%(14*n))
                                      for k in (*range(0,14,2),7))
            marks={x for x in range(n) if dist14((x+hh)%n)<=14*L}
            S=marks|{(x+1)%n for x in marks}
            assert len(S)<=16*(2*L+2)
            for x in S:
                assert dist14((x+hh)%n)<=14*(L+1)
                assert dist14((x+hh-1)%n)<=14*(L+1)
            checks+=1
    print("exact modular weak-layer/support geometries:",checks)

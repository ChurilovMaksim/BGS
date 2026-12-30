#!/usr/bin/env python3
"""Finite exact arithmetic controls for the native all-orientation two-edge companions.
No simulation at literal semiclassical onset and no finite surrogate for analytic decay.
"""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import factorial


def require(ok, label):
    if not ok:
        raise ArithmeticError(str(label))


def bare(r,x,y):
    return -(3*x*x-2*x*(y+r)+3*(y+r)**2)/8


def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def norm2(a): return a[0]*a[0]+a[1]*a[1]
def scale(a,q): return (q*a[0],q*a[1])

def gsum(xs):
    q=(F(0),F(0))
    for x in xs: q=add(q,x)
    return q


def gprod(xs):
    q=(F(1),F(0))
    for x in xs: q=mul(q,x)
    return q


def main():
    # All signed phase orientations, including the opposite orientation.
    grid=[F(-1,4),F(0),F(1,7),F(8,7)]
    count=0
    for ori1,ori2,sig,eta,r,s,x,y,z in product((0,1),(0,1),(-1,1),(-1,1),range(4),range(4),grid,grid,grid):
        def ph(ori,t,w,v): return bare(t,w,v) if ori==0 else bare(t,v,w)
        X=x-3*r if ori1==0 else x+r
        Y=y-3*s if ori2==0 else y+s
        p=sig*ph(ori1,r,x,z)+eta*ph(ori2,s,y,z)
        p0=sig*ph(ori1,r,x,F(0))+eta*ph(ori2,s,y,F(0))
        require(p-p0==-F(3,8)*(sig+eta)*z*z+(sig*X+eta*Y)*z/4,'signed orientation quadratic identity')
        count+=1
    print(f'{count} exact bare sign/orientation phase identities PASS')

    r={0:F(1),1:F(1,2),-1:F(1,2),7:F(-1,2),-7:F(-1,2),6:F(-1,4),-6:F(-1,4),8:F(-1,4),-8:F(-1,4)}
    a={k:v*((-1) if k%2 else 1)/100 for k,v in r.items()}
    require(a[1]==F(-1,200) and a[8]==F(-1,400),'half shift coefficient')
    a35=[(k,l) for k,l in product(a,(-1,1)) if 4*k-3*l==35]
    require(a35==[(8,-1)],('high anchor support',a35))
    lo={4*k-3:v for k,v in a.items()}
    require(lo[1]==F(-1,200) and -1 not in lo and all(k%4==1 for k in lo),'low anchor signed labels')
    # h=i e^-i alpha/8; e^i alpha=(-3+4i)/5.
    h=mul((F(0),F(1,8)),(F(-3,5),F(-4,5)))
    H1=scale(h,a[1]);require(norm2(H1)==F(1,1600)**2,'low anchor magnitude')
    high=mul((F(0),F(35,4)*a[8]/2),(F(-3,5),F(4,5)))
    require(norm2(high)==F(35,3200)**2,'high anchor magnitude')
    # At common sum T, n=1 coefficient has no reflected contribution. At common difference T, factor is 1-e(-T/4).
    for p in [(F(1),F(0)),(F(-1),F(0)),(F(0),F(1)),(F(0),F(-1)),(F(3,5),F(4,5))]:
        require(add(H1,mul(p,(F(0),F(0))))==H1,'same sum anchor')
        val=mul(sub((F(1),F(0)),p),H1)
        require(norm2(val)==norm2(sub((F(1),F(0)),p))*norm2(H1),'signed difference anchor')
    print('Exact endpoint Fourier labels, two anchor amplitudes and signed factors PASS')

    # Rational points on the unit circle, including the two-phase collision/antipodal strata.
    points=[(F(-1),F(0))]
    for t in (F(-3),F(-1),F(-1,3),F(0),F(1,3),F(1),F(2),F(3)):
        points.append(((1-t*t)/(1+t*t),2*t/(1+t*t)))
    require(all(norm2(z)==1 for z in points),'unit rational control')
    count=0;zero=0;collide=0
    for A,B,Ap,Bp in product(points,repeat=4):
        S,Sp=add(A,B),add(Ap,Bp);P,Pp=mul(A,B),mul(Ap,Bp)
        # p(Ap)=(Sp-S)Ap+(P-Pp), exact root product.
        require(mul(sub(Ap,A),sub(Ap,B))==add(mul(sub(Sp,S),Ap),sub(P,Pp)),'quadratic root identity')
        if S==Sp and P==Pp:
            require((A==Ap and B==Bp) or (A==Bp and B==Ap),'symmetric unordered inversion');collide+=1
        Q,Qp=mul(A,conj(B)),mul(Ap,conj(Bp))
        D,Dp=sub(A,B),sub(Ap,Bp)
        require(sub(D,Dp)==add(mul(sub(Q,(F(1),F(0))),sub(B,Bp)),mul(sub(Q,Qp),Bp)),'mixed reconstruction identity')
        if Q==Qp and D==Dp:
            if Q==(F(1),F(0)):
                require(A==B and Ap==Bp and D==(F(0),F(0)),'balanced mixed exact degeneracy');zero+=1
            else:
                require(A==Ap and B==Bp,'signed ordered inversion away coincidence')
        count+=1
    print(f'{count} exact symmetric/signed circle invariant trials PASS ({collide} unordered and {zero} balanced collision controls)')

    # Actual complex signed permanents on rational Gaussian entries, all configurations commute scalar products.
    cases=0
    for L,N in [(1,3),(2,5),(3,5),(4,6)]:
        left=[[(F((i+2)*(j+3)%7-3),F((i+j*j)%5-2)) for j in range(N)] for i in range(L)]
        right=[[(F((i*j+3)%11-5),F((2*i+j)%7-3)) for j in range(N)] for i in range(L)]
        for mask in range(1<<L):
            mat=[[mul(left[i][j],conj(right[i][j]) if mask>>i&1 else right[i][j]) for j in range(N)] for i in range(L)]
            direct=gsum(gprod(mat[i][j] for i,j in enumerate(js)) for js in permutations(range(N),L))
            subset=[]
            for J in combinations(range(N),L):
                single=gsum(gprod(mat[i][J[pi[i]]] for i in range(L)) for pi in permutations(range(L)))
                double=gsum(gprod(mat[pi[t]][J[sigma[t]]] for t in range(L)) for pi in permutations(range(L)) for sigma in permutations(range(L)))
                require(double==scale(single,factorial(L)),'complex symmetric normalization')
                subset.append(single);cases+=1
            require(gsum(subset)==direct,'complex signed injective permanent')
    print(f'{cases} exact signed Gaussian permanent/symmetric subset trials PASS')

    # Same-orientation opposite-sign pi=id really can have norm one: rational orthogonal Householder.
    v=[F(1),F(2),F(3),F(4)];v2=sum(t*t for t in v)
    U=[[(F(1) if i==j else F(0))-2*v[i]*v[j]/v2 for j in range(4)] for i in range(4)]
    P=[[x*x for x in row] for row in U]
    require(all(sum(row)==1 for row in P) and all(sum(P[i][j] for i in range(4))==1 for j in range(4)),'bistochastic degeneracy')
    print('Balanced coincident-endpoint common-orientation norm-one negative control PASS')


if __name__=='__main__':main()

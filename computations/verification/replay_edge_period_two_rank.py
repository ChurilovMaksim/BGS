#!/usr/bin/env python3
"""All true period<=2 witnesses, native ordinary-midpoint phases on
their bare continuations, and a rational perturbation certificate for
the first eight powers. No floating point, packages, or symbol imports."""
import hashlib
import itertools
import json
from fractions import Fraction as Q
from math import factorial,isqrt
from pathlib import Path


def need(x,msg):
    if not x: raise ArithmeticError(msg)


def add(z,w):return z[0]+w[0],z[1]+w[1]
def neg(z):return -z[0],-z[1]
def sub(z,w):return add(z,neg(w))
def scale(z,q):return z[0]*q,z[1]*q
def mul(z,w):return z[0]*w[0]+2*z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def div(z,w):
    norm=w[0]**2-2*w[1]**2
    need(norm,'nonzero field divisor')
    return scale(mul(z,(w[0],-w[1])),1/norm)
Z=Q(0),Q(0);ONE=Q(1),Q(0)
RHO=Q(3),Q(-2)
def power(z,j):
    x=ONE
    for _ in range(j):x=mul(x,z)
    return x
def addall(vals):
    out=Z
    for v in vals:out=add(out,v)
    return out


def coeff(k,l):
    def r(k):return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(k),0)
    if l==0:
        return (int(abs(k)==7)*2000+100*r(k)-400*int(k==0),5*(r(k+1)-r(k-1)))
    if abs(l)==1:
        s=(-1 if k%2 else 1)*r(k)
        return -3*s,-4*l*s
    return 0,0
RAW={(k,l):coeff(k,l) for k in range(-9,10) for l in (-1,0,1) if coeff(k,l)!=(0,0)}


def S(x):
    q,p=x;return (3*q+4*p)%8,(2*q+3*p)%8
# Real and imaginary components of exp(2*pi*i*t/8), in Q(sqrt(2)).
H=Q(0),Q(1,2)
COS=[ONE,H,Z,neg(H),neg(ONE),neg(H),Z,H]
SIN=[Z,H,ONE,H,Z,neg(H),neg(ONE),neg(H)]
def force(x,sign):
    # q_0(w,x)/pi in the two eigendirections, before the -rho factor
    # for the second physical arm: multipliers i(k +/- l/sqrt(2)).
    out=Z
    for (k,l),(a,b) in RAW.items():
        t=(k*x[0]+l*x[1])%8
        real=neg(add(scale(COS[t],b),scale(SIN[t],a)))
        out=add(out,mul((Q(k),Q(sign*l,2)),real))
    return scale(out,Q(1,4000))
def comp(x,index):
    # g_{coordinate}/(2*pi), independently of the labelled eigendirections.
    tot=Z
    for (k,l),(a,b) in RAW.items():
        t=(k*x[0]+l*x[1])%8
        real=neg(add(scale(COS[t],b),scale(SIN[t],a)))
        tot=add(tot,scale(real,(k,l)[index]))
    return scale(tot,Q(1,4000))
def closed_period_two(x):
    return scale(sub(sub(scale(comp(x,0),4),scale(comp(x,1),3)),comp(S(x),1)),Q(1,64))
def phase(x):
    y=S(x);need(S(y)==x,'period divides two')
    # Full geometric phase at this point, not just its orbital mean.
    f0,f1=force(x,-1),force(y,-1)
    g0,g1=force(x,+1),force(y,+1)
    z=add(f0,mul(RHO,sub(f1,g1)))
    z=sub(z,mul(power(RHO,2),g0))
    return scale(div(z,sub(ONE,power(RHO,2))),Q(1,16))


def det(a):
    A=[row[:] for row in a];out=ONE;n=len(A)
    for i in range(n):
        k=next((k for k in range(i,n) if A[k][i]!=Z),None)
        if k is None:return Z
        if k!=i:A[i],A[k]=A[k],A[i];out=neg(out)
        pivot=A[i][i];out=mul(out,pivot)
        for k in range(i+1,n):
            c=div(A[k][i],pivot)
            for j in range(i+1,n):
                A[k][j]=sub(A[k][j],mul(c,A[i][j]))
    return out


def field_bounds(z,d=160):
    m=10**d;r=isqrt(2*m*m)
    need(r*r<2*m*m<(r+1)**2,'outward sqrt(2) enclosure')
    return tuple(sorted((z[0]+z[1]*Q(r,m),z[0]+z[1]*Q(r+1,m))))


def show(q,d,up=False):
    a=q.numerator*10**d
    u=-((-a)//q.denominator) if up else a//q.denominator
    return ('-' if u<0 else '')+str(abs(u)//10**d)+'.'+str(abs(u)%10**d).rjust(d,'0')


def main():
    need(len(RAW)==32,'native source support')
    # In fact gradient vanishes for EVERY real p on q=0 and q=1/2,
    # by its three Fourier rows in p, not just the 8-grid samples.
    for q in (0,1):
        for l in (-1,0,1):
            for d in (0,1):
                u=v=0
                for (k,h),(a,b) in RAW.items():
                    if h==l:
                        w=(k if d==0 else l)*(-1 if (k*q)%2 else 1)
                        u+=w*a;v+=w*b
                need((u,v)==(0,0),'zero-gradient line Fourier aggregates')
    fix2=sorted(x for x in itertools.product(range(8),repeat=2) if S(S(x))==x)
    fixed=[x for x in fix2 if S(x)==x]
    twos=[x for x in fix2 if x<S(x)]
    inactive=[x for x in twos if x[0]%4==0 and S(x)[0]%4==0]
    active=[x for x in twos if x not in inactive]
    need(len(fix2)==32 and len(fixed)==4 and len(twos)==14 and len(inactive)==6,'all period<=2 points')
    need(all(x[0]%4==0 for x in fixed),'fixed protected points')
    need(all(phase(x)==Z and phase(S(x))==Z for x in fixed+inactive),'zero phase on entire protected cycles')
    need(active==[(2,0),(2,1),(2,2),(2,3),(2,4),(2,6),(6,1),(6,3)],'all active orbits')
    need(all(phase(x)==closed_period_two(x) for x in fix2),'independent simplified full two-arm expression')
    mat=[]; endpoints=[]
    for x in active:
        a,b=phase(x),phase(S(x))
        need(all(Q(-2,5)<field_bounds(z)[0]<=field_bounds(z)[1]<Q(2,5) for z in [a,b]),'scaled bare range')
        mat.append([scale(add(power(a,j),power(b,j)),Q(1,2)) for j in range(1,9)])
        endpoints.append(dict(x=list(x),y=list(S(x)),X0_over_pair=[list(map(str,a)),list(map(str,b))]))
    ab=det(mat);lo,hi=field_bounds(ab)
    need(ab[1]==0,'sqrt(2) coefficient cancels exactly')
    # Independent fraction-free subset expansion using 32000-scaled
    # native endpoint coordinates. All matrix arithmetic is integral.
    zz=lambda z:(int(z[0]),int(z[1]))
    A=[]
    for x in active:
        a,b=(scale(phase(y),32000) for y in (x,S(x)))
        need(zz(a)==a and zz(b)==b,'common endpoint integer denominator')
        A.append([zz(add(power(zz(a),j),power(zz(b),j))) for j in range(1,9)])
    D={0:(1,0)}
    for mask in range(1,256):
        s=(0,0);r=mask.bit_count()-1
        for j in range(8):
            if (mask>>j)&1:
                term=mul(D[mask^(1<<j)],A[r][j])
                s=add(s,neg(term) if (mask>>(j+1)).bit_count()%2 else term)
        D[mask]=s
    need(D[255]==scale(ab,2**8*32000**36),'second determinant: integral exterior product')

    xerr=Q(251,48*(10**61-1))
    merr=8*xerr
    derr=8*factorial(8)*merr
    need(xerr<Q(6,10**61) and derr<Q(2,10**54),'Cauchy and determinant perturbations')
    need(Q(466,10**38)<lo-derr<=hi+derr<Q(468,10**38),'literal determinant enclosed in positive interval')
    need(16*16-24*12==-32,'det(S^2-I); inverse denominator divides eight')
    # Exact first nontrivial common grid, and the general lower-count guard.
    a,b=1,0
    pell=[]
    for m in range(1,22):
        a,b=3*a+4*b,2*a+3*b
        need(a*a-2*b*b==1 and 2*b>5**m//2,'Pell grid')
        q=2*b;aa,bb=a*a+2*b*b,2*a*b
        need((aa-1,2*bb,bb,aa-1)==(q*2*b,q*2*a,q*a,q*2*b),'matrix factorization')
        pell.append(q)
    need(9*10**6>4001*100 and 5**5>=1000,'rank-count constants')
    return dict(status='PASS',native_support=32,fixed_points=fixed,inactive_two_cycles=inactive,
     active_two_cycles_with_exact_X0_values=endpoints,all_points_fix_S2=len(fix2),
     dimension_affine_period_le_two_laws_at_literal_tau=8,
     det0_rational_radical=[str(q) for q in ab],scaled_integer_exterior_determinant=D[255],
     det0_outward=[show(lo,60),show(hi,60,True)],
     literal_det_outward=[show(lo-derr,55),show(hi+derr,55,True)],
     literal_matrix_entry_err_lt='5e-60',literal_det_error_lt='2e-54',
     pell_grid_moduli_first_21=pell,
     scope='Finite frequency, periodic orbit, determinant, and perturbation-margin checks; Hölder conjugacy, periodic support, Gibbs theorems and spectral comparison are analytical.',
     self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))

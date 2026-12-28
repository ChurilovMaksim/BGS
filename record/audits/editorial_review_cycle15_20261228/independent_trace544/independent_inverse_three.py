#!/usr/bin/env python3
"""Finite native N=3 alternate pinned profile: algebraic arrowhead secular bisection and eigenvectors."""
from outward import F,I,Z,S,square,check
from math import factorial
import argparse,json
def absolute(x):return F(max(abs(x.l),abs(x.u)),S)
def sign(x):
    if x.l>0:return 1
    if x.u<0:return -1
    return 0
def divide(a,b):
    if b.u<0:return (-a)/(-b)
    check(b.l>0,'signed division away from zero')
    return a/b
def zdivide(a,b):return Z(divide(a.re,b),divide(a.im,b))
def sub(a,b):return a+b*F(-1)
def sums(zs):
    z=Z()
    for a in zs:z=z+a
    return z
def cis(x):
    check(absolute(x)<F(1,100),'small angle')
    z=Z(1);w=Z(1)
    for j in range(1,34):
        w=w*Z(0,x)*F(1,j);z=z+w
    # Taylor for exp(ix) along real segment: derivative modulus exactly one.
    tail=F(1,100)**34/factorial(34);pad=I(-tail,tail)
    return z+Z(pad,pad)
# Reconstruct native N=3 Jacobi diagonal and bond from actual model, not author's explicit matrix.
sqrt3=I(3).sqrt()
cos3=[I(1),I(F(-1,2)),I(F(-1,2))]
sin3=[I(0),sqrt3/2,-sqrt3/2]
r=[(I(1)-cos3[(7*x)%3])*(I(1)+cos3[x]) for x in range(3)]
A=[[Z() for _ in range(3)] for _ in range(3)]
d=[]
for x in range(3):
    dx=cos3[(7*x)%3]+r[x]/10+r[x]*sin3[x]/100-F(1,10);d.append(dx);A[x][x]=Z(dx)
    z=Z(F(-3,5),F(-4,5))*r[(x+2)%3]/200
    A[x][(x+1)%3]=z;A[(x+1)%3][x]=z.conj()
check(A[1][2].re.l==A[1][2].re.u==A[1][2].im.l==A[1][2].im.u==0,'exact zero bond')
# Native bare kernel modulo3: -8^-1(3x²−2xy+3y²)=xy mod3.
roots3=[Z(c,s) for c,s in zip(cos3,sin3)]
M=[[roots3[(-pow(8,-1,3)*(3*x*x-2*x*y+3*y*y))%3]/sqrt3 for y in range(3)] for x in range(3)]
# Arrowhead secular function, monotone on each interval between its poles.
u,v=A[0][1],A[0][2]
def sec(x):
    x=I(x);return x-d[0]-divide(u.abs2(),x-d[1])-divide(v.abs2(),x-d[2])
def isolate(lo,hi):
    lo,hi=F(lo),F(hi)
    check(sign(sec(lo))==-1 and sign(sec(hi))==1,'initial secular bracket')
    for pole in d[1:]:check(I(hi).u<pole.l or I(lo).l>pole.u,'bracket excludes poles')
    for _ in range(250):
        mid=(lo+hi)/2;y=sign(sec(mid));check(y!=0,'secular sign ambiguous')
        if y<0:lo=mid
        else:hi=mid
    return I(lo,hi)
eig=[isolate(a,b) for a,b in [('-0.532','-0.5315'),('-0.51852','-0.51851'),('.899','.901')]]
check(all(a.u<b.l for a,b in zip(eig,eig[1:])),'three disjoint eigenvalues')
def weight(a):
    # explicit normalized eigenvector; avoid the polynomial spectral-projector method.
    V=[Z(1),zdivide(u.conj(),a-d[1]),zdivide(v.conj(),a-d[2])]
    den=sum((z.abs2() for z in V),I(0));check(den.l>0,'normalization positive')
    val=sums(V[i].conj()*M[i][j]*V[j] for i in range(3) for j in range(3))
    return zdivide(val,den)
B=list(map(weight,eig))
# Verify trace weight sum encloses exact direct Tr M.
bs=sums(B);bare=sums(M[i][i] for i in range(3))
check(bs.re.l<=bare.re.u and bare.re.l<=bs.re.u and bs.im.l<=bare.im.u and bare.im.l<=bs.im.u,'trace consistency')
t=F(3,10**80);tr=F(-3,20)
trace=sum(d,I(0)); check(trace.l<=I(tr).l<=I(tr).u<=trace.u,'actual exact trace value')
target=sums(w*cis(a*t) for w,a in zip(B,eig))
X=[F('0.0009727255920574598389593549981695'),F('-0.0009730104695411389795875357114743')]
def midpoint_inv(J):
    # round rational midpoint down at 10^22, explicitly invert exact 2x2 rational.
    Q=[[F((x.l+x.u)*10**22//(2*S),10**22) for x in row] for row in J]
    det=Q[0][0]*Q[1][1]-Q[0][1]*Q[1][0];check(det!=0,'invertible preconditioner')
    return [[Q[1][1]/det,-Q[0][1]/det],[-Q[1][0]/det,Q[0][0]/det]]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bad-radius',action='store_true'); args=ap.parse_args()
    theta=[I(x) for x in X]+[I(t*tr-sum(X))];phase=[w*cis(a) for w,a in zip(B,theta)]
    residual=sub(sums(phase),target)
    Jcols=[sub(phase[j],phase[2])*Z(0,1) for j in range(2)]
    J=[[Jcols[j].re if i==0 else Jcols[j].im for j in range(2)]for i in range(2)]
    K=midpoint_inv(J)
    r0=max(absolute(sum((I(K[i][j])*[residual.re,residual.im][j] for j in range(2)),I(0))) for i in range(2))
    P=[[I(i==j)-sum((I(K[i][k])*J[k][j] for k in range(2)),I(0)) for j in range(2)]for i in range(2)]
    normK=max(sum(abs(x) for x in row) for row in K);err=max(sum(absolute(x) for x in row) for row in P)
    rho=F(1,10**8) if not args.bad_radius else F(1,10**40)
    # For all phases in box: |e^{it}-e^{is}|≤|t-s| and |B_j|≤1 (unitary M).
    # Each Jacobian column changes by ≤rho+2rho; a two-column row ≤6rho.
    contract=err+normK*6*rho
    check(r0<rho/2 and contract<F(1,2),'actual self-map/contraction')
    check(r0<F(1,10**28) and contract<F(1,1000),'registered stronger bounds')
    check(X[0]-rho>F(9,10000) and absolute(eig[0]*t)<F(1,10**78),'strict distinct physical eigenphase profile')
    print(json.dumps(dict(scope='N=3 literal native physical target, determinant-preserving alternate generator-eigenbasis profile; no all-N fiber formalization or BGS',eigenvalues=[a.text() for a in eig],weights=[z.text() for z in B],Newton_displacement_upper=str(r0),contraction_upper=str(contract),radius=str(rho),alternate_first_phase_lower=str(X[0]-rho),distinctness=True,trace_consistency=True),sort_keys=True))
if __name__=='__main__':main()

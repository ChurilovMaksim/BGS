#!/usr/bin/env python3
"""Actual literal finite ordinary-Weyl kick and its rescaled twist derivative on N=41.
The O(N*tau) Duhamel bound is relative to the exactly specified nonzero generator derivative;
no double-precision subtraction of exponentials differing by 1e-80 is made."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise RuntimeError("fail closed")
import cmath as C,math as M, json
from fractions import Fraction as Q
r={0:Q(1),1:Q(1,2),-1:Q(1,2),7:Q(-1,2),-7:Q(-1,2),6:Q(-1,4),-6:Q(-1,4),8:Q(-1,4),-8:Q(-1,4)}
coef={}
for j in range(-9,10):
    rj=r.get(j,Q(0))
    for b in (-1,0,1):
        if b:
            sj=(1 if j%2==0 else -1)*rj
            z=(sj*Q(-3,1000),sj*Q(-4*b,1000))
        else:
            z=((Q(1,2) if abs(j)==7 else 0)+rj/10-(Q(1,10) if j==0 else 0),-(r.get(j-1,0)-r.get(j+1,0))*Q(1,200))
        if z!=(0,0):coef[j,b]=z
assert len(coef)==32
N=41;i2=pow(2,-1,N)
mom={c:sum((ab[c]**2)*(z[0]**2+z[1]**2) for ab,z in coef.items()) for c in (0,1)}
momMixed=sum(ab[0]*ab[1]*(z[0]**2+z[1]**2) for ab,z in coef.items())
nc=max(abs(j) for j,b in coef)
real=lambda q,p: (M.cos(14*M.pi*q)+((1-M.cos(14*M.pi*q))*(1+M.cos(2*M.pi*q)))*(1/10+M.sin(2*M.pi*q)/100)+(1-M.cos(14*M.pi*(q+.5)))*(1+M.cos(2*M.pi*(q+.5)))*M.cos(2*M.pi*p-M.atan2(4,-3))/100-.1)
def matrix(x,order,halfsign=True):
    out=[[0j]*N for _ in range(N)]
    for (j,b),(re,im) in coef.items():
        z=complex(re,im)*C.exp(2j*M.pi*(j*x[0]+b*x[1]))*(2j*M.pi*j)**order[0]*(2j*M.pi*b)**order[1]
        if not halfsign and b and j%2:z=-z
        for k in range(N):
            phase=(1 if (j*b)%2==0 else -1)*C.exp((2j*M.pi/N)*(j*(k+i2*b)%N))
            out[k][(k+b)%N]+=z*phase
    return out
def inn(A,B):return sum(u.conjugate()*v for a,b in zip(A,B) for u,v in zip(a,b))/N
def wrong(q,p):
 return sum(complex(*z)*(1 if not b or j%2==0 else -1)*C.exp(2j*M.pi*(j*q+b*p)) for (j,b),z in coef.items()).real
wiener=sum(abs(a)+abs(b) for (a,b) in coef.values())
assert N*Q(1,10**80)*wiener<Q(1,10**77)
# Independent physical zero-twist raw-dictionary tridiagonal reference: e(kq+lp) -> T(l,k).
# This test detects swapping the two Weyl axes, a mistake that HS trace moments alone do not detect.
Azero=matrix((0.,0.),(0,0))
R=lambda q:(1-M.cos(14*M.pi*q))*(1+M.cos(2*M.pi*q))
rawerr=0.
for k in range(N):
    q=k/N
    rawdiag=M.cos(14*M.pi*q)+R(q)/10+R(q)*M.sin(2*M.pi*q)/100-.1
    for col in range(N):
        a=rawdiag if col==k else 0j
        if col==(k+1)%N:a=complex(-3,-4)/5*R(((k+i2)%N)/N)/200
        if col==(k-1)%N:a=complex(-3,4)/5*R(((k-i2)%N)/N)/200
        rawerr=max(rawerr,abs(a-Azero[k][col]))
assert rawerr<3e-13
err=0.;control=0
for x in ((0.,0.),(.032,.2),(.17,.61),(.27,.44),(.5,.2),(.83,.72)):
    val=sum(complex(*z)*C.exp(2j*M.pi*(j*x[0]+b*x[1])) for (j,b),z in coef.items())
    assert abs(val-real(*x))<3e-14
    control=max(control,abs(wrong(*x)-real(*x)))
    mat=[matrix(x,k) for k in [(0,0),(1,0),(0,1)]]
    for A in mat:
        assert max(abs(A[i][j]-A[j][i].conjugate()) for i in range(N) for j in range(N))<9e-13
    for i in (0,1):
        computed=inn(mat[i+1],mat[i+1]).real/(2*M.pi)**2
        err=max(err,abs(computed-float(mom[i]))/max(1.,float(mom[i])))
        assert abs(computed-float(mom[i]))<1e-11
    assert abs(inn(mat[1],mat[2])/(2*M.pi)**2-complex(momMixed))<2e-13
assert control>.001
print(json.dumps({"N":N,"literal_raw_tridiagonal_max_error":rawerr,"raw_entries_checked":N**2,"tau":"10^-80","native_modes":len(coef),"ordinary_half_translation_negative_max_abs":control,"normalized_generator_derivative_HS_relative_replay_error":err,"sum_j_squared_g2":str(mom[0]),"sum_b_squared_g2":str(mom[1]),"mixed_moment":str(momMixed),"l1_coefficient_majorant":str(wiener),"Duhamel_relative_error_bound_scaled_true_kick_first_derivative":"<1e-77","scope":"genuine finite literal translated kick and twist generators; does not numerically estimate the asymptotic variance or test the radial CLT"},indent=2))


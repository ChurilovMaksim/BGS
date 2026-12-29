#!/usr/bin/env python3
"""Integer interval certificate for the unmeasured literal two-shore pressure cutoff; no Floquet spectral extrapolation."""
import sys
if sys.flags.optimize:raise SystemExit("refusing disabled assertions")
from fractions import Fraction as F
import math,json,itertools
import numpy as np
from scipy.sparse import csr_matrix
from collections import Counter
t=F(13,8);K=12;H=9*K;B=H//4;n=2*B+1;Q=10**8
zero=(F(0),F(0));one={0:(F(1),F(0))};ct=Counter()
def scale(P,a):
    return {j:(a*x,a*y) for j,(x,y) in P.items()}
def add(*PP):
    V={}
    for P in PP:
        for j,(x,y) in P.items():
            a,b=V.get(j,zero)
            if (a+x,b+y)==zero:V.pop(j,None)
            else:V[j]=(a+x,b+y)
    return V
def mul(P,F0):
    R={}
    for j,(x,y) in P.items():
        for k,(u,v) in F0.items():
            a,b=R.get(j+k,zero);R[j+k]=(a+x*u-y*v,b+x*v+y*u)
    return {k:z for k,z in R.items() if z!=zero}
def co(k):return {k:(F(1,2),F(0)),-k:(F(1,2),F(0))}
def sn(k):return {k:(F(0),F(-1,2)),-k:(F(0),F(1,2))}
C=co(7);c=co(1);ss=sn(1)
P0=add(C,scale(one,-F(1,10)),mul(mul(add(one,scale(C,-1)),add(one,c)),add(scale(one,F(1,10)),scale(ss,F(1,100)))))
P1=scale(mul(add(one,C),add(one,scale(c,-1))),F(1,100))
GG=[add(P0,P1),add(scale(P0,-1),P1)]
def ceil_sqrt_q(q): # exact minimal integer >= sqrt(q), checked with integer comparisons
    d=math.isqrt(q.numerator//q.denominator)
    u=d if d*d*q.denominator==q.numerator else d+1
    assert (u==0 or (u-1)**2*q.denominator<q.numerator) and q.numerator<=u*u*q.denominator;return u
def weights(G):
    v=one;S=one
    for j in range(1,K+1):v=scale(mul(v,G),t/F(j));S=add(S,v)
    # |g_+(q)|,|-g_-(q)|<=1.1: same sharp lower and coarse upper of the exact energy envelope.
    # exp(t*1.1) < exp(2) < 8 by the rational argument E8 below.
    err=F(8)*(t*F(11,10))**(K+1)/math.factorial(K+1)
    S=add(S,scale(one,err))
    assert max(map(abs,S))<=H
    assert all(S.get(-j,zero)==(a,-b) for j,(a,b) in S.items())
    W=[ceil_sqrt_q(Q*Q*(S.get(j,zero)[0]**2+S.get(j,zero)[1]**2)) for j in range(-H,H+1)]
    ct['gaussian_rational_fourier_modulus_enclosures']+=len(W)
    return W,err
rr=[];cc=[];ix=[]
for u,v,z in itertools.product(range(-B,B+1),repeat=3):
    k=u-6*v+z
    if abs(k)<=H:
        rr.append((u+B)*n+(v+B));cc.append((v+B)*n+(z+B));ix.append(k+H)
ix=np.array(ix);ct['admissible_carry_edges']=len(rr)
def certify(W,rad):
    W=np.array(W,dtype='int64')
    A=csr_matrix((W[ix],(rr,cc)),shape=(n*n,n*n),dtype='int64')
    den=int(Q*rad); assert F(den,Q)==rad
    M=int(np.max(A@np.ones(n*n,dtype='int64')));Z=10**8;u=np.full(n*n,Z,dtype='int64')
    for it in range(1,3001):
        assert M*int(np.max(u))+den-1<2**63-1
        u=(A@u+den-1)//den
        if int(np.max(u))<=Z:
            ct['upper_integer_transfer_iterations']+=it
            return dict(rational_radius=str(rad),iterations=it,starting_height=Z,final_upper_height=int(np.max(u)),normalized_entry_denominator=Q)
    raise ArithmeticError('No verified pressure radius')
def E(x,N):return sum(x**j/math.factorial(j) for j in range(N+1))
def eup(x,N):
    assert x<N+2 and x>=0
    return E(x,N)+x**(N+1)/math.factorial(N+1)/(1-x/F(N+2))
assert eup(F(2),18)<8
results=[]
for G,R in zip(GG,[F(1661,1000),F(1708,1000)]):
    W,err=weights(G);results.append(certify(W,R))
# δ source is t=13/8. Restore the geometric potential once per shore, no imported numerical logarithm.
# Check pressure sum of one copy per sign is < log(R_+R_-) + geometric/conjugacy correction.
# exp rational lower for positive exponent (no analytic numerical assumption).
rprod=F(1661,1000)*F(1708,1000)
# If logRprod + 1e-5 + (log 6)/2 < (13/8)*(6/5) - 1/100,
# there is >=.01 spare in the entropy cost (corresponding canonical exponent 2*.01/Lambda).
lhs=F(6)*rprod**2; ex=2*(t*F(6,5)-F(1,100)-F(1,100000))
guard=E(ex,30);assert lhs<guard
# test “small-charge” regime is NOT covered by this bound.
assert F(6)*rprod**2>eup(2*t*F(11,20),26)
# The lower pressure slope holds for ALL t, from a single strictly supported tangent
# of two positive I0 moments (and checkerboard half-turn symmetry for minus cosine).
def I_interval(k,x,jmax=20):
    y=(x/2)**2
    partial=sum((x/2)**k*y**j/(math.factorial(j)*math.factorial(j+k)) for j in range(jmax+1))
    first=(x/2)**k*y**(jmax+1)/(math.factorial(jmax+1)*math.factorial(jmax+1+k))
    ratio=y/((jmax+2)*(jmax+2+k))
    return partial,partial+first/(1-ratio)
u=F(91,50);sl=F(0);su=F(0);bp=F(1)
for c in (F(49,50),F(4,5)):
    ll,lu=I_interval(0,c*u);ml,mu=I_interval(1,c*u)
    sl+=c*ml/lu;su+=c*mu/ll;bp*=ll
eps=F(1,10**6)
assert sl-F(13,50)-eps>F(17,20)
assert eup(2*(u*su+eps),40)<F(29,5)*bp*bp
# Signed coefficient recurrence vs two original independent torus rows on short words.
for m,d in ((1,9),(2,9),(3,7),(4,6),(5,3)):
    v=[(1,0),(3,-4)]
    for j in range(2,m):v.append((6*v[-1][0]-v[-2][0],6*v[-1][1]-v[-2][1]))
    for k in itertools.product(range(-d,d+1),repeat=m):
        coeff=[0,0]
        for x in k: coeff.append(x+6*coeff[-1]-coeff[-2])
        closes=coeff[-1]==0 and coeff[-2]==0
        direct=all(sum(x*y[h] for x,y in zip(k,v))==0 for h in (0,1))
        assert closes==direct
        if closes:assert max(abs(i) for i in coeff)<=d//4;ct['literal_fourier_closed_carry_words']+=1
        ct['direct_torus_vs_scalar_carry_words']+=1
print(json.dumps(dict(degree=H,carry_abs_bound=B,states=n*n,counts=dict(ct),certificates=results,certified_lower_divergence_test="u=91/50; D<log(29/5)/2-1e-6 and bprime-13/50-1e-6>17/20",upper_taylor_tail=str(err),certified_bound_comparison=[str(lhs),str(guard)],scope="Finite exact polynomial/positive-transfer upper certificate; not an evaluation of a quantum spectrum or an exact pressure."),sort_keys=True,indent=2))

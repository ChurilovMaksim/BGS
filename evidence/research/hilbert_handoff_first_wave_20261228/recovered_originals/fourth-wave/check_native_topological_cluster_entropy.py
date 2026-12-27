"""Finite exact checks for native carry entropy and aperture estimates, not an asymptotic quantum simulation."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import combinations, product
from collections import deque
from math import gcd, comb, factorial
import json
L=(3,-4,-2,3); I=(1,0,0,1)
def mm(x,y):
    a,b,c,d=x; e,f,g,h=y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def step(x):return(3*x[0]-4*x[1],-2*x[0]+3*x[1])
def cen(x,D):return(x+D//2)%D-D//2
def digits(x,D,h):
    v=tuple(cen(t,D) for t in x);w=[]
    for _ in range(h):
        u=step(v);v=tuple(cen(t,D) for t in u);d=tuple((a-b)//D for a,b in zip(v,u));w.append(d)
        assert all((aa-bb)%D==0 for aa,bb in zip(v,u)) and max(map(abs,d))<=4
    return tuple(w),v
P=[I]
for i in range(32):P.append(mm(P[-1],L))
pairchecks=0
for h in range(1,32):
    normals=[(j,i,P[j][2*i:2*i+2]) for j in range(h+1) for i in range(2)]; total=0
    for (j,i,v),(k,t,w) in combinations(normals,2):
        e=(1,0) if i==0 else (0,1)
        assert gcd(*v)==1 and gcd(*w)==1
        assert det(v,w)==det(e,P[k-j][2*t:2*t+2])!=0
        total+=abs(det(v,w));pairchecks+=1
    assert total < 10*(P[h][0]+P[h][3])
# Full G_m via image of (L^m-I)^(-1) Z^2 mod Z^2; determinant order checks no under-sampling.
points=seams=fixed_words=hi=0; row_counts=[]
for m in range(1,7):
    a,b,c,d=P[m];a-=1;d-=1;D=abs(a*d-b*c);g=((d,-c),(-b,a))
    seeds={(0,0)};q=deque(seeds)
    while q:
        x=q.popleft()
        for v in g:
            y=((x[0]+v[0])%D,(x[1]+v[1])%D)
            if y not in seeds:seeds.add(y);q.append(y)
    assert len(seeds)==D
    words=set();count=[0]*m;dens=[0]*m
    for x in seeds:
        w,last=digits(x,D,m);xc=tuple(cen(t,D) for t in x);assert last==xc and w not in words;words.add(w);points+=1
        if -D//2 in xc:seams+=1
        for K in range(1,m):
            if x!=(0,0) and all(t==(0,0) for t in w[:m-K]):
                count[K]+=1
                if sum(t!=(0,0) for t in w)>K/4:dens[K]+=1
    assert all(v<=20*(P[k][0]+P[k][3]) for k,v in enumerate(count)); fixed_words+=sum(count);hi+=sum(dens);row_counts.append(count)
    if m>=4:assert min(dens[2:])>0
# Exact cyclic transition count including complement choices/seams; 0/m cases excluded as in proof.
certs=0
for m in range(1,16):
    counts=[0]*(m//2+1)
    for bits in product((False,True),repeat=m):
        if all(bits) or not any(bits):continue
        trans=sum(bits[j]!=bits[j-1] for j in range(m));assert trans%2==0
        counts[trans//2]+=1;certs+=1
    assert counts==[0]+[2*comb(m,2*j) for j in range(1,m//2+1)]
# All constants below use rationals with certified outward intervals, not a floating spectral estimate.
slo,shi=F('1.41421'),F('1.41422');assert slo*slo<2<shi*shi
llo,lhi=3+2*slo,3+2*shi; jl=F('.17');S,U=F('.207'),F('.037')
assert jl/(1-1/llo)+llo**-4<S and jl/(llo-1)+llo**-4<U
assert shi*(S+U)<F(1,2) and shi*(S+U+S/llo+lhi*U+jl)<F('.95')
# Negative control: replacing the rectangle by the old generic isotropic bound cannot certify no-alias for this total-jump size.
assert slo*(7*2*jl+jl)>1
assert F(11,4)**171<10**76
assert sum((F(1,factorial(i)) for i in range(11)),F(0))+F(12,11*factorial(11))<F(11,4)
for n in range(3,30):
    N=41**n;J=17*N//100
    assert 19*J-F(4,10**4)*N>=F('3.225')*N
esum=F(1,2**8)+F(1,2**12)+F(1,2**16)+F(1,240)
assert F(1,120)-esum==F(1,983040) and (1+F(1,100000))*esum+F(1,10**17)<F(1,120)
assert (F(4,3)**4)*240<llo**4
rows=0
for i in range(40):
    same=sum(F(1,2**(4*d)) for d in (2,3,4));cross=sum(F(1,2**(4*(2+i+j))) for j in range(40) if abs(j-i)<=4)
    assert same+cross<=esum; rows+=1
# log via uniformly convergent atanh; only arguments between 1 and 2 below.
def logbounds(x):
    y=(x-1)/(x+1);n=24;lo=2*sum((y**(2*j+1)/(2*j+1) for j in range(n)),F(0));hi=lo+2*y**(2*n+1)/((2*n+1)*(1-y*y));return lo,hi
l2,u2=logbounds(F(2)); bh=6*u2+logbounds(F(15,8))[1];bl=6*l2+logbounds(F(15,8))[0];Hh=2*u2+logbounds(lhi/4)[1];Hl=2*l2+logbounds(llo/4)[0]
assert F('.73')*Hh<F('.27')*bl and F('.731')*Hl>F('.269')*bh
assert bh*Hh/(bh+Hh)<F('1.289') and F(5,2)*F('1.289')<F('3.225')
assert F('.4999')*Hh<F(1,2)*Hl-F(1,10**68)
# Ground uncertainty arises from the actual conditional pressure estimate; no toy signs are used to certify it.
print(json.dumps(dict(status='pass',exact_seam_normal_intersections=pairchecks,exact_torus_fixed_points=points,negative_seam_origins=seams,one_active_interval_memberships=fixed_words,more_than_quarter_active_nonzero=hi,cyclic_transition_masks=certs,exact_weighted_block_rows=rows,periodic_counts_by_guard=row_counts,quantum_asymptotic_simulated=False),sort_keys=True))

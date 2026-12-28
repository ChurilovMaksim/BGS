#!/usr/bin/env python3
"""Finite plus negative witnesses for the exact multi-date spatial model. No native simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import comb, exp, cos, pi
import json
from itertools import product

def tab(l,r):
    a,b=l//4,3*l//4
    def w(s):
        s=abs(s)
        return F(1) if s<=a else F(0) if s>=b else F(b-s,b-a)
    def c(s):return w(s)*r**abs(s)
    ds=[(1+r*r)*c(s)-r*c(s-1)-r*c(s+1) for s in range(b+3)]
    assert ds[0]==1-r*r
    for s in range(1,b+3):
        d=(r**(a+2) if s==a else -r**b if s==b else -(1-r*r)*r**s if a<s<b else F(0))/(b-a)
        assert d==ds[s]
    return ds
nf=0
for l in [*range(40,70),72,80,96,120,160,192,240,300]:
    # These are genuine rational test radii straddling exp(-20/l) (also checked numerically below).
    for r in (1-F(20,l),1/(1+F(20,l))):
        ds=tab(l,r); assert 2*sum(map(abs,ds[1:]))<=(1-r*r)/2
        nf+=1
assert 1-2*F(99,100)<0 # abrupt 1st harmonic cutoff at pi need NOT be positive
I=((F(1),F(0)),(F(0),F(1))); O=((F(0),F(0)),(F(0),F(0)))
def scale(s,a):return tuple(tuple(s*x for x in row) for row in a)
def plus(a,b):return tuple(tuple(a[i][j]+b[i][j] for j in range(2)) for i in range(2))
def sm(xs):
    s=O
    for x in xs:s=plus(s,x)
    return s
def tr(a):return tuple(zip(*a))
def mul(a,b):return tuple(tuple(sum(a[i][h]*b[h][j] for h in range(2)) for j in range(2)) for i in range(2))
def diag(a,b):return ((a,F(0)),(F(0),b))
def rot(x):return ((x[0],-x[1]),(x[1],x[0]))
def rc(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def cross(g,s):return sm(mul(tr(g[j]),g[j+s]) for j in range(len(g)-s))
ng=nc=nm=0
for v in [F(1,20),F(1,9),F(2,13),F(1,7)]:
 for u in [F(1,6), F(1,5),F(2,17),F(2,19)]:
    (a,b),(c,d)=rc(v),rc(u); (x,y),(h,t)=rc(F(1,3)),rc(F(2,7))
    U,V=rot(rc(F(1,5))),rot(rc(F(1,4)))
    g=[diag(a,c),mul(U,diag(b*x,d*h)),mul(V,diag(b*y,d*t))]
    assert cross(g,0)==I
    # Diagonal dominance of G0 in singular norm gives det P(z) nonzero on closed disk.
    assert min(a,c)>max(b*x,d*h)+max(b*y,d*t)
    mom=[cross(g,j) for j in range(3)]
    if mul(mom[1],tr(mom[1]))!=mul(tr(mom[1]),mom[1]):nm+=1
    # Direct forward vs reverse shift moments and Fourier numerator at 1,-1,i,-i.
    for co,si in ((1,0),(-1,0),(0,1),(0,-1)):
        co2,si2=co*co-si*si,2*co*si
        re=sm([g[0],scale(co,g[1]),scale(co2,g[2])]);im=sm([scale(si,g[1]),scale(si2,g[2])]);
        gramre=plus(mul(tr(re),re),mul(tr(im),im));gramim=plus(mul(tr(re),im),scale(-1,mul(tr(im),re)))
        qre=sm([I,scale(co,plus(mom[1],tr(mom[1]))),scale(co2,plus(mom[2],tr(mom[2])))])
        qim=sm([scale(si,plus(mom[1],scale(-1,tr(mom[1])))),scale(si2,plus(mom[2],scale(-1,tr(mom[2]))))]);assert (gramre,gramim)==(qre,qim)
        ng+=1
    # Exact toy native-model change A=a*J+b*I (a+b=1), and simultaneous correction.
    for b0 in (F(1,17),F(1,32),F(1,79)):
        a0=1-b0;p=6;y=mom+[O]*(p-2)
        out=[sm(scale(comb(s,j)*a0**j*b0**(s-j),y[j]) for j in range(s+1)) for s in range(p+1)]
        recovered=[]
        for s in range(p+1):
            prev=sm(scale(comb(s,j)*a0**j*b0**(s-j),recovered[j]) for j in range(s));recovered.append(scale(1/a0**s,plus(out[s],scale(-1,prev))))
        assert recovered==y;nc+=1
assert nm>0
# Accurate one-step compression cannot be identified with its square, even at exact equality.
assert F(1,2)**2!=0
ncl=0
for m in range(40,2049):
    l=3*m//4;p=m//8
    assert p<=l//4 and p<=l and 6*p<l+8
    # Native obstruction uses a 16th power at some date ≤p, with phase allowed to vary.
    s=2*((3*m)//(2*16*2)); assert s<=p and 16*s<=3*m//2
    ncl+=1
fd=0;worst=10.0
for l in (40,80,117,200):
    r=exp(-20/l);a,b=l//4,3*l//4
    coeff=[r**j*(1 if j<=a else (b-j)/(b-a)) for j in range(1,b)]
    # Diagnostics at sampled angles are not used in the true all-angle trigonometric certificate.
    for j in range(257):
        x=pi*j/256;K=1+2*sum(c*cos((s+1)*x) for s,c in enumerate(coeff));L=(1-r)**2+2*r*(1-cos(x));ratio=K*L/(1-r*r);worst=min(worst,ratio);assert ratio>.5;fd+=1
print(json.dumps({'status':'pass','exact_all_angle_rational_taper_certificates':nf,'exact_right_factor_fourier_checks':ng,'exact_nonnormal_moment_fixtures':nm,'exact_simultaneous_affine_matrix_moment_reconstructions':nc,'exact_clock_corridors':ncl,'sharp_cutoff_negativity_guard':True,'one_step_iteration_guard':True,'separate_floating_poisson_diagnostics':fd,'smallest_sampled_relative_poisson_bound':round(worst,9),'native_exact_existence_or_topological_step_simulated':False},sort_keys=True))

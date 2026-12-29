#!/usr/bin/env python3
"""Independent exact finite schedules, stable pair metric, negative controls and native analytic checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import itertools,math,random,json,mpmath as mp
from collections import Counter
cnt=Counter()
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def plans(K):
    a,b=((1,6),(1,7)) if K==9 else ((1,0),(1,1))
    return [(b,[a],plus(a,b)),(neg(b),[a],minus(a,b)),(b,[a,a,neg(b)],plus(a,a)),(a,[b,b,neg(a)],plus(b,b))]
S=(-8,-7,-6,-1,0,1,6,7,8)
for K in range(9,2049,2):
  for j,seq,kf in plans(K):
    for l in seq:
        assert det(l,j)!=0
        assert [(a,b) for a,b in itertools.product((-1,1),S) if ((a-l[0])%K==0 and (-3*(a-l[0])+4*(b-l[1]))%K==0)]==[l]
        j=plus(l,j)
        assert abs(j[0])+abs(j[1])<=24
        cnt['exact_nonzero_Poisson_steps']+=1
    assert j==kf
assert Q(800,3)*4000*16000<2*10**10
assert Q(800,3)*(4000*10**12+Q(10**8*16000**2,2))<10**19
err=10**16
for _ in range(3):err=2*10**10*err+10**22
assert err<10**47
g=random.Random(44)
for case in range(6000):
    d=tuple(g.randint(-4000,4000) for _ in range(4))
    if case%4==0:e=plus(d,(case%3,0,0,0))
    elif case%4==1:e=neg(d)
    elif case%4==2:e=(0,0,0,0)
    else:e=tuple(g.randint(-4000,4000) for _ in range(4))
    if dot(d,e)<0:e=neg(e)
    a=plus(d,e);b=minus(d,e)
    F=sum((d[i]*d[j]-e[i]*e[j])**2 for i,j in itertools.product(range(4),repeat=2))
    assert 2*F==dot(a,a)*dot(b,b)+dot(a,b)**2
    assert dot(a,a)>=dot(d,d)+dot(e,e)
    if F==0:assert d==e
    cnt['global_quadratic_cone_identities']+=1
# Exact invariant of sums/squares on a four-dimensional integer cloud. If two
# unordered pairs agree in both moments all four ambient coordinates must match.
vv=list(itertools.product((-1,0,1),repeat=4));seen={}
for a,b in itertools.combinations_with_replacement(vv,2):
    key=plus(a,b)+tuple(a[i]*a[j]+b[i]*b[j] for i in range(4) for j in range(i,4))
    assert key not in seen;seen[key]=(a,b);cnt['exact_unordered_pair_moment_keys']+=1
# Higher-degree negative guard for just first and second harmonics on one circle:
# third roots have sum zero and squared sum zero, yet comprise three real atoms.
assert sum(complex(round(math.cos(2*math.pi*j/3),12),round(math.sin(2*math.pi*j/3),12)) for j in range(3))==0
mp.mp.dps=180; tau=mp.mpf("1e-80"); pi2=2*mp.pi; alpha=mp.atan2(4,-3)
def E(x):return mp.exp(2j*mp.pi*x)
def X(z):
    p,q=z;t=pi2*q;u=pi2*p-alpha
    c,s=mp.cos(t),mp.sin(t);C,S7=mp.cos(7*t),mp.sin(7*t)
    r=(1-C)*(1+c);rp=7*S7*(1+c)-(1-C)*s
    D=(1+C)*(1-c)/100;Dp=(-7*S7*(1-c)+(1+C)*s)/100
    return (7*S7-rp/10-(rp*s+r*c)/100-Dp*mp.cos(u),-D*mp.sin(u))
def add(z,d,h=1):return (z[0]+h*d[0],z[1]+h*d[1])
def kick(z,h):
    k1=X(z);k2=X(add(z,k1,h/2));k3=X(add(z,k2,h/2));k4=X(add(z,k3,h))
    return add(z,tuple((a+2*b+2*c+d)/6 for a,b,c,d in zip(k1,k2,k3,k4)),h)
def B(z,s):return kick(add(kick(z,-tau),(-1,0),s),tau)
def A(z,t):return add(z,(-3,4),t)
def R(z,s,t):return A(B(A(B(z,-s),-t),s),t)
def cr(z,s,t,u,v):return A(B(R(B(A(z,-u),-v),s,t),v),u)
coeff={0:Q(1),1:-Q(1,2),-1:-Q(1,2),7:Q(1,2),-7:Q(1,2),6:-Q(1,4),-6:-Q(1,4),8:-Q(1,4),-8:-Q(1,4)}
z=(mp.mpf(3)/17,mp.mpf(4)/23);worst=mp.mpf(0)
for K in (9,11):
    couples={}
    for j,seq,kf in plans(K):
        for l in seq:
            couples.setdefault(l,set()).add(j);j=plus(j,l)
    for l,js in couples.items():
        lu=-3*l[0]+4*l[1];lv=-l[0]
        s=mp.mpf(K//2)/K
        t=mp.mpf(max(range(K),key=lambda j:abs(E(mp.mpf(lu*j)/K)-1)))/K
        # Coefficients in negative momentum row are conjugates of reversed positive row.
        moment=mp.mpc(-3,-4)/5 if l[0]==1 else mp.mpc(-3,4)/5
        f=coeff[l[1]]
        cp=moment*mp.mpf(f.numerator)/f.denominator/200*(E(-t*lu)-1)*(1-E(-s*lv))
        assert abs(cp)>=mp.mpf(3)/800-mp.mpf('1e-160')
        blocks=[]
        for u,v in itertools.product(range(K),repeat=2):
            u,v=mp.mpf(u)/K,mp.mpf(v)/K
            blocks.append((E(lu*u+lv*v)/(K*K*tau*cp),cr(z,s,t,u,v)))
        for j in js:
            zj=E(dot(j,z));lam=-pi2*det(l,j);out=sum(w*(E(dot(j,zz))-zj) for w,zz in blocks)/lam
            er=abs(out-E(dot(plus(j,l),z)))
            assert er<mp.mpf("1e-63"),(K,l,j,er)
            worst=max(worst,er)
            cnt['genuine_180digit_DFT_Poisson_outputs']+=1
            cnt['genuine_grid_relator_summands']+=K*K
print(json.dumps({"status":"PASS","native_probe_max_scaled_error":mp.nstr(worst,9),**cnt},sort_keys=True))

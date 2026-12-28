#!/usr/bin/env python3
"""Finite constituent arithmetic, geometric-mean and weighted bad-count controls.
No native W6 analytic phase theorem or asymptotic pinned cancellation is simulated."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter,deque
from fractions import Fraction
from itertools import product,combinations
import math,random,json

def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mul(A,x):return tuple(sum(A[i][k]*x[k] for k in range(2)) for i in range(2))
def power(A,m):
    p=((1,0),(0,1))
    for _ in range(m):p=mm(p,A)
    return p
def subeye(A):return ((A[0][0]-1,A[0][1]),(A[1][0],A[1][1]-1))
def tr(A):return tuple(zip(*A))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def adj(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def q(x):return 2*x[0]**2-x[1]**2
L=((3,-4),(-2,3)); A=tr(L)
def size(m):return abs(det(subeye(power(L,m))))
def add(x,y,d):return tuple((a+b)%d for a,b in zip(x,y))
def sub(x,y,d):return tuple((a-b)%d for a,b in zip(x,y))
def toral_apply(T,x,d):return tuple(a%d for a in mul(T,x))
def roots(m):
    M=subeye(power(L,m));d=abs(det(M));seeds=tr(adj(M));todo=deque([(0,0)]);G={(0,0)}
    while todo:
        x=todo.popleft()
        for a in seeds:
            y=add(x,a,d)
            if y not in G:G.add(y);todo.append(y)
    assert len(G)==d and all(toral_apply(M,x,d)==(0,0) for x in G)
    return d,sorted(G)
def quadratic():
    ct=0
    for m in range(1,13):
        M=subeye(power(A,m));d=size(m)
        for u in product(range(-10,11),repeat=2):
            if u==(0,0):continue
            k=mul(M,u); assert q(u)!=0 and q(k)==-d*q(u) and 2*sum(t*t for t in k)>=d;ct+=1
    return ct

def orbit_data(m,d,G):
    oid={};per={}
    for x in G:
        if x in oid:continue
        orb=[x];y=toral_apply(L,x,d)
        while y!=x:orb.append(y);y=toral_apply(L,y,d)
        rid=min(orb)
        for y in orb:oid[y]=rid;per[y]=len(orb)
    return oid,per

def discrete():
    rng=random.Random(8227);fibers=0;configs=0;nonempty=0;valid_checks=0
    for m in range(2,7):
        d,G=roots(m);oid,per=orbit_data(m,d,G);primitive={x for x in G if per[x]==m};lost0=d-len(primitive)
        assert lost0<=sum(size(b) for b in range(1,m) if m%b==0)
        for b in range(1,m):
            T=subeye(power(L,b));c=Counter(toral_apply(T,x,d) for x in G);assert set(c.values())=={size(math.gcd(b,m))};fibers+=len(c)
        # Arbitrary nonconstant bounded log-modulus model; tests only deletion/Jensen algebra.
        logb={x:math.sin(2*math.pi*x[0]/d)+.5*math.cos(2*math.pi*x[1]/d) for x in G};mean=math.fsum(logb.values())/d;sup=max(map(abs,logb.values()))
        lagcap=sum(size(math.gcd(b,m)) for b in range(1,m))
        for r in range(2,6):
            tests=12 if m<=5 else 3
            for _ in range(tests):
                v=[(0,0)]+rng.sample(G[1:],r-1);assert len(set(v))==r;vals=[]
                for x in G:
                    y=[add(x,a,d) for a in v];valid=all(t in primitive for t in y) and len({oid[t] for t in y})==r
                    if valid:vals.append(sum(logb[t] for t in y))
                E=len(vals);lost=d-E;configs+=1;valid_checks+=d
                assert lost<=r*lost0+math.comb(r,2)*lagcap
                if E:
                    nonempty+=1;avg=math.fsum(vals)/E;assert abs(avg-r*mean)<=2*r*sup*lost/d+1e-10
                    assert math.log(math.fsum(math.exp(t) for t in vals)/E)>=avg-1e-10
    return fibers,configs,nonempty,valid_checks

def weighted():
    rng=random.Random(552);checks=0;gm=0
    for _ in range(1800):
        n=rng.randrange(1,30);W=[rng.randrange(1,100) for _ in range(n)];q0=Fraction(rng.randrange(0,10),10);B=[Fraction(rng.randrange(0,100),40) for _ in W];exc=[max(0,b-q0) for b in B];E=sum(w*w*e*e for w,e in zip(W,exc));ws=min(W);ids=rng.sample(range(n),rng.randrange(1,n+1));M=len(ids);we=sum(W[i] for i in ids)
        z=sum(exc[i] for i in ids)/M;zw=sum(W[i]*exc[i] for i in ids)/we
        # All comparisons squared and exact rational, no numerical norm slack.
        assert z*z<=E/(M*ws*ws);assert zw*zw<=E*M/(we*we)<=E/(M*ws*ws)
        t=Fraction(rng.randrange(1,30),20);ct=sum(e>t for e in exc);assert ct*ws*ws*t*t<=E;checks+=3
        vals=[rng.randrange(1,20) for _ in range(rng.randrange(1,12))];p=math.prod(vals);assert sum(vals)**len(vals)>=len(vals)**len(vals)*p;gm+=1
    return checks,gm

if __name__=='__main__':
    a=quadratic();b,c,d,e=discrete();f,g=weighted();print(json.dumps({'exact_annihilator_quadratic_cases':a,'exact_lag_fibers':b,'distinct_displacement_configurations':c,'nonempty_valid_configurations':d,'root_checks':e,'weighted_counting_rational_cases':f,'exact_geometric_mean_cases':g,'status':'PASS'},sort_keys=True));print('PASS: narrow finite algebra and arithmetic controls; native asymptotic proof is separate.')

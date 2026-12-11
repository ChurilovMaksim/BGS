#!/usr/bin/env python3
"""Fourth-order native phase coefficients and exact second-/third-degree sum collisions."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import combinations_with_replacement,product
from collections import defaultdict, Counter
from math import lcm,factorial
from hashlib import sha256
import sympy as sp,json
from replay_native_third_clock_local_action_jets import full

def ck(v,s):
    if not v:raise ArithmeticError(s)
def independent(P,rt,rows):
    iv=lambda x:pow(x%P,-1,P);I=pow(rt,7,P)
    def plus(u,v):
        c=dict(u)
        for k,r in v.items():c[k]=(c.get(k,0)+r)%P
        return {k:x for k,x in c.items() if x}
    sc=lambda u,a:{k:a*v%P for k,v in u.items()}
    def prod0(u,v):
        w=defaultdict(int)
        for (i,j),x in u.items():
            for (p,q),y in v.items():w[i+p,j+q]+=x*y
        return {k:x%P for k,x in w.items() if x%P}
    co=lambda i,j:{(i,j):iv(2),(-i,-j):iv(2)};si=lambda i,j:{(i,j):iv(2*I),(-i,-j):-iv(2*I)%P};one={(0,0):1};c7=co(7,0);c1=co(1,0);r=prod0(plus(one,sc(c7,-1)),plus(one,c1));t=prod0(plus(one,c7),plus(one,sc(c1,-1)));b=plus(sc(co(0,1),-3),sc(si(0,1),4));A=plus(plus(plus(plus(c7,sc(r,iv(10))),sc(prod0(r,si(1,0)),iv(100))),sc(one,-iv(10))),sc(prod0(t,b),iv(500)))
    def L(z):a,b=z;return [(3*a-4*b)%P,(-2*a+3*b)%P]
    def add(*v):return [sum(k)%P for k in zip(*v)]
    def scale(u,a):return [a*x%P for x in u]
    def J(v):return [-v[1]%P,v[0]]
    def dot(u,v):return sum(x*y for x,y in zip(u,v))%P
    def cls(h):
        out=[]
        for i in range(3):
            a,b=add(h[i],L(h[i-1]),L(L(h[i-2])));out.append([(7*a+10*b)*iv(14)%P,(5*a+7*b)*iv(14)%P]);
        return out
    n=0
    for row in rows:
        a,b=row['z'];Z=[]
        for i in range(3):
            z={}
            for m in range(4):
                for j in range(m+1):
                    h,l=m-j,j;z[h,l]=sum(c*pow(rt,(2*a*k+2*b*s)%28,P)*pow(I*k%P,h,P)*pow(I*s%P,l,P) for (k,s),c in A.items())%P
            Z.append(z);a,b=(3*a-4*b)%14,(-2*a+3*b)%14
        g=[[u[1,0],u[0,1]] for u in Z];X=list(map(J,g));U=cls(X)
        def Hess(i,v):return [sum(Z[i][2-j-k,j+k]*v[k] for k in (0,1))%P for j in (0,1)]
        def third(i,x,y):return [sum(Z[i][3-k-j-l,j+k+l]*x[k]*y[l] for k,l in product((0,1),repeat=2))%P for j in (0,1)]
        dx=lambda i,v:J(Hess(i,v));d2x=lambda i,x,y:J(third(i,x,y));Ain=[L(U[i-1]) for i in range(3)];V=cls([dx(i,add(Ain[i],scale(X[i],iv(2)))) for i in range(3)]);R=[]
        for i in range(3):
            y=Ain[i];x=X[i];v=L(V[i-1]);h=add(dx(i,v),scale(d2x(i,y,y),iv(2)),scale(add(d2x(i,y,x),dx(i,dx(i,y))),iv(2)),scale(add(d2x(i,x,x),dx(i,dx(i,x))),iv(6)));R.append(h)
        W=cls(R);ds=[sum(u[0,0] for u in Z)%P,sum(dot(g[i],U[i]) for i in range(3))%P,sum(dot(g[i],V[i])+iv(2)*dot(U[i],Hess(i,U[i])) for i in range(3))%P,sum(dot(g[i],W[i])+dot(U[i],Hess(i,V[i]))+iv(6)*dot(U[i],third(i,U[i],U[i])) for i in range(3))%P];mod=lambda e:sum(x*pow((rt+iv(rt))%P,j,P) for j,x in enumerate(e[:-1]))*iv(e[-1])%P;ck(ds==list(map(mod,row['jets'])),'independent third-order trajectory variation / fourth-order action vs exact harmonic ODE');n+=4
    return n

def isol():
    l=Q(19,10);h=Q(2);p=lambda z:z**6-7*z**4+14*z*z-7
    for _ in range(155):
        m=(l+h)/2
        if p(m)>0:h=m
        else:l=m
    def bounds(v):
        a=b=Q(0)
        for x in reversed(v[:-1]):
            y=[a*l,a*h,b*l,b*h];a=x+min(y);b=x+max(y)
        t=10**22;a=a*t/v[-1];b=b*t/v[-1];return a.numerator//a.denominator,-((-b.numerator)//b.denominator)
    return bounds

def groups(rows,h):
    probs=list(combinations_with_replacement(range(len(rows)),h));allrows=[probs];I=isol();D=[lcm(*(r['jets'][n][-1] for r in rows)) for n in range(4)];f=[[[v*(D[n]//s[-1]) for v in s[:-1]] for n,s in enumerate(r['jets'])] for r in rows];K=[[I(s) for s in r['jets']] for r in rows];out=[];coll=[]
    for n in range(4):
        new=[];mini=None
        for members in allrows:
            if len(members)==1:new.append(members);continue
            v=defaultdict(list)
            for c in members:v[tuple(map(sum,zip(*(f[k][n] for k in c))))].append(c)
            r=[]
            for y in v.values():
                c=y[0];low=sum(K[k][n][0] for k in c);hi=sum(K[k][n][1] for k in c);r.append((low,hi));new.append(y)
            r.sort()
            for x,y in zip(r,r[1:]):
                gap=y[0]-x[1];ck(gap>0,'every nonzero first scalar difference on actual embedding with directed integer intervals for real root in isolated quartic field');mini=gap if mini is None else min(gap,mini)
        allrows=new;out.append(dict(action_order=n+1,groups=len(new),minimum_actual_first_jet_gap_lower=None if mini is None else str(Q(mini,10**22)),minimum_actual_first_jet_gap_decimal=None if mini is None else float(Q(mini,10**22))));
        if n==2 and h==2:
            for group in allrows:
                if len(group)==1:continue
                ck(len(group)==2,'isolated single-pair degree-two resonances');a,b=group;ck(len(set(a+b))==4 and all(rows[i]['period']==3 for i in a+b),'four distinct primitive native cycles');P=(sum(Q(rows[i]['B']) for i in a)-sum(Q(rows[i]['B']) for i in b))%1;ck(not P,'identical bare total modulo 1 for every connected quartet');lo=sum(K[i][3][0] for i in a)-sum(K[i][3][1] for i in b);hi=sum(K[i][3][1] for i in a)-sum(K[i][3][0] for i in b);ck(lo>0 or hi<0,'physical real quartic splitting');coll.append(dict(left_z=[rows[i]['z'] for i in a],right_z=[rows[i]['z'] for i in b],delta_B_bare=str(P),diff_d3_numerator_at_denominator_1e22=[str(lo),str(hi)]))
    ck(len(probs)==len(allrows),'all low-degree sums separated by fourth jet');return out,coll

def walk(dmax):
    x=[Q(1)]+[Q(0)]*dmax
    for a in [9]*64+[4]:x=[sum(x[j]*Q(a**(n-j),factorial(n-j)**2) for j in range(n+1)) for n in range(dmax+1)]
    return [p*Q(factorial(n)**2,196**n) for n,p in enumerate(x)]
if __name__=='__main__':
    raw=full(3);rows=[];seen=set()
    for r in raw:
        key=tuple(r['jets'])
        if key not in seen:seen.add(key);rows.append(r)
    ck(len(rows)==66,'exact persistent coincident pair treatment');checks=[]
    for p in (7340033,998244353):
        g=pow(int(sp.primitive_root(p)),(p-1)//28,p);checks.append([p,independent(p,g,raw)])
    g,c=groups(rows,2);g1,c1=groups(rows,3);mom=walk(3);ck(mom==[Q(1),Q(145,49),Q(41725,2401),Q(364705,2401)] and len(c)==10 and Q(10*648,196**2)==Q(405,2401),'walk moments and four-orbit coherent plateau excess');print(json.dumps(dict(verify_modular_jet_entries=checks,symmetric_degree_two=g,symmetric_degree_three=g1,formal_frequency_count=len(rows),quartets=c,all_fourth_action_jets=[dict(z=r['z'],d3=r['jets'][3]) for r in raw],flat_terminal_energy_moments=list(map(str,mom)),intermediate_fourth_moment=str(mom[2]+Q(405,2401)),connected_plateau_excess='405/2401'),indent=2))

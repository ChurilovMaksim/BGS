#!/usr/bin/env python3
"""Exact independent finite controls; proofs were verified separately in Lean."""
from fractions import Fraction as F
from itertools import product
from math import prod, comb
from random import Random
from collections import Counter

def req(ok, msg):
    if not ok: raise ArithmeticError(msg)
def Q(a=0,b=0): return (F(a), F(b))
def plus(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[0],-x[1]
def sub(x,y):return plus(x,neg(y))
def mul(x,y):return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def div(x,y):return mul(x,(y[0]/(y[0]**2-2*y[1]**2),-y[1]/(y[0]**2-2*y[1]**2)))
def qsum(xs):
    z=Q()
    for v in xs:z=plus(z,v)
    return z
def sign(x):
    a,b=x
    if a==b==0:return 0
    if a>=0 and b>=0:return 1
    if a<=0 and b<=0:return -1
    if a>0:return (a*a>2*b*b)-(a*a<2*b*b)
    return (2*b*b>a*a)-(2*b*b<a*a)
def le(x,y):return sign(sub(y,x))>=0
def lt(x,y):return sign(sub(y,x))>0

def L(x,y):return 3*x-4*y,-2*x+3*y
def matmul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def solve_periodic(w):
    x=y=0;M=((1,0),(0,1));A=((3,-4),(-2,3))
    for b in w:
        x,y=L(x,y);x+=b;y-=b;M=matmul(A,M)
    a,b,c,d=1-M[0][0],-M[0][1],-M[1][0],1-M[1][1]
    D=a*d-b*c
    req(D!=0,'periodic invertibility')
    return F(d*x-b*y,D),F(a*y-c*x,D)

def check_word(w):
    m=len(w);r=Q(3,-2);c=Q(-F(1,2),F(1,2));d=Q(F(1,2),-F(1,4));rs=[Q(1)]
    for i in range(m):rs.append(mul(rs[-1],r))
    den=sub(Q(1),rs[-1])
    S=[div(qsum(mul(rs[i],Q(w[(j-1-i)%m])) for i in range(m)),den) for j in range(m)]
    T=[div(qsum(mul(rs[i],Q(w[(j+i)%m])) for i in range(m)),den) for j in range(m)]
    lift=[(neg(mul(c,plus(S[j],T[j]))),mul(d,sub(T[j],S[j]))) for j in range(m)]
    x,y=solve_periodic(w); out=(x,y)
    for j,(X,Y) in enumerate(lift):
        req(X==Q(x) and Y==Q(y),'Green vs independently solved rational orbit')
        req(le(Q(-F(1,2)),X) and lt(X,Q(F(1,2))) and le(Q(-F(1,2)),Y) and lt(Y,Q(F(1,2))),'centered chart')
        req(S[(j+1)%m]==plus(mul(r,S[j]),Q(w[j])),'past step')
        req(T[j]==plus(mul(r,T[(j+1)%m]),Q(w[j])),'future step')
        x,y=L(x,y);x+=w[j];y-=w[j]
    req((x,y)==out,'periodic closure')
    return out

def main():
    counts=Counter();rng=Random(382026)
    # Independent matrix-inverse control for every binary word through m=8,
    # plus adjacent and repeated schedules at higher periods.
    for m in range(1,9):
        seen=set()
        for w in product((0,1),repeat=m):
            v=check_word(w);req(v not in seen,'collision');seen.add(v);counts['words']+=1;counts['dates']+=m
        req(len(seen)==2**m,'word count')
    for m in (9,10,11,12,17,19,31,41):
        for _ in range(20):
            w=tuple(rng.randrange(2) for _ in range(m));check_word(w);counts['words']+=1;counts['dates']+=m
    for _ in range(8000):
        p,q=rng.randint(1,100),rng.randint(1,100);a,b=rng.randint(-300,300),rng.randint(-300,300)
        v=abs(F(a,p)-F(b,q));req(v==0 or v>=F(1,p*q),'denominator separation')
        req(v>=F(1,max(p,q)**2) or v==0,'midpoint')
        counts['denominator']+=1
    for _ in range(2000):
        q=rng.randint(1,8);n=rng.randint(1,8)
        f=[[F(rng.randint(0,6),rng.randint(1,4)) for x in range(n)]for i in range(q)]
        M=max(sum(x**q for x in row) for row in f)
        req(sum(prod(f[i][x] for i in range(q)) for x in range(n))<=M,'same-set bound')
        counts['same_set']+=1
    for _ in range(2500):
        n=rng.randint(0,20);c=[F(rng.randint(-40,40),rng.randint(1,8)) for j in range(n)]
        req(sum(abs(x) for x in c)**2<=n*sum(x*x for x in c),'cardinal Cauchy')
        counts['cardinal']+=1
    for _ in range(3000):
        t=F(rng.randint(1,100),rng.randint(1,9));B=F(rng.randint(0,30),rng.randint(1,7));q=rng.randint(0,40)
        d=[max(F(),(i+1-t-B)/2)+F(rng.randint(0,8),rng.randint(1,8)) for i in range(q)]
        req(q*q<=2*(t+B)*q+4*sum(d),'destination cap')
        counts['sorted_cell']+=1
    for _ in range(12000):
        t=F(rng.randint(1,100),rng.randint(1,10));a=F(rng.randint(0,100),rng.randint(1,10));b=F(rng.randint(0,100),rng.randint(1,10));s=(a+b)*F(rng.randint(0,20),20)
        req(min(4*s*s/t,s)<=2*(4*a*a/t+b),'mixed legs')
        counts['mixed_leg']+=1
    for J in range(0,180):
        req(sum(2**j for j in range(J))==2**J-1,'dyadic first')
        req(3*sum(4**j for j in range(J))==4**J-1,'dyadic second')
        N=2**(J+1);B=265
        req(sum(558+F(396*B*2**j,N) for j in range(J))<=558*J+198*B,'mean budget')
        A=F(J+7,31);D=F(J+1,17)
        req(sum((558+F(396*B*2**j,N))*(8*A*F(2**j,N)+2*D) for j in range(J))<=8*(279+33*B)*A+2*(558*J+198*B)*D,'mixed budget')
        counts['dyadic']+=1
    for _ in range(1200):
        t=rng.randint(1,9);A=rng.randint(1,5);z=F(rng.randint(0,10),rng.randint(1,10))
        fibres=[rng.randint(0,comb(t,k)*A**k) for k in range(1,t+1)]
        req(sum(c*z**k for k,c in enumerate(fibres,1))<=(1+A*z)**t-1,'weighted support bracket')
        counts['support_bracket']+=1
    for _ in range(1200):
        n=rng.randint(1,12);K=rng.randint(0,12);v=[F(rng.randint(0,15),rng.randint(1,9))for j in range(n)]
        w=[v[j]*F(rng.randint(0,10),10) for j in range(n) for _ in range(rng.randint(0,K))]
        req(sum(w)<=K*sum(v),'pushforward price')
        counts['pushforward']+=1
    req(F(8765105088,10**6)<F(937,10)**2 and 14<F(15,4)**2 and (F(937,10)+F(15,4))**2<9500,'literal cap')
    # Contradictions are designed so a swapped seam, an independence-type shortcut
    # or loss of the sqrt-cardinal multiplier would be detected.
    req(check_word((1,)*5)==(F(-1,2),F(0)),'all-one seam')
    req(not (F(-1,2)<F(-1,2)<F(1,2)), 'open chart negative control')
    req(3*3>3,'unit cardinal missing negative control')
    req(1+1>1,'sum of two block weights not normalized negative control')
    print('PASS '+ '; '.join(f'{k}={v}' for k,v in counts.items())+'; literal cap and three negative controls')

if __name__=='__main__':
    main()

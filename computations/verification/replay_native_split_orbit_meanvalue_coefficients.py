"""Arithmetic controls for the specialized double-sum argument."""
from math import comb, factorial
from random import Random

def req(cond):
    if not cond:
        raise ArithmeticError("p-adic polynomial coefficient")

def vp(x):
    r=0
    while x and x%7==0:
        x//=7;r+=1
    return r if x else 10**8

def root2(t):
    x=3;q=7
    for _ in range(1,t):
        x=next(x+j*q for j in range(7) if ((x+j*q)**2-2)%(7*q)==0)
        q*=7
    return x
rng=Random(550714)
checked=0
for s,b in ((36,9),(64,12),(104,21),(224,28),(500,59)):
    mod=7**s
    u=(3+2*root2(s))%mod
    D=3*7**(b-1)
    theta=[]
    for v in (u,pow(u,-1,mod)):
        x=pow(v,D,mod)
        req((x-1)%7**b==0)
        theta.append((x-1)//7**b)
    req(theta[0]%7 and (theta[0]+theta[1])%7==0)
    R=(s-1)//b
    coefs=[[1]]
    for k in range(1,R+1):
        p0=coefs[-1]; p1=[0]*(k+1)
        for j,c in enumerate(p0):
            p1[j]-=(k-1)*c;p1[j+1]+=c
        coefs.append(p1)
    for it in range(30):
        A=rng.randrange(1,mod); B=rng.randrange(1,mod)
        if it%3==0:A=A//7*7;B=B//7*7+1
        if it%3==1:B=B//7*7;A=A//7*7+1
        if it%3==2:A=A//7*7+2;B=B//7*7+4
        h=[(A*pow(theta[0],j,mod)+B*pow(theta[1],j,mod))%mod for j in range(R+1)]
        req(all(h[j]%7 or h[j+1]%7 for j in range(R)))
        G=[]
        for j in range(R+1):
            v=sum(7**(b*(i-j))*h[i]*(factorial(R)//factorial(i))*coefs[i][j] for i in range(j,R+1))
            if h[j]%7:req(vp(v)==vp(factorial(R)//factorial(j)))
            G.append(v)
        for _ in range(4):
            x=rng.randint(1,1000);y=rng.randint(1,1000)
            a=sum(7**(b*j)*h[j]*comb(x*y,j) for j in range(R+1))
            c=(A*pow(u,D*x*y,mod)+B*pow(u,-D*x*y,mod))%mod
            req((a-c)%mod==0)
            req(sum(7**(b*j)*G[j]*(x*y)**j for j in range(R+1))==factorial(R)*a)
            checked+=1
print(f'PASS: {checked} exact binomial product shifts and primitive coefficient denominator controls')

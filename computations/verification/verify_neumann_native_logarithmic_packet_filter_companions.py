#!/usr/bin/env python3
"""Finite constituent checks for uniform-phase, purity and bilateral entropy companions.
No Gibbs conditional dimension, semiclassical limit, or native rank theorem formalized.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
import random


def need(ok,what):
    if not ok: raise RuntimeError(what)


def check_phase():
    n=0;rng=random.Random(1817)
    for H in range(1,31):
        a=[rng.randrange(-7,8) for j in range(H)];a=[0]+a+[0]
        for z in (1+0j,-1+0j,1j,-1j):
            c={j:a[j+1]*z**(-j) for j in range(H)}
            Qminus={j:c.get(j-1,0)-z*c.get(j,0) for j in range(H+1)}
            for k in range(H+1):
                j=k-1
                expected=z**(-j)*(a[j+1]-a[j+2])
                need(Qminus[k]==expected,'arbitrary phase sine filter difference')
                need(abs(Qminus[k])**2==(a[j+1]-a[j+2])**2,'phase coefficient abs invariant');n+=2
    for p in (3,5,7,9):
        for a,b,c,d in product(range(p),repeat=4):
            for t in (0,1,p-1):
                # factorization of affine hyperplane character exponent
                # for theta4=theta1+theta2−theta3−t.
                u,v,w=(rng.randrange(p) for _ in range(3));q=(u+v-w-t)%p
                lhs=(a*u+b*v-c*w-d*q)%p
                rhs=((a-d)*u+(b-d)*v+(d-c)*w+d*t)%p
                need(lhs==rhs,'affine character identity')
                if a==b==c==d:need(lhs==d*t%p,'affine common character')
                n+=1
    return n


def check_trim():
    rng=random.Random(1293);cnt=0
    for d in range(2,30):
        # Complete outgoing orthonormal basis repeated d times as a finite
        # tight frame. Each source cell mass 1/d², conditionals positive diagonal.
        for trial in range(15):
            D=[]
            for _ in range(d*d):
                a=[F(rng.randrange(1,12)) for i in range(d)];m=sum(a);D.append([x/m for x in a])
            ops=[max(a) for a in D];q=sum(ops)/F(d*d)
            thr=min(F(1),4*q); good=[j for j,o in enumerate(ops) if o<=thr]
            need(F(d*d-len(good),d*d)<=q/thr,'Markov cell trim')
            # Ω=sum p |out><out| tensor D_cell diagonal here.
            cap=[F(0)]*(d*d)
            for j in good:
                i=j//d
                for k,x in enumerate(D[j]):cap[i*d+k]+=x/F(d*d)
            need(max(cap)<=thr/d,'conditional-to-coherent cap')
            need(sum(cap)==F(len(good),d*d),'trim subprob trace')
            cnt+=3
    return cnt


def check_chain():
    rng=random.Random(1293);count=0
    # Finite exact conditional chain of names on a factor class.
    for M in range(2,5):
        for n in range(1,5):
            names=list(product(range(M),repeat=n))
            for _ in range(15):
                weights=[rng.randrange(1,5) for x in names];total=sum(weights)
                for name,w in zip(names,weights):
                    prev=total;p=F(1)
                    for j in range(n):
                        now=sum(v for y,v in zip(names,weights) if y[:j+1]==name[:j+1])
                        p*=F(now,prev);prev=now
                    need(p==F(w,total),'exact conditional atom chain');count+=1
    return count


def check_bilateral():
    cnt=0
    # Finite invariant group source (a,b) -> (L a,L b), factor a+b,
    # uniform conditional fibre; exact distribution shift of cylinders.
    for p in (3,5,7,9,11):
        lam=2;inv=pow(lam,-1,p)
        def T(y,j):return tuple((pow(lam,j,p) if j>=0 else pow(inv,-j,p))*a%p for a in y)
        def symbol(y):return (y[0]%2,y[1]%2)
        for n in range(1,6):
            for y in product(range(p),repeat=2):
                t=sum(y)%p;w=T(y,-n);t2=sum(w)%p
                A=[symbol(T(y,j)) for j in range(-n,n+1)]
                B=[symbol(T(w,j)) for j in range(2*n+1)]
                need(A==B,'bilateral-forward name shift')
                f1=sum([symbol(T((u,(t-u)%p),j)) for j in range(-n,n+1)]==A for u in range(p))
                f2=sum([symbol(T((u,(t2-u)%p),j)) for j in range(2*n+1)]==B for u in range(p))
                need(F(f1,p)==F(f2,p),'conditional bilateral atom mass shift');cnt+=2
            for i in range(n):
                translated=set(range(-n-i,2*n-i))
                # generic expanded Q-window translated by date remains contains fixed [-n,n]
                need(set(range(-n,n+1))<=translated,'expanded conditioning window')
                cnt+=1
    return cnt


def check_bad_names():
    cnt=0;rng=random.Random(1307)
    for M in range(2,5):
        for n in range(1,8):
            for _ in range(12):
                ref=tuple(rng.randrange(M) for i in range(n)); bad={i for i in range(n) if rng.random()<.3}
                ct=sum(all(y[i]==ref[i] for i in range(n) if i not in bad) for y in product(range(M),repeat=n))
                need(ct==M**len(bad),'bad-date candidate names count');cnt+=1
    return cnt


def check_beta():
    b=1/(1+F(1,10**70)); lower=1-2*F(1,10**155);beta=1-F(1,10**69)
    eps=F(1,10**72); slack=F(1,10**72)
    theta=b*(F(1,2)-eps)-slack
    need(0<theta<b*(F(1,2)-eps),'bilateral theta margin')
    need(2*theta*(lower-2*slack)>beta,'near cubic numerical entropy margin')
    need(beta<min(F(1),b*lower),'target strict exponent')
    return 3


def main():
    print('PASS arbitrary phase sine index and affine zero-plane chars:',check_phase(),flush=True)
    print('PASS scalar conditional covariance trim/cap:',check_trim(),flush=True)
    print('PASS exact finite conditional information chain products:',check_chain(),flush=True)
    print('PASS conditional bilateral name shift and expanded factor window:',check_bilateral(),flush=True)
    print('PASS boundary bad-date candidate name counting:',check_bad_names(),flush=True)
    print('PASS exact near-cubic entropy numeric margins:',check_beta(),flush=True)
    print('Scope: finite algebraic constituents, neither entropy convergence nor actual quantum asymptotic certified.')

if __name__=='__main__':main()

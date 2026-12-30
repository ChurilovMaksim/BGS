#!/usr/bin/env python3
"""Finite arithmetic, stable moments, resonance edge profiles and raw odd operator checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from collections import deque
from math import gcd,lcm
from random import Random
import sys
import mpmath as mp

def tent(m,M): return max(F(0),1-abs(F(2*m,M)-3))
def counts():
    s=[2,6]; prim=[0]; total=0
    for h in range(1,257):
        if h>=len(s):s.append(6*s[-1]-s[-2])
        div=[d for d in range(1,h) if h%d==0]
        e=s[h]-2-sum(d*prim[d] for d in div)
        assert e>0 and e%h==0
        prim.append(e//h)
        total+=sum(prim[d] for d in div+[h])
        if h>=10: assert 5*h*total<7*(s[h]-1) # lambda^h > s_h-1
    return total

def pigeon():
    rng=Random(63021); hits=0; nontrivial=0
    for r in range(1,5):
        for Q in range(2,7):
            for k in range(15):
                den=(17,37,43,82,123)[k%5]; nums=[rng.randint(0,den-1) for _ in range(r)]
                if k%4==0: nums[-1]=nums[0] # include dependent coordinates
                residue=(1,3,5,7)[k%4]; mod=(4,9,13,16,6)[k%5]; D=lcm(8,mod); L=101+k
                seen={}
                for j in range(Q**r+1):
                    cell=tuple((Q*((j*D*L*a)%den))//den for a in nums)
                    if cell in seen:
                        q=j-seen[cell]; N=residue+D*L*q
                        assert 1<=q<=Q**r and (N-residue)%8==(N-residue)%mod==0
                        for a in nums:
                            res=(q*D*L*a)%den
                            assert Q*min(res,den-res)<den
                        nontrivial+=q>1; hits+=1; break
                    seen[cell]=j
                else: assert False, 'pigeonhole collision absent'
    assert nontrivial>20
    return hits,nontrivial

def calibration(mutate=False):
    from itertools import product
    for M in range(1,251):
        var=2*sum(m*tent(m,M)**2 for m in range(M+1,2*M))/F(M*M)
        exact=1+F(2 if M%2==0 else -1,M*M)
        assert var==exact+int(mutate),'CUE Haar variance edge / deliberate mutation'
        for k in range(1,M//2+1): assert M*tent(2*M-k,M)==2*k
    for z,b in product([F(1,2),F(-2,3),F(4,5),F(-1,4),F(-7,8)],range(1,61)):
        assert (1-z)**2*sum(k*z**k for k in range(1,b+1))==z-(b+1)*z**(b+1)+b*z**(b+2)
    # equal multiplicities at opposite poles: every odd trace vanishes but the band escapes
    for M in (17,47,101,227):
        rho=F(5,4); ps=[rho**m+(-rho)**m for m in range(2*M+1)]
        assert all(ps[m]==0 for m in range(1,2*M,2)); assert ps[2*M-2]==2*rho**(2*M-2)
        lower=2*tent(2*M-2,M)**2*ps[2*M-2]**2/(M**2)
        v=2*sum(tent(m,M)**2*ps[m]**2 for m in range(M+1,2*M))/(M**2)
        assert v>=lower>0
    # Non-normal bounded-radius Jordan block: trace does not pick up a polynomial factor.
    J=mp.matrix([[1,7],[0,1]])
    for m in (1,2,3,13,25):
        assert (J**m)[0,1]==7*m and tr(J**m)==2

def tr(A): return sum(A[j,j] for j in range(A.rows))
def ee(t):return mp.exp(2j*mp.pi*t)
def maxabs(A):return max(abs(A[i,j]) for i in range(A.rows) for j in range(A.cols))
def bare_actions(m):
    a,b,c,d=1,0,0,1
    for _ in range(m):a,b,c,d=3*a-2*b,-4*a+3*b,3*c-2*d,-4*c+3*d
    a-=1;d-=1; D=b*c-a*d
    g1=(-d,c);g2=(b,-a);todo=deque([(0,0)]);seen={(0,0)};l=[]
    while todo:
        x,y=todo.popleft(); r1=a*x+b*y;r2=c*x+d*y
        assert r1%D==r2%D==0
        n1=r1//D;n2=r2//D
        l.append(((y*n1-x*n2)%(2*D),(-1)**((n1*n2)%2)))
        for gx,gy in (g1,g2):
            z=((x+gx)%D,(y+gy)%D)
            if z not in seen:seen.add(z);todo.append(z)
    assert len(l)==D
    return D,l

def actual():
    mp.mp.dps=112; tau=mp.mpf('1e-80'); tol=mp.mpf('1e-99'); pi=mp.pi; raw=0; rejected=0
    acts=[bare_actions(m) for m in range(1,5)]
    for N in (3,5,7,9,11):
        root=[ee(mp.mpf(j)/N) for j in range(N)];i8=pow(8,-1,N);alpha=mp.mpc(-3,-4)/5
        T=mp.matrix(N);A=mp.matrix(N);r=lambda k:(1-mp.cos(14*pi*k/N))*(1+mp.cos(2*pi*k/N))
        for x in range(N):
            for y in range(N):T[x,y]=root[(-i8*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
            A[x,x]=mp.cos(14*pi*x/N)+r(x)/10+r(x)*mp.sin(2*pi*x/N)/100-mp.mpf(1)/10
            A[x,(x+1)%N]=alpha*r((x+(N+1)//2)%N)/200
            A[(x+1)%N,x]=mp.conj(A[x,(x+1)%N]);
        U=mp.expm(1j*N*tau*A)*T
        assert maxabs(A-A.H)<tol and maxabs(U.H*U-mp.eye(N))<tol
        assert maxabs(U-T)>tau/100 # not bare even for the N=7 scalar, suppressed in binary64
        zeta=ee(mp.mpf(3*N-1)/8)
        for m,(D,actions) in enumerate(acts,1):
            den=2*D; roots=[ee(mp.mpf(j)/den) for j in range(den)]
            g=sum(s*roots[(N*t)%den] for t,s in actions)*zeta**m/mp.sqrt(D)
            actual_t=tr(T**m);assert abs(actual_t-g)<tol,(N,m,actual_t,g)
            bad=sum(roots[(N*t)%den] for t,s in actions)*zeta**m/mp.sqrt(D)
            rejected+=abs(bad-actual_t)>mp.mpf('.01');raw+=1
        M=4; grid=37; p={m:tr(U**m) for m in range(M+1,2*M)}
        c={m:mp.mpf(tent(m,M).numerator)/tent(m,M).denominator/M*p[m] for m in p}
        L=[2*mp.re(sum(v*ee(-mp.mpf(m*j)/grid) for m,v in c.items())) for j in range(grid)]
        assert abs(sum(L)/grid)<tol and abs(sum(v*v for v in L)/grid-2*sum(abs(v)**2 for v in c.values()))<tol
    assert rejected>0
    return raw,rejected

if __name__=='__main__':
    mutate='--negative-control' in sys.argv
    counts();h,n=pigeon();calibration(mutate);r,b=actual()
    print(f'PASS: exact primitive counts H=1..256 (247 list bounds); {h} rational box returns incl {n} nontrivial; 250 exact CUE variances; 300 endpoint kernel identities; 4 opposite-pole and 5 nonnormal controls; {r} bare orbit traces (winding deletion disagrees in {b}); 5 literal-kick 112-digit common-origin variance/unity checks. No asymptotic inference from finite tests.')

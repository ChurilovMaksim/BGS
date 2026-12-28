#!/usr/bin/env python3
"""Finite modular-weight, Weyl skew-generator, cycle and projection controls.
Exact rational kernels; no finite numerical claim of the native asymptotic rate."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product, permutations
from fractions import Fraction as F
from math import gcd
import random
import sympy as sp


def cen(x,n): return (x+n//2)%n-n//2
def length(k,n): return sum(abs(cen(x,n)) for x in k)
def shift(k,l,n): return tuple(cen(x+y,n) for x,y in zip(k,l))

def modular_checks():
    shifts=[(1,0),(-1,0),(0,1),(0,-1),(7,-5),(-7,5),(3,4),(-3,-4)]
    num=bare=weyl=0
    for n in (3,5,7,9,11,21,41):
        inv2=(n+1)//2
        for k in product(range(-n//2+1,n//2+1),repeat=2):
            a=1+length(k,n)
            transformed=((3*k[0]+4*k[1]),(2*k[0]+3*k[1]))
            assert length(transformed,n)<=7*length(k,n);bare+=1
            for l in shifts:
                kk=shift(k,l,n);b=1+length(kk,n);L=sum(abs(x) for x in l)
                assert abs(a-b)<=L and a<=b*(1+L) and b<=a*(1+L)
                for s in (1,2,3,7):
                    # exact cleared version of the mean-value ratio bound
                    assert a*abs(a**(2*s)-b**(2*s)) <= 2*s*L*(1+L)**(3*s-1)*a**s*b**s
                    num+=1
                om=k[0]*l[1]-l[0]*k[1]
                # Exact modular half exponents reverse sign under the reverse edge.
                lo=(-l[0],-l[1]);om2=kk[0]*lo[1]-lo[0]*kk[1]
                assert (inv2*om+inv2*om2)%n==0
                assert abs(om)<=L*length(k,n)
                weyl+=1
    print(f"Exact centered modular wrap: {num} weight-ratio, {bare} cat length, {weyl} Weyl reverse-phase tests.")


def matvec(A,x): return [sum(a*b for a,b in zip(row,x)) for row in A]
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def sub(x,y): return [a-b for a,b in zip(x,y)]
def norm2(x): return dot(x,x)

def skew_energy():
    rng=random.Random(1939);num=0
    for n in (3,5,9,15):
        labels=list(range(-n//2+1,n//2+1));index={k:i for i,k in enumerate(labels)}
        L=[[F(0)]*n for _ in range(n)]
        for k in labels:
            j=cen(k+1,n);p=index[k];q=index[j];a=F(min(abs(k),abs(j)))
            L[q][p]+=a;L[p][q]-=a
        assert all(L[i][j]==-L[j][i] for i,j in product(range(n),repeat=2))
        for s in (1,2,3):
            w=[(1+abs(k))**s for k in labels]
            C=[[(w[i]**2-w[j]**2)*L[i][j] for j in range(n)] for i in range(n)]
            normalized=[[F(C[i][j],w[i]*w[j]) for j in range(n)] for i in range(n)]
            cap=max(sum(abs(x) for x in row) for row in normalized)
            for _ in range(20):
                f=[F(rng.randrange(-3,4),rng.randrange(1,4)) for i in range(n)]
                Lf=matvec(L,f);weighted=[u*u*x for u,x in zip(w,f)]
                derivative=2*dot(weighted,Lf)
                assert derivative==dot(f,matvec(C,f))
                energy=sum(u*u*x*x for u,x in zip(w,f))
                assert abs(derivative)<=cap*energy
                num+=1
    print(f"Exact skew-generator weighted energy identities and Schur budgets: {num}.")


def cycle_roots():
    z=sp.Symbol('z');num=0;perms=0
    for n in (3,5,7,9,15,21,41):
        cyclo=sp.Poly(sp.cyclotomic_poly(n,z),z)
        for ell in range(1,n):
            counts=[0]*n
            for i in range(n):counts[(ell*i)%n]+=1
            p=sp.Poly(sum(c*z**i for i,c in enumerate(counts)),z)
            assert p.rem(cyclo).is_zero
            assert gcd(ell,n)<n
            num+=1
        for r in range(1,min(n,6)):
            for p in permutations(range(r)):
                seen=set();cycles=[]
                for i in range(r):
                    if i in seen:continue
                    j=i;c=0
                    while j not in seen:seen.add(j);c+=1;j=p[j]
                    cycles.append(c)
                assert sum(cycles)==r and all(1<=c<n and c%n!=0 for c in cycles)
                perms+=1
    print(f"Exact cyclotomic primitive seed: {num} vanishing root sums, {perms} permutation cycle checks.")


def projection_sequence():
    rng=random.Random(1907);num=0
    V=[[F(3,5),F(-4,5),F(0)],[F(4,5),F(3,5),F(0)],[F(0),F(0),F(1)]]
    for _ in range(60):
        x=y=[F(1),F(0),F(0)];tail=F(0)
        for j in range(1,16):
            S={i for i in range(3) if rng.getrandbits(1)}
            y=matvec(V,y);x=[a if i in S else F(0) for i,a in enumerate(matvec(V,x))]
            tail+=sum(a*a for i,a in enumerate(y) if i not in S)
            assert norm2(sub(x,y))<=j*tail
            assert norm2(x)<=1 and norm2(y)==1;num+=1
    print(f"Exact sequential projection deviation budgets (Cauchy-squared form): {num}.")

if __name__=='__main__':
    modular_checks();skew_energy();cycle_roots();projection_sequence()

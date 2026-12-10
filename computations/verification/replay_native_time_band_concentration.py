#!/usr/bin/env python3
"""Exact finite controls for band-energy gradients and the disjoint-bin variance budget."""
from fractions import Fraction as Q
from itertools import product
import json

def add(a,b):
    return a[0]+b[0],a[1]+b[1]

def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]

def conj(a):
    return a[0],-a[1]

def scaled(a,c):
    return a[0]*c,a[1]*c

def norm(a):
    return a[0]**2+a[1]**2

def sumc(a):
    out=(Q(0),Q(0))
    for z in a: out=add(out,z)
    return out

def need(ok):
    if not ok: raise ArithmeticError("native time-band control failed")

def run():
    roots=((1,0),(0,1),(-1,0),(0,-1))
    n=4
    first=[Q(0)]*n
    second=[Q(0)]*n
    mass_count=grad_count=0
    peak=Q(0)
    for z in product(roots,repeat=n):
        masses=[norm(sumc(mul(z[k],roots[(-j*k)%n]) for k in range(n)))/n**2 for j in range(n)]
        need(sum(masses)==1)
        for j in range(n):
            first[j]+=masses[j]
            second[j]+=masses[j]**2
        d=max(masses)
        for M in (-11,0,17):
            a=[Q((i%3)+1,3) for i in range(13)]
            b=[scaled(sumc(mul(conj(z[x]),z[(x-m)%n])
                           for x in range(n)),Q(1,n)) for m in range(M,M+len(a))]
            H=sum(t*norm(c) for t,c in zip(a,b))
            grads=[]
            for x in range(n):
                vals=[]
                for i,(t,c) in enumerate(zip(a,b)):
                    m=M+i
                    diff=add(mul(conj(z[(x+m)%n]),z[x]),
                             scaled(mul(conj(z[x]),z[(x-m)%n]),-1))
                    db=scaled(mul(roots[1],diff),Q(1,n))
                    vals.append(2*t*mul(conj(c),db)[0])
                grads.append(sum(vals))
            e=sum(g*g for g in grads)
            need(e<=128*d*H)
            if d*H: peak=max(peak,e/(d*H))
            grad_count+=1
        mass_count+=1
    need(all(x/mass_count==Q(1,n) for x in first))
    var=sum(s/mass_count-(m/mass_count)**2 for m,s in zip(first,second))
    need(var==Q(3,16) and var<=Q(1,n))
    return {"exact_preparations":mass_count,"exact_native_form_gradient_checks":grad_count,
            "largest_normalized_gradient_fixture":str(peak),
            "exact_total_disjoint_bin_variance":str(var),
            "scope":"rational finite cyclic shift controls, not physical form-factor data"}

if __name__=="__main__":
    print(json.dumps(run(),indent=2))

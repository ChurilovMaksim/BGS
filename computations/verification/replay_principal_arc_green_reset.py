#!/usr/bin/env python3
"""Exact Green-kernel and Taylor reset combinatorics (no trace asymptotics)."""
from fractions import Fraction as Q
from random import Random
import json

def ck(p, msg):
    if not p:
        raise ArithmeticError(msg)

def us(l):
    u=[0,1]
    while len(u)<=l:
        u.append(6*u[-1]-u[-2])
    return u

def gg(u,l,i,j):
    if i==0 or i==l or j==0 or j==l:
        return Q(0)
    return Q(u[min(i,j)]*u[l-max(i,j)],u[l])

def run():
    rng=Random(5190221)
    count=dict(green_entries=0, subinterval_dominance=0, row_bounds=0,
               reset_patterns=0, reset_sites_in_busy_run=0,
               positive_order=0, subarc_checks=0)
    for l in range(2,35):
        u=us(l)
        for i in range(1,l):
            line=[gg(u,l,i,j) for j in range(1,l)]
            ck(sum(line)<=Q(1,4) and line[i-1]>=Q(1,6),'Green row/diagonal')
            count['row_bounds']+=1
            for j in range(1,l):
                g=gg(u,l,i,j)
                ck(6*g-gg(u,l,i-1,j)-gg(u,l,i+1,j)==(i==j),'Green inverse recurrence')
                count['green_entries']+=1
    for _ in range(500):
        l=rng.randrange(5,70); a=rng.randrange(l-3); b=rng.randrange(a+2,l+1)
        u=us(l)
        for i in range(a+1,b):
            for j in range(a+1,b):
                ck(gg(u,b-a,i-a,j-a)<=gg(u,l,i,j),'subinterval Green monotonicity')
                count['subinterval_dominance']+=1
    for n in (3,17,101,8191,10**18+3,10**60+9):
        H=2
        while 5**(H-2)<16*n:
            H+=1
        for k in (0,1,2,4,8):
            l=51*k+2*H+4
            u=us(l)
            for _ in range(18):
                orders=[0]*(l+1)
                for q in range(k):
                    orders[rng.randint(1,l)]+=1
                w={i:36*orders[i]+orders[i+1] for i in range(1,l) if orders[i] or orders[i+1]}
                jv={i:sum((gg(u,l,i,j)*v for j,v in w.items()),Q(n-1,u[l])*(u[l-i]+u[i])) for i in range(H,l-H+1)}
                possible=[i for i in range(H+1,l-H-1) if all(jv[q]<1 for q in (i-1,i,i+1,i+2))]
                ck(possible,'four-site reset for complete order profile')
                mid=possible[0]
                ck(orders[mid+1]==0,'zero middle kick')
                count['reset_patterns']+=1
                count['positive_order']+=bool(k)
                count['reset_sites_in_busy_run']+=any(orders[max(H,mid-3):min(l-H+1,mid+4)])
                left=Q(n-1,u[mid])*u[1]+sum((gg(u,mid,mid-1,j)*v for j,v in w.items() if j<mid),Q(0))
                lr=l-mid-1
                right=Q(n-1,u[lr])*u[1]+sum((gg(u,lr,1,j-mid-1)*v for j,v in w.items() if j>mid+1),Q(0))
                ck(left<=jv[mid-1] and right<=jv[mid+2], 'subarc adjacent Green reset domination')
                count['subarc_checks']+=2
    return count

if __name__=='__main__':
    print(json.dumps({'scope':'exact rational finite controls for Dirichlet Green inverse, reset edge rule and gluing envelopes',**run()},indent=2))

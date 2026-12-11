#!/usr/bin/env python3
"""Cubic diagonal alias plus operator-norm guard for the native sign-of-kick test."""
from fractions import Fraction as Q
from itertools import product
import json

def need(ok):
    if not ok:
        raise ArithmeticError("native cubic alias guard failed")

def cm(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]

def main():
    r={0:4,1:2,-1:2,-6:-1,6:-1,7:-2,-7:-2,8:-1,-8:-1}
    d={k:(Q(2000*(abs(k)==7)+100*r.get(k,0)-400*(k==0),4000),
           Q(5*(r.get(k+1,0)-r.get(k-1,0)),4000)) for k in range(-9,10)}
    d3={}
    for i,j,k in product(d,repeat=3):
        a,b=cm(cm(d[i],d[j]),d[k])
        u,v=d3.get(i+j+k,(Q(0),Q(0)))
        d3[i+j+k]=u+a,v+b
    need(d3[0]==(Q(-273,20000),0))
    need(all(d3[i][0]==d3[-i][0] and d3[i][1]==-d3[-i][1] for i in d3))
    rows={}
    for n in range(3,28,2):
        a=sum(z[0] for k,z in d3.items() if k%n==0)
        b=sum(z[1] for k,z in d3.items() if k%n==0)
        need(b==0 and abs(a)>Q(19,10000))
        rows[n]=str(a)
    err=6*Q(77,50)*4/40000
    need(err<Q(1,1000)<Q(19,10000) and Q(273,20000)>Q(19,10000))
    print(json.dumps({"scope":"exact Fourier aliases of the diagonal cube and an absolute two-bond upper bound, not a phase-gap or distributional test","diagonal_cube_odd_aliases":rows,"unaliased_cube":str(d3[0][0]),"strict_abs_lower_alias":str(Q(19,10000)),"upper_two_bond_correction":str(err),"conclusion":"Tr(A_N^3) nonzero for every odd N>=3, by finite frequency radius 27 plus the Jacobi identity in the proof"}, indent=2,sort_keys=True))
if __name__=="__main__":
    main()

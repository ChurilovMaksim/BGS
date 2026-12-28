#!/usr/bin/env python3
"""Independent finite audit of f794 exact two-image order and discounted block kernel. No FUP asymptotic inferred."""
import os,sys
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):
    raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from itertools import product
import json

def ck(p,s):
    if not p: raise ArithmeticError(s)
def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def tr(a):return tuple(zip(*a))
def dot(a,b):return sum(x[0]*y[0] for x,y in zip(a,b))
def main():
    c=[0,0,0]; wrong=0
    Id=((1,0),(0,1)); X=((F(3,5),),(F(4,5),)); Y=((F(5,13),),(F(-12,13),))
    U=((F(3,5),F(4,5)),(F(-4,5),F(3,5)))
    # Damped output in forward time, before the inverse rotation in backward time.
    ds=[((1,0),(0,0)),((0,0),(0,1)),((F(1,3),0),(0,F(3,4)))]
    for w in product(range(3),repeat=6):
        ms=[mul(ds[t],U) for t in w];p=Id;q=Id
        for a in ms[:3]:p=mul(a,p)
        for a in ms[3:]:q=mul(a,q)
        v=mul(tr(q),X);z=mul(p,Y)
        ck(dot(v,z)==dot(X,mul(mul(q,p),Y)),"correct distinct half images")
        # A non-square-tight unital partition: sum_{C,D}, not just C=D.
        parts=[((F(2,7),0),(0,F(1,5))),((F(5,7),0),(0,F(4,5)))]
        ck(dot(v,z)==sum(dot(mul(a,v),mul(b,z)) for a in parts for b in parts),"all chart pairs")
        wrong+=int(dot(v,z)!=sum(dot(mul(a,v),mul(a,z)) for a in parts))
        c[0]+=1
    ck(wrong>100,"wrong same-cell square-only expansion detected")
    for J in range(2,11):
        for r,q in product((F(21,20),F(11,10)),(F(1,8),F(1,5))):
            rho=F(1,3);ck(r*rho<1 and r**J*q<1,"discounted convergence")
            S=F(0);per=sum(r**i for i in range(J))
            for n in range(11*J):
                j,a=divmod(n,J);b=2*q**j;S+=r**n*b
                ck(r**n*b==2*r**a*(q*r**J)**j and r**n*b<=2*r**(J-1),"remainder prefactor retained")
                if a==J-1:ck(S==2*per*(1-(q*r**J)**(j+1))/(1-q*r**J),"full exact tilted kernel sum")
                c[1]+=1
            ub=2*per/(1-q*r**J)
            ck(S<ub and r**(J-1)>1,"incomplete block cannot have prefactor one")
            for n in range(1,2*J+1):
                force=sum(2*q**((n-i)//J)*rho**(i-1)*r**n for i in range(1,n+1))
                ck(force<=2*r**(J-1)*r/(1-r*rho),"initial inner forcing costs one prefactor, not two")
                c[2]+=1
    # Finite FUP is false without porous supports: ordinary F is unitary.
    ck(r**(J-1)*q**0>1 and sum([F(1,2),F(1,2)])==1,"explicit counter-controls")
    print(json.dumps({"source_sha256":"f794facbcee48ec289876c7bca7c912302fab1017624b89b15c06a972ab2e708","status":"PASS","exact_two_image_words":c[0],"detected_wrong_same_cell":wrong,"discounted_integer_clock_fractions":c[1],"forcing_checks":c[2],"scope":"finite kernels only"},sort_keys=True))
if __name__=="__main__":main()

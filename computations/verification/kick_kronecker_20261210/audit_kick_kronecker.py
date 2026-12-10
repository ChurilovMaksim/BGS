#!/usr/bin/env python3
"""Independent verifier for the exact kick Frobenius witnesses.
No import from the certificate generator. Raw Weyl polynomial assembly,
Newton traces of the full matrix, and SymPy's finite-field factorization.
Use --quick-factors for an independent Rabin implementation rather than
full distinct-degree/equal-degree factorization at every dimension.
"""
import argparse,json
from math import gcd
from sympy import ZZ, isprime, factorint
from sympy.polys.galoistools import gf_factor, gf_irreducible_p, gf_diff, gf_gcd


def check(v, m):
    if not v:raise ArithmeticError(m)


def rawa(n,p,w):
    i=pow(w,n,p); z=pow(w,4,p); zpow=[pow(z,k,p) for k in range(n)]
    def inv(q):return pow(q,-1,p)
    def mass(k,l,c):return {(k,l):c%p}
    def add(*ps):
        d={}
        for a in ps:
            for k,c in a.items():d[k]=(d.get(k,0)+c)%p
        return d
    def times(P,Q):
        return add(*(mass(k+kp,l+lp,c*cp) for (k,l),c in P.items()
                     for (kp,lp),cp in Q.items()))
    def sc(P,c):return {k:c*v%p for k,v in P.items()}
    def co(k):return {(k,0):inv(2),(-k,0):inv(2)}
    one=mass(0,0,1)
    r=times(add(one,sc(co(7),-1)),add(one,co(1)))
    sin1={(1,0):inv(2*i),(-1,0):-inv(2*i)}
    cospa={(0,1):(-3-4*i)*inv(10),(0,-1):(-3+4*i)*inv(10)}
    f=add(co(7),sc(r,inv(10)),sc(times(r,sin1),inv(100)),
          sc(times(r,cospa),inv(100)),sc(one,-inv(10)))
    mat=[[0]*n for _ in range(n)]
    for x in range(n):
        for (k,l),c in f.items():
            j=(x+l)%n
            mat[x][j]=(mat[x][j]+c*zpow[k*(x+((n+1)//2)*l)%n])%p
    return mat


def newton_char(mat,p):
    n=len(mat)
    rows=[[(k,v) for k,v in enumerate(row) if v] for row in mat]
    B=[[int(i==j) for j in range(n)] for i in range(n)]
    traces=[n]
    for k in range(1,n+1):
        nb=[]
        for row in rows:
            v=[0]*n
            for i,c in row:
                v=[a+c*b for a,b in zip(v,B[i],strict=True)]
            nb.append([s%p for s in v])
        B=nb
        traces.append(sum(B[j][j] for j in range(n))%p)
    coeff=[1]
    for k in range(1,n+1):
        coeff.append(-sum(coeff[k-j]*traces[j] for j in range(1,k+1))*pow(k,-1,p)%p)
    return coeff  # descending


def audit(data,quick=False,through=None,side=None):
    if through is not None:
        check(set(data)=={str(n) for n in range(3,through+1,2) if n%7}, ("missing dimension",through))
    if side is not None:
        check(set(side)==set(data), "missing transposition dimension")
    facts=0
    for ns,d in data.items():
        n=int(ns)
        check(n>=3 and gcd(n,14)==1, "N")
        required={"n"} if isprime(n) else {"n","n-1,1"}
        check(set(d)==required, n)
        ws=list(d.items())
        if side is not None:ws.append(("swap",side[ns]))
        for sig,(p,w) in ws:
            check(isprime(p) and (p-1)%(4*n)==0 and p>5,("p",p))
            check(pow(w,4*n,p)==1 and all(pow(w,4*n//q,p)!=1 for q in factorint(4*n)),
                  ("wrong cyclotomic order",n,w))
            A=rawa(n,p,w)
            trace=sum(A[j][j] for j in range(n))%p
            check(trace==(-3*pow(20,-1,p)%p if n==3 else 0),("literal trace",n,p))
            # Squaring avoids a choice of residue-field square root of N.
            z=pow(w,4,p); zz=[pow(z,j,p) for j in range(n)];v=1
            for j in range(n):
                for i in range(j):v=v*(zz[j]-zz[i])%p
            check(v*v%p==(-1)**(n*(n-1)//2)*pow(n,n,p)%p,("Fourier determinant square",n,p))
            f=newton_char(A,p)
            check(gf_gcd(f,gf_diff(f,p,ZZ),p,ZZ)==[1], ("inseparable",n,p))
            if quick and sig=='n':
                check(gf_irreducible_p(f,p,ZZ),("not irreducible",n,p))
            else:
                _,fac=gf_factor(f,p,ZZ)
                degrees=sorted(len(q)-1 for q,e in fac if e==1)
                if sig=="swap":
                    valid=(degrees.count(2)==1 and all(x==2 or x%2==1 for x in degrees))
                else: valid=degrees==([n] if sig=='n' else [1,n-1])
                check(all(e==1 for q,e in fac) and valid,("wrong independent factorization",n,p,fac))
            facts+=1
        print("checked",n,flush=True)
    print("independent exact raw-Weyl/Newton checks:",len(data),"dimensions,",facts,"prime witnesses")


if __name__=="__main__":
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("json");a.add_argument("--through",type=int)
    a.add_argument("--transpositions");a.add_argument("--quick-factors",action="store_true")
    args=a.parse_args()
    side=None
    if args.transpositions:
        with open(args.transpositions) as fp:side=json.load(fp)
    with open(args.json) as fp:audit(json.load(fp),args.quick_factors,args.through,side)

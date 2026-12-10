#!/usr/bin/env python3
"""Additional explicit Frobenius witnesses generating a transposition.
A priori no Galois/Sidon conjecture is assumed. The companion certificate
already establishes primitivity dimension by dimension.
"""
import argparse,json
from kick_kronecker_cert import char, divisors, must, mulmod, pgcd, pmod, prime, root, trim, xdiff


def quotient(f,d,p):
    g=f.copy(); q=[0]*(len(f)-len(d)+1)
    for k in range(len(q)-1,-1,-1):
        a=g[k+len(d)-1]%p
        q[k]=a
        for j,c in enumerate(d):g[j+k]-=a*c
    must(all(c%p==0 for c in g),"inexact polynomial quotient")
    return trim(q)


def is_trans(n,p,w):
    f=char(n,p,w); x=[0,1]
    if pgcd(f,trim([j*c%p for j,c in enumerate(f)][1:]),p)!=[1]:return False
    xp=pmod(x,p,f,p)
    lin=pgcd(f,xdiff(xp,p),p)
    xp2=pmod(xp,p,f,p)
    quadlin=pgcd(f,xdiff(xp2,p),p)
    if len(quadlin)-len(lin)!=2:return False
    rem=quotient(f,quadlin,p)
    # Remove all shorter factors so each gcd now measures exactly degree d.
    if len(rem)<=2:return True
    cols=[[1]]
    for _ in range(1,n):cols.append(mulmod(cols[-1],xp,f,p))
    rows=list(zip(*(c+[0]*(n-len(c)) for c in cols),strict=True))
    a=xp2
    for d in range(3,n+1):
        # If fewer than twice the minimum remaining degree, rem is irreducible.
        if len(rem)-1<2*d:return (len(rem)-1)%2==1 or len(rem)==1
        a=trim([sum(u*v for u,v in zip(row,a))%p for row in rows])
        g=pgcd(rem,xdiff(a,p),p)
        if len(g)>1:
            if d%2==0:return False
            rem=quotient(rem,g,p)
    raise ArithmeticError("degree exhaustion")


def find(ns,cap):
    out={}
    for n in ns:
        for k in range(1,cap+1):
            p=4*n*k+1
            if prime(p):
                w=root(4*n,p)
                if is_trans(n,p,w):
                    out[str(n)]=[p,w]
                    print(n,p,w,flush=True)
                    break
        must(str(n) in out, ("no witness",n))
    return out


if __name__=="__main__":
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("base");a.add_argument("--find-output");a.add_argument("--verify");a.add_argument("--cap",type=int,default=2000)
    args=a.parse_args()
    with open(args.base) as fp: base=json.load(fp)
    if args.find_output:
        out=find(map(int,base),args.cap)
        with open(args.find_output,"w") as fp:json.dump(out,fp,indent=2);fp.write("\n")
    if args.verify:
        with open(args.verify) as fp:tab=json.load(fp)
        must(set(tab)==set(base),"missing full-symmetric witness")
        for ns,(p,w) in tab.items():
            n=int(ns)
            must(p>5 and prime(p) and (p-1)%(4*n)==0 and pow(w,4*n,p)==1 and
                 all(pow(w,4*n//q,p)!=1 for q in divisors(4*n)),("prime or order",n,p,w))
            must(is_trans(n,p,w),("wrong transposition signature",n,p))
        print("verified transposition witnesses:",len(tab))

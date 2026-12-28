#!/usr/bin/env python3
"""TRACE457 finite native row-transversal determinant witnesses via exact finite-field specialization.
No approximate determinant or 5-adic all-dimension proof is used."""
from math import isqrt
from itertools import product
from random import Random
from pathlib import Path
import json,argparse,hashlib
def need(x,msg):
    if not x:raise ArithmeticError(msg)
def prime(q):
    return q>1 and all(q%d for d in range(2,isqrt(q)+1))
def factors(n):
    out=[]
    for d in range(2,isqrt(n)+1):
        if n%d==0:
            out.append(d)
            while n%d==0:n//=d
    if n>1:out.append(n)
    return out
def gen(q):
    fs=factors(q-1)
    g=next(g for g in range(2,q) if all(pow(g,(q-1)//f,q)!=1 for f in fs))
    need(pow(g,q-1,q)==1,'primitive field generator')
    return g
def author_seed_fixtures():
    # Replay random draw schedule, independent of numerical or synthetic matrix calculations.
    rng=Random(120212026);out=[]
    for n,p in product((2,3,5,7,11,13),(3,5,7,11)):
        scale=p**(3*n+6)
        for rep in range(3):
            for _ in range(n*n):rng.randrange(scale)
            for _ in range(n*n):rng.randint(1,p-1);rng.randrange(1,p*p)
            for _ in range(n-1):rng.randrange(1,3)
            for _ in range(n):rng.randrange(n)
    for n in (3,5,7,9,11,13,15,17,19,21,35,49,63):
        length=n//7 if n%7==0 else n
        for off in range(0,n,length):out.append([n,off,[rng.randrange(n) for _ in range(length)]])
    return out
def det_mod(X,q):
    M=[row[:] for row in X];d=1
    for i in range(len(M)):
        k=next((j for j in range(i,len(M)) if M[j][i]%q),None)
        if k is None:return 0
        if i!=k:M[i],M[k]=M[k],M[i];d=-d
        d=d*M[i][i]%q
        inv=pow(M[i][i],-1,q)
        for j in range(i+1,len(M)):
            h=M[j][i]*inv%q
            M[j]=[(a-h*b)%q for a,b in zip(M[j],M[i])]
    return d%q
def moment_matrix(n,off,f,q,bad=False):
    length=len(f);i0=(-pow(2,-1,n)+1)%n;order=[(i0+x)%n for x in range(n)]
    g=gen(q);z4n=pow(g,(q-1)//(4*n),q);z=pow(z4n,4,q);i=pow(z4n,n,q)
    need(pow(z,n,q)==1 and all(pow(z,n//p,q)!=1 for p in factors(n)) and i*i%q==q-1,'cyclotomic specialization')
    def exp(k):return pow(z,k%n,q)
    def cos(k):return (exp(k)+exp(-k))*pow(2,-1,q)%q
    def sin(k):return (exp(k)-exp(-k))*pow(2*i,-1,q)%q
    def r(x):return (1-cos(7*x))*(1+cos(x))%q
    # B=1000A, M0=sqrt(N)M, removing normalization only scales determinant.
    diag=[];upper=[];lower=[]
    for x0 in range(off,off+length):
        x=order[x0];diag.append((1000*cos(7*x)+100*r(x)+10*r(x)*sin(x)-100)%q)
        if x0<off+length-1:
            rr=r((x+pow(2,-1,n))%n);need(rr!=0,'nonzero specialized internal bond')
            upper.append((-3-4*i)*rr%q);lower.append((-3+4*i)*rr%q)
        else:
            need(r((x+pow(2,-1,n))%n)==0,'actual block cut')
    W=[]
    for x in order[off:off+length]:
        W.append([exp(-pow(8,-1,n)*(3*x*x-2*x*order[y]+3*order[y]*order[y])) for y in f])
    # Each column is one chosen native column, not necessarily distinct across rows.
    X=[]
    for k in range(length):
        X.append([W[x][x] for x in range(length)])
        W=[[sum(([diag[x]*W[x][j]]+([upper[x]*W[x+1][j]] if x<length-1 else [])+([lower[x-1]*W[x-1][j]] if x>0 else [])))%q for j in range(length)]for x in range(length)]
    if bad:
        if length>1:X[-1]=X[0][:]
        else:X[0][0]=0
    return X,z4n
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--fixtures',required=True);ap.add_argument('--bad-row',action='store_true');args=ap.parse_args()
    data=Path(args.fixtures).read_bytes();fixtures=json.loads(data);need(fixtures==author_seed_fixtures(),'exact authenticated author fixture schedule')
    out=[];bad_calls=0
    for n,off,f in fixtures:
        tries=[]
        for k in range(1,10000):
            q=4*n*k+1
            if not prime(q):continue
            X,z=moment_matrix(n,off,f,q,args.bad_row)
            d=det_mod(X,q);tries.append([q,d])
            if d:
                out.append(dict(N=n,offset=off,columns=f,prime=q,zeta_4N=z,determinant_residue=d,earlier_specializations=tries[:-1]));break
            if args.bad_row:
                need(False,'duplicate-row negative determinant')
            if len(tries)>=40:break
        need(out and out[-1]['N']==n and out[-1]['offset']==off,'no nonzero finite-field witness')
    print(json.dumps(dict(scope='finite exact nonzero native row-transversal moment determinants on authenticated author fixtures; algebraic reduction only, no quantitative determinant lower bound, all-N proof or BGS',fixtures_sha256=hashlib.sha256(data).hexdigest(),witnesses=len(out),successful_first_prime=sum(not z['earlier_specializations']for z in out),witnesses_data=out),sort_keys=True))
if __name__=='__main__':main()

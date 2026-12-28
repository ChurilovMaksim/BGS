#!/usr/bin/env python3
"""TRACE814 finite actual primitive pair: independent Hensel/dlog and full forward interval matrix propagation."""
from independent_intervals import Z,I,F,S,pi,pi_hi,root,check
from collections import defaultdict, Counter
from functools import lru_cache
from math import factorial
import argparse,json,hashlib
from pathlib import Path
P=41;N=P**33;T=5*P**32;M=P**16;D=5*N
R=6775356705292806499869780210424537186478004583724803; J=4
def liftroot(v,n,seed):
    r=seed;k=1
    while k<n:
        k=min(2*k,n);m=P**k
        r=(r-(r*r-v)*pow(2*r,-1,m))%m
    check(r*r%P**n==v%P**n,'Hensel sqrt')
    return r
rho=liftroot(2,33,17);lam=(3+2*rho)%N;g=pow(lam,5,N)
check(pow(lam,T,N)==1 and pow(lam,T//P,N)!=1 and pow(lam,T//5,N)!=1,'exact full order')
# eta via finite formal series with exact integer principal-log valuation, not orbit log.
delta=g-1
eta=sum((-1)**(k-1)*pow(delta,k,N)*pow(k,-1,N) for k in range(1,33))%N//P
check(eta%P==2,'stationarity eta')
ie=pow(eta,-1,M)
# Eight orbits constructed directly as sets, then deterministic representative/phase.
H=tuple(pow(lam,j,P) for j in range(5))
check(set(H)=={1,37,16,18,10},'Cartan subgroup')
orbits=[];unseen=set(range(1,P));ports={}
while unseen:
    c=min(unseen);orb={c*z%P for z in H};i=len(orbits);orbits.append(c)
    for j,z in enumerate(H):ports[c*z%P]=(i,c,j)
    unseen-=orb
check(len(orbits)==8 and len(ports)==40,'primitive colors')
# Independent Pohlig-Hellman extraction; base-p digits from order-41 probe, not p-adic log.
probe=pow(g,P**31,N);table={pow(probe,h,N):h for h in range(P)}
check(len(table)==P,'digit probe full order')
gens=[pow(g,P**i,N) for i in range(32)]
invs=[[pow(v,-h,N) for h in range(P)] for v in gens]
@lru_cache(None)
def orbital(x):
    i,c,j=ports[x%P];res=x*pow(c*pow(lam,j,N),-1,N)%N;e=0
    for k in range(32):
        digit=table[pow(res,P**(31-k),N)]
        e+=digit*P**k;res=res*invs[k][digit]%N
    exponent=(j+5*e)%T
    check(res==1 and c*pow(lam,exponent,N)%N==x,'direct multiplicative exponent')
    return i,exponent
# Independent literal raw table, integer Gaussian numerators from source B.1.
Rcoef={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
raw=[]
for l in (-1,0,1):
    for b in range(-9,10):
        z=Rcoef.get(b,0)
        cr=2000*(abs(b)==7)+100*z-400*(b==0) if l==0 else -3*z
        ci=5*(Rcoef.get(b+1,0)-Rcoef.get(b-1,0)) if l==0 else -4*l*z
        if cr or ci:raw.append(((-l-rho*b)%N,((rho*b-l)*pow(2*rho,-1,N))%N,cr,ci))
check(len(raw)==32 and all(u%P and v%P for u,v,_,_ in raw),'native symbol')
check(all(((-u)%N,(-v)%N,c,-d) in raw for u,v,c,d in raw),'Hermitian raw symbol')
def roots_m(a,b,c):
    # discriminant reduction followed by complete Hensel digit search, independent x-substitution
    discr=(b*b-4*a*c)%M
    curr=[x for x in range(P) if x*x%P==discr%P];m=P
    while m<M:
        m1=m*P;curr=[x+m*h for x in curr for h in range(P) if (x+m*h)**2%m1==discr%m1];m=m1
    ans=sorted((x-b)*pow(2*a,-1,M)%M for x in curr)
    check(len(ans)==len(set(ans)) and all((a*x*x+b*x+c)%M==0 for x in ans),'complete discriminant mapping')
    return ans
def exact_terms(r,j):
    result=defaultdict(list); root_count=0
    for u,v,c,d in raw:
        rr=roots_m(v%M,(v*u+j*ie)%M,(-r*u*ie)%M)
        for a in rr:
            if not a%P or not (a+u)%P:continue
            root_count+=1
            for k in range(P):
                x=a+k*M;y=(x+u)%N;col,lx=orbital(x);row,ly=orbital(y)
                # exact Weyl midpoint and two character phases in common denominator 5N
                phase=(5*v*(x+u*pow(2,-1,N))+P*((r+j)*ly-r*lx))%D
                result[row,col].append((phase,c,d))
    return result,root_count
def counter(terms,row,col,adj=False):
    hist=defaultdict(lambda:[0,0])
    for e,c,d in terms.get((row,col),[]):
        if adj:e,c,d=(-e)%D,c,-d
        hist[e][0]+=c;hist[e][1]+=d
    return {k:v for k,v in hist.items() if v!=[0,0]}
def hermitian(terms):
    check(all(counter(terms,a,b)==counter(terms,b,a,True) for a in range(8) for b in range(8)),'exact Hermitian onsite')
def matrix(terms):
    X=[[Z() for _ in range(8)] for _ in range(8)];w=F(N*M,4000*10**80)
    for (a,b),vals in terms.items():
        z=Z()
        for e,c,d in vals:z=z+Z(c,d)*root(e,D)*w
        X[a][b]=z
    return X
def capI(i):return F(max(abs(i.l),abs(i.u)),S)
def capZ(z):return capI(z.re)+capI(z.im)
def norm(X):return max(max(sum(capZ(z) for z in row) for row in X),max(sum(capZ(row[j]) for row in X) for j in range(len(X))))
def plus(A,B):return [[a+b for a,b in zip(x,y)] for x,y in zip(A,B)]
def scale(A,c):return [[a*c for a in row] for row in A]
def mm(A,B):
    d=len(A);out=[]
    for i in range(d):
        row=[]
        for j in range(d):
            z=Z()
            for k in range(d):z=z+A[i][k]*B[k][j]
            row.append(z)
        out.append(row)
    return out
def identity(n):return [[Z(int(i==j)) for j in range(n)] for i in range(n)]
def zeros(n):return [[Z() for j in range(n)] for i in range(n)]
def texp(A):
    n=len(A);Z0=[[a*Z(0,F(13,2048)) for a in row] for row in A]
    check(norm(Z0)<F(1,4),'scaled row+col induced complex L1 norm')
    # Entire entrywise tensor intervals propagated through Taylor AND all repeated squarings.
    # No author fixedpoint midpoint error bound or approximate eigenvalues are used.
    out=term=identity(n)
    for k in range(1,33):
        term=scale(mm(term,Z0),F(1,k));out=plus(out,term)
    tail=F(1,4)**33/factorial(33)/(1-F(1,136))
    pad=I(-tail,tail)
    out=[[z+Z(pad,pad) for z in row] for row in out]
    for i in range(11):out=mm(out,out)
    tr=Z()
    for i in range(n):tr=tr+out[i][i]
    return tr
def pair(A,B,C):
    return [[*(A[i]),*(B[j][i].conj() for j in range(8))] for i in range(8)]+[B[i]+[C[i][j]+Z(pi*2*J if i==j else 0) for j in range(8)] for i in range(8)]
def narrow(z,l,u,msg):
    check(z.inside(F(l),F(u)),msg)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--terms-output',required=True);ap.add_argument('--bad-sign',action='store_true'); args=ap.parse_args()
    A0,na=exact_terms(R,0);B0,nb=exact_terms(R,J);C0,nc=exact_terms(R+J,0)
    counts=[sum(map(len,X.values())) for X in (A0,B0,C0)]
    check(counts==[1312,1476,1312],'all stationary retained counts')
    hermitian(A0);hermitian(C0)
    Path(args.terms_output).write_text(json.dumps([{str(k):sorted(v) for k,v in sorted(a.items())} for a in (A0,B0,C0)],sort_keys=True)+'\n')
    A,B,C=map(matrix,(A0,B0,C0))
    E=pair(A,B,C);Sw=pair(zeros(8),B,zeros(8));gamma=2*pi_hi*J
    # Norm of unshifted pair operator and Lie transfer to physical unitary.
    V=pair(A,B,C);W=pair(zeros(8),B,zeros(8))
    for i in range(8,16):
        V[i][i]=V[i][i]+Z(-pi*2*J); W[i][i]=W[i][i]+Z(-pi*2*J)
    cap=max(norm(V),norm(W));check(cap<60,'literal lift norm')
    le=16*13*gamma*cap/T
    check(le<F('1.6e-47'),'physical Lie error')
    a,b,c,d=map(texp,(E,A,C,Sw));pad=I(-le,le)
    mob=Z(a.re-b.re-c.re+pad,a.im-b.im-c.im+pad)
    sw=Z(d.re-16+pad,d.im+pad)
    narrow(mob.re,'-.146902' if args.bad_sign else '.146900','-.146900' if args.bad_sign else '.146902','actual real Mobius sign')
    narrow(mob.im,'-.340552','-.340550','actual imag Mobius')
    narrow(sw.re,'-.019808','-.019807','actual switching sign')
    print(json.dumps(dict(scope='finite original pair with source stationary top digit formula and native Weyl convention; no aggregate/asymptotic claim',counts=counts,stationary_roots=[na,nb,nc],orbit_cache=orbital.cache_info().currsize,terms_sha256=hashlib.sha256(Path(args.terms_output).read_bytes()).hexdigest(),pair_norm_cap=str(cap),lie_error=str(le),mobius=mob.text(),switch=sw.text()),sort_keys=True))
if __name__=='__main__':main()

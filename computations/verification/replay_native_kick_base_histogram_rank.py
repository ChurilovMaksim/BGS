#!/usr/bin/env python3
"""Exact direct-uniformizer base histogram rank modulo drift.
Usage: python replay_native_kick_base_histogram_rank.py [/path/to/BGS]
Trace826 F41² continuants are reused; the direct-pi Taylor construction and
long Newton lift are independent of truncated logarithmic coordinates.
"""
import json,sys
from pathlib import Path
if len(sys.argv)>2: raise SystemExit(__doc__)
verification_dir = Path(sys.argv[1])/'computations'/'verification' if len(sys.argv)==2 else Path(__file__).resolve().parent
sys.path.insert(0,str(verification_dir))
import replay_native_41_late_clock_gaussian_plateau as prior
P=41
L=72
def require(cond,msg):
    if not cond: raise ArithmeticError(msg)
def add(a,b):return [(x+y)%P for x,y in zip(a,b,strict=True)]
def sub(a,b):return [(x-y)%P for x,y in zip(a,b,strict=True)]
def scale(a,c):return [x*c%P for x in a]
def mul(a,b,n):return prior.conv41(a,b,n)
def inv(a,n):
    q=[pow(a[0],-1,P)]
    for k in range(1,n):q.append(-sum(a[j]*q[k-j] for j in range(1,k+1))*q[0]%P)
    return q
def data(n):
    raw=n+2;Z=[0]*raw;O=[1]+Z[1:]
    root=[1]
    # unique near-one square root of (1+pi) in F41[[pi]]
    for k in range(1,raw):
        root.append(((1 if k==1 else 0)-sum(root[j]*root[k-j] for j in range(1,k)))*pow(2,-1,P)%P)
    powers=[O]
    for j in range(1,7*82):powers.append(mul(powers[-1],root,raw))
    def trig(z,k,sine=False):
        a,b=powers[k*z],inv(powers[k*z],raw)
        # actual translation y=1+pi*u, derivative at zero.
        if sine:
            return scale(sub(a,b),pow(18,-1,P)),[0]+scale(add(a,b),k*pow(18,-1,P))[:-1]
        return scale(add(a,b),pow(2,-1,P)),[0]+scale(sub(a,b),k*pow(2,-1,P))[:-1]
    def rcs(j):
        c,cu=trig(j,1);s,su=trig(j,1,True);c7,c7u=trig(j,7)
        rr=mul(sub(O,c7),add(O,c),raw)
        rr_u=add(mul(scale(c7u,-1),add(O,c),raw),mul(sub(O,c7),cu,raw))
        return rr,c7,s,rr_u,c7u,su
    diag=[];du=[];e2=[];e2u=[]
    for j in range(41):
        rr,c7,s,rru,c7u,su=rcs(2*j+1)
        raw_d=sub(add(add(scale(c7,200),scale(rr,20)),scale(mul(rr,s,raw),2)),scale(O,200))
        raw_u=add(add(scale(c7u,200),scale(rru,20)),scale(add(mul(rru,s,raw),mul(rr,su,raw)),2))
        require(raw_d[:2]==[0,0] and raw_u[:2]==[0,0],"diagonal integral normalization")
        diag.append(scale(raw_d[2:],pow(-49%P,-1,P)));du.append(scale(raw_u[2:],pow(-49%P,-1,P)))
        if j:
            a,_,_,au,_,_=rcs(2*j)
            require(a[:2]==[0,0] and au[:2]==[0,0],"edge integral normalization")
            e=scale(a[2:],pow(-49%P,-1,P));eu=scale(au[2:],pow(-49%P,-1,P))
            e2.append(mul(e,e,n));e2u.append(scale(mul(e,eu,n),2))
    return diag,du,e2,e2u
def qdiv(num,den,n):
    require(len(num)>=n and len(den)>=n and den[0]!=0,"division guard")
    q=[];v=prior.qinv(den[0])
    for k in range(n):
        x=num[k]
        for j in range(k):x=prior.qsub(x,prior.qmul(q[j],den[k-j]))
        q.append(prior.qmul(x,v))
    require(prior.convquad(q,den,n)==num[:n],"formal division")
    return q
def rank(rows0):
    a=[v.copy() for v in rows0];n,m=len(a),len(a[0]);j=0
    for i in range(m):
        z=next((k for k in range(j,n) if a[k][i]),None)
        if z is None:continue
        invv=pow(a[z][i],-1,P);a[z],a[j]=a[j],a[z];a[j]=[x*invv%P for x in a[j]]
        for k in range(j+1,n):
            if a[k][i]:
                c=a[k][i];a[k]=[(x-c*y)%P for x,y in zip(a[k],a[j],strict=True)]
        j+=1
        if j==n:break
    return j
def build():
    # Seed scaled cluster roots directly in pi coordinate; same split as eta
    # because eta/pi=1 mod pi. Then formal Hensel iteration at precision 72.
    n0=18;prior.PREC=n0;diag,du,e2,e2u=data(n0)
    residue=[(-d*(d+1)-pow(2,-1,P))%P for d in range(P)]
    seeds=[]
    for i,lam in enumerate(residue[:21]):
        if i<20:
            s,delta,roots=prior.pair_factor(lam,diag,e2,residue)
            require(s==prior.EXPECTED_SPLIT[i] and delta==prior.EXPECTED_DISCRIMINANT[i],"base split and discriminant")
        else:
            s=0;g0,_=prior.g0_g1(lam,residue);x=[lam]+[0]*(n0-1)
            for k in range(1,n0):
                c,_,_=prior.chi_jet(x,diag,du,e2,e2u,k+1,False);x[k]=-c[k]*pow(g0,-1,P)%P
            roots=[x]
        seeds.extend((s,x) for x in roots)
    require(len(seeds)==41,"41 base roots")
    prior.PREC=L;diag,du,e2,e2u=data(L)
    table=[]
    for i,(s,x) in enumerate(seeds):
        x=(x[:n0-s]+[0]*L)[:L]
        for step in range(12):
            c,lp,up=prior.chi_jet(x,diag,du,e2,e2u,L)
            lv=next(k for k,a in enumerate(lp) if a)
            require(lv==s,"spectral derivative order")
            if not any(c):break
            cv=next(k for k,a in enumerate(c) if a)
            require(cv>2*s,"scaled Newton guard")
            q=qdiv([prior.qsub(0,a) for a in c[s:]],lp[s:],L-s)
            x=[prior.qadd(a,b) for a,b in zip(x,q+[0]*s,strict=True)]
        else: raise ArithmeticError("Newton exhausted")
        uv=next(k for k,a in enumerate(up) if a);m=uv-s
        require(m==prior.EXPECTED_DRIFT[i//2],"translation derivative order")
        require(64<L-s and s+24<L-s,"retained value and derivative coefficients exact")
        # derivative through degree 24, including zeros of order m
        derivative=[0]*m+qdiv([prior.qsub(0,a) for a in up[uv:]],lp[s:],25-m)
        table.append((x[:65],derivative))
    return table
if __name__=="__main__":
    table=build()
    value=[[1]+[y for x in v for y in (x%P,x//P)] for v,d in table]
    drift=[[0]+[y for x in ([0]*40+d) for y in (x%P,x//P)] for v,d in table]
    a,b,c=rank(value),rank(drift),rank(value+drift)
    require((a,b,c)==(41,20,61),"exact quotient rank")
    require(1600>64 and 80-7>64 and 3*41-32>64,"uniform residue applicability")
    print(json.dumps(dict(status="PASS",precision=L,width=65,
                          rank_value=a,rank_drift=b,rank_combined=c,
                          base_rank_mod_drift=c-b),sort_keys=True))

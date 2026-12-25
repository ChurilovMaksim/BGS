#!/usr/bin/env python3
"""Replay the two finite inputs to the all-41-power generator Sidon theorem.

Run from anywhere.  This imports the existing audited BGS TRACE826 modular
continuant/Hensel primitives, extends their precision to 38, and makes none
of the claimed pair-sum or derivative-separation checks implicit.  Exact
arithmetic in F_41^2[eta]/eta^38 only. No eigensolver or network.

Usage: python /path/to/BGS/computations/verification/replay_native_kick_sidon.py
The optional historical repository argument is no longer needed: normal
script execution resolves the audited sibling module from the script folder.
"""
import json
from itertools import combinations, combinations_with_replacement
import replay_native_41_late_clock_gaussian_plateau as prior
P=41
PREC=38
prior.PREC=PREC

def require(cond, msg):
    if not cond:
        raise ArithmeticError(msg)

def add_vec(x,y):
    return tuple(prior.qadd(a,b) for a,b in zip(x,y,strict=True))

def series_div(num,den,n):
    """Truncated quotient of two unit-normalized series over F_41^2."""
    require(len(num)>=n and len(den)>=n and den[0]!=0,"division precision")
    inv=prior.qinv(den[0]);quo=[]
    for k in range(n):
        curr=num[k]
        for j in range(k):
            curr=prior.qsub(curr,prior.qmul(quo[j],den[k-j]))
        quo.append(prior.qmul(curr,inv))
    # Independent convolution identity check at every retained order.
    require(prior.convquad(den,quo,n)==list(num[:n]),"quotient replay")
    return quo

def build():
    diag,du,edge2,edge2u,residue=prior.local_data()
    table=[]
    for d,lam in enumerate(residue[:21]):
        if d<20:
            s,dlt,roots=prior.pair_factor(lam,diag,edge2,residue)
            require(s==prior.EXPECTED_SPLIT[d] and dlt==prior.EXPECTED_DISCRIMINANT[d],"existing splitting check")
        else:
            s=0;g0,_=prior.g0_g1(lam,residue);root=[lam]+[0]*(PREC-1)
            for k in range(1,PREC):
                c,_,_=prior.chi_jet(root,diag,du,edge2,edge2u,k+1,False)
                root[k]=-c[k]*pow(g0,-1,P)%P
            roots=[root]
        for x in roots:
            p,lp,up=prior.chi_jet(x,diag,du,edge2,edge2u,PREC)
            require(not any(p),"branch residual through eta^37")
            lv=next(k for k,a in enumerate(lp) if a)
            uv=next(k for k,a in enumerate(up) if a)
            m=uv-lv
            require(lv==s and m==prior.EXPECTED_DRIFT[d],"valuation check")
            # true root differs from this Hensel lift by valuation >=PREC-s
            # because chi=O(eta^PREC) and chi_lambda has valuation s.
            # Ensure all coefficients used in both quotient inputs are exact.
            require(PREC>2*s and max(lv+7,uv+7,7)<PREC-s,
                    "exact retained coefficients")
            beta=x[:8]
            deriv=series_div([prior.qsub(0,c) for c in up[uv:]],lp[lv:],8)
            table.append(dict(d=d,s=s,m=m,beta=beta,deriv=deriv))
    require(len(table)==41,"41 base branches")
    require([x['deriv'][0] for x in table]==prior.EXPECTED_DRIFT_LEAD,"existing drift check")
    require([x['beta'][:5] for x in table]==prior.EXPECTED_JETS,"existing five-jet check")
    return table

def checks(table):
    pair_multisets=list(combinations_with_replacement(range(41),2))
    require(len(pair_multisets)==861,"number of unordered pairs")
    psum=[]
    for k in range(1,9):
        counts={}
        for i,j in pair_multisets:
            key=add_vec(table[i]['beta'][:k],table[j]['beta'][:k])
            counts[key]=counts.get(key,0)+1
        psum.append(len(pair_multisets)-len(counts))
    require(psum==[820,694,501,406,300,195,81,0],"base pair-sum collision counts")
    prop=[]
    for k in range(1,9):
        count=0
        for i,j in combinations(range(41),2):
            x,y=table[i],table[j]
            if x['m']!=y['m']:
                continue
            c=prior.qmul(x['deriv'][0],prior.qinv(y['deriv'][0]))
            # F_41^2 packed a+41b; F_41^* consists of 1,...,40.
            if 1<=c<P and all(u==prior.qmul(c,v) for u,v in zip(x['deriv'][:k],y['deriv'][:k],strict=True)):
                count+=1
        prop.append(count)
    require(prop==[62,57,15,12,8,5,2,0],"normalized derivative proportionality")
    return dict(base_pair_sum_excess=psum,derivative_proportional_pairs=prop)

if __name__=="__main__":
    table=build()
    counts=checks(table)
    print(json.dumps(dict(status="PASS",precision=PREC,counts=counts,table=table),sort_keys=True,indent=2))

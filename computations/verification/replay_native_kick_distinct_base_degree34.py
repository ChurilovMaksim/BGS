#!/usr/bin/env python3
"""Exact optional degree-3/4 distinct-base-label checks; import Sidon replay."""
import itertools, json
from replay_native_kick_sidon import prior, PREC, require, series_div, add_vec
P=41
def rank(rows0):
    a=[list(v) for v in rows0];n,m=len(a),len(a[0]);j=0
    for i in range(m):
        z=next((k for k in range(j,n) if a[k][i]),None)
        if z is None:continue
        inv=pow(a[z][i],-1,P);a[z],a[j]=a[j],a[z]
        a[j]=[x*inv%P for x in a[j]]
        for k in range(j+1,n):
            if a[k][i]:
                c=a[k][i];a[k]=[(x-c*y)%P for x,y in zip(a[k],a[j],strict=True)]
        j+=1
        if j==n:break
    return j
def build():
    diag,du,edge2,edge2u,residue=prior.local_data();table=[]
    for d,lam in enumerate(residue[:21]):
        if d<20:
            s,dlt,roots=prior.pair_factor(lam,diag,edge2,residue)
            require(s==prior.EXPECTED_SPLIT[d] and dlt==prior.EXPECTED_DISCRIMINANT[d],"split")
        else:
            s=0;g0,_=prior.g0_g1(lam,residue);root=[lam]+[0]*(PREC-1)
            for k in range(1,PREC):
                c,_,_=prior.chi_jet(root,diag,du,edge2,edge2u,k+1,False)
                root[k]=-c[k]*pow(g0,-1,P)%P
            roots=[root]
        for x in roots:
            p,lp,up=prior.chi_jet(x,diag,du,edge2,edge2u,PREC)
            require(not any(p),"branch residual")
            lv=next(k for k,a in enumerate(lp) if a);uv=next(k for k,a in enumerate(up) if a);m=uv-lv
            require(lv==s and m==prior.EXPECTED_DRIFT[d],"valuation")
            require(max(s+22,11)<PREC-s,"exact width23 derivative inputs")
            q=series_div([prior.qsub(0,c) for c in up[uv:]],lp[lv:],23-m)
            table.append(dict(beta=x[:12],actual_deriv=[0]*m+q))
    return table
def verify(table,h,width):
    seen=set()
    for inds in itertools.combinations_with_replacement(range(41),h):
        key=(0,)*12
        for i in inds:key=add_vec(key,table[i]['beta'])
        seen.add(key)
    expected={3:12341,4:135751}[h]
    require(len(seen)==expected,"base sums")
    rows=[[y for x in b['actual_deriv'][:width] for y in (x%41,x//41)] for b in table]
    bad=sum(rank([rows[i] for i in inds])<h for inds in itertools.combinations(range(41),h))
    require(bad==0,"distinct derivative vector dependence")
    return dict(h=h,width=width,base_sums=len(seen),dependent_subsets=bad)
if __name__=="__main__":
    table=build()
    print(json.dumps([verify(table,3,20),verify(table,4,23)],sort_keys=True))

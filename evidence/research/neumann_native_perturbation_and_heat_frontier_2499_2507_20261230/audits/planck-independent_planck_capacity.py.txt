#!/usr/bin/env python3
"""Independent exact-integer Planck capacity/contact replay. Gaussian integer
operations are represented by pairs; no dependencies beyond Python."""
from itertools import product,combinations
from collections import Counter
import json
from math import prod
checks=Counter()
def ok(k,v):
    if not v:raise ArithmeticError(k)
    checks[k]+=1
def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[1]*y[0]+x[0]*y[1]
def bar(x):return x[0],-x[1]
def sm(xs):
    z=(0,0)
    for x in xs: z=add(z,x)
    return z
def main():
    for cells in [(0,0,1),(0,1,1,2)]:
        M=max(cells)+1
        for m in range(1,4):
            words=list(product(range(len(cells)),repeat=m))
            # Deliberately nonexchangeable signed complex amplitudes.
            amps=[((13*j+7)%9-4,(3*j*j+5)%7-3) for j in range(len(words))]
            p=sm(amps);old=mul(p,bar(p))[0];db={};dc={}
            terms=[(x,y,mul(a,bar(b))) for x,a in zip(words,amps) for y,b in zip(words,amps)]
            for h in range(m+1):
                for J in combinations(range(m),h):
                    def D(centered):
                        vals=[]
                        for x,y,z in terms:
                            f=prod((M*int(cells[x[i]]==cells[y[i]])-1 if centered else int(cells[x[i]]==cells[y[i]])) for i in J)
                            vals.append((z[0]*f,z[1]*f))
                        return sm(vals)
                    B=D(False);C=D(True)
                    ok('two_physical_shore_signed_marginals_real_psd',B[1]==C[1]==0 and B[0]>=0 and C[0]>=0)
                    db[J]=B[0];dc[J]=C[0]
                    allsub=(I for h2 in range(h+1) for I in combinations(J,h2))
                    ok('exact_binomial_centering_all_subsets',M**h*db[J]==sum(dc[I] for I in allsub))
                    ok('exact_scalar_lower',M**h*db[J]>=old)
            at1=sum(db.values())
            ok('all_orders_lower',M**m*at1>=(M+1)**m*old)
            A=sum((-1)**len(J)*v for J,v in db.items())
            centered=sum((-1)**len(J)*(M-1)**(m-len(J))*v for J,v in dc.items())
            ok('alternating_factorization_signed',M**m*A==centered)
            # Complex temporal Gram: rank-one times centered scalar/spatial split.
            th=[(1,1),(0,2),(-2,1)][:m]
            coeff=[(j-1,(j*j)%3-1) for j in range(len(cells))]
            allone=sm(th);base=mul(allone,bar(allone))
            u=[sm(mul(t,coeff[label]) for t,label in zip(th,x)) for x in words]
            sv=sm(mul(a,f) for a,f in zip(amps,u));cc=mul(sv,bar(sv))
            gg=sm(mul(mul(a,bar(b)),add(base,mul(uu,bar(vv)))) for a,uu in zip(amps,u) for b,vv in zip(amps,u))
            ok('temporal_complex_PSD_scalar_orientation',gg==add(cc,mul(base,(old,0))))
    print(json.dumps({'scope':'exact integer finite-array checks; not analytic dynamics','checks':dict(checks),'total':sum(checks.values())},sort_keys=True))
if __name__=='__main__':main()

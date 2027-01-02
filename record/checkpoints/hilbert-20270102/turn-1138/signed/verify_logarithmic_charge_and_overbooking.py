"""Finite exact calendar, charge, real-source and adversarial tests. Works with -OO."""
import argparse, cmath,itertools as it,math,random,json
from collections import Counter
import numpy as np
from verify_foliated_corner import (T,Z,minus,plus,mv,power,frac,center,within,random_root,schedule,replay,ok)
from verify_squared_log_star_sieve import pw,at,full_from
def difference_cover(c,fault):
    for K in range(3,14):
        for h in range(1,8):
            P=K*K*h; R={s*h for s in range(K)}|{K*s*h for s in range(K)}
            seen={(x-y+h0)%P for x in R for y in R for h0 in (range(h+1) if fault!='buffer' else (0,))}
            ok(len(seen)==P,'buffered deterministic residue cover')
            c['difference_cover_residues']+=P
    for q in range(3,12):
        mods=(q,q+1,2*q+1);period=math.prod(mods)
        for h in range(1,5):
            for b in range(-19,22,3):
                for bb in range(-17,27,4):
                    # Independent CRT recombination, then verify both shifted integer dates.
                    res=(0,-(b//h),-(bb//h))
                    i=h*(sum(r*(period//m)*pow(period//m,-1,m) for r,m in zip(res,mods))%period)
                    j=i+b-b%h;k=i+bb-bb%h
                    ok(i%(q*h)==0 and j%((q+1)*h)==0 and k%((2*q+1)*h)==0,'three exact schedules')
                    ok(0<=i+b-j<h and 0<=i+bb-k<h,'simultaneous target buffers')
                    c['three_CRT_signed_lag_pairs']+=1
def pack(n,E):
    V=set(range(n));edges={tuple(sorted(e)) for e in E}
    def ns(v,V):return {w for w in V if w!=v and tuple(sorted((v,w))) in edges}
    if not all(len(ns(v,V))>=2 for v in V):return False,None
    rest=set(V);tri=[]
    while True:
        t=next(((v,sorted(ns(v,rest))[:2]) for v in sorted(rest) if len(ns(v,rest))>=2),None)
        if t is None:break
        v,le=t;tri.append((v,le));rest.discard(v);rest.difference_update(le)
    U=V-rest
    if 4*len(U)>=n:return True,tri
    a={}
    for v in rest:a.setdefault(min(ns(v,U)),[]).append(v)
    return True,[(v,l) for v,l in a.items() if len(l)>=2]
def stars(c):
    rng=random.Random(222);fallback=0
    for n in range(3,7):
        E=list(it.combinations(range(n),2))
        for g in range(1<<len(E)):
            edges={e for k,e in enumerate(E) if g>>k&1};el,sp=pack(n,edges)
            if not el:continue
            occ=[];covered=0
            for v,ls in sp:
                ok(len(ls)>=2 and all(tuple(sorted((v,l))) in edges for l in ls),'genuine ≥3-star')
                occ.extend([v,*ls])
            ok(len(set(occ))==len(occ) and 4*len(occ)>=n,'uniform positive packing')
            c['min_degree_two_graphs']+=1
    for n in range(14,101,2):
        E={(0,v) for v in range(2,n)}|{(1,v) for v in range(2,n)}|{(0,1)}
        _,p=pack(n,E);ok(sum(len(l)+1 for _,l in p)>=n//2,'hub degeneracy')
        c['shared_hub_star_stresses']+=1
def twin(c,fault):
    rng=random.Random(909)
    for rep in range(550):
        m=rng.randrange(106,167);b=rng.randrange(1,5);target=rng.randrange(60,79);sg=rng.choice((-1,1))
        s,p=schedule(target,b,m)
        if all(j!='r' for _,j in s):continue
        q=random_root(rng,b);ys=[]
        for _ in range(55):
            z=random_root(rng,s[1][0]);h=tuple(math.floor(k+T(1,2)) for k in minus(z,q))
            rr=replay(s,[q,z],[h,tuple(-v for v in h)],sg,target,b)
            if rr and rr[0] not in ys:ys.append(rr[0])
            if len(ys)==2:break
        if len(ys)<2:continue
        X,Y=ys; t=target//2
        for sign in (-1,1):
            g=sign*b;k=(8+b-1)//b
            ds=[]
            for initial,lag,later in ((t-5,0,k*g),(t+2,g,(k+1)*g)):
                d=tuple(center(minus(at(Y,initial+z),at(X,initial)),sg) for z in (lag,later))
                if any(not within(mv(power(3),w),sg) for w in d):break
                w=mv(pw(t-initial),d[0] if fault!='outer' else d[1])
                ok(w==center(minus(at(Y,t+lag),at(X,t)),sg),'inner target not relay auxiliary')
                if mv(pw(t-initial),d[1])!=w:c['outer_for_inner_rejected']+=1
                ds.append(full_from(t,w,sg,m))
            if len(ds)<2 or any(u is None for u in ds):continue
            for out,lag in zip(ds,(0,g)):
                start,ell=out;w0=center(minus(at(Y,start+lag),at(X,start)),sg)
                ok(not within(mv(pw(-1),w0),sg) and within(mv(pw(ell),w0),sg)
                   and not within(mv(pw(ell+1),w0),sg),'individual true maximal faces')
            overlap=set((ds[0][0]+j)%m for j in range(ds[0][1]))&set((ds[1][0]+j)%m for j in range(ds[1][1]))
            ok(all((t+j)%m in overlap for j in range(-10,11)),'genuine shared consecutive edges')
            if ds[0]!=ds[1]:c['unequal_original_flag_labels']+=1
            c['true_native_bare_two_source_triple_reconstructions']+=1
        if c['true_native_bare_two_source_triple_reconstructions']>=166:break
    ok(c['true_native_bare_two_source_triple_reconstructions']>=160 and c['unequal_original_flag_labels']>=20,
       'insufficient genuinely different two-shore records')
def lifts(c):
    rng=random.Random(76)
    for qlen in (7,11,23,48):
        for t in range(2,qlen):
            q=random_root(rng,qlen);X=random_root(rng,qlen+3);z=frac(mv(pw(t),q));v=minus(X,q)
            ok(frac(plus(z,mv(pw(t),v)))==frac(mv(pw(t),X)),'deep graph on finite product')
            if abs(cmath.exp(2j*math.pi*float(z[0]/7))-cmath.exp(2j*math.pi*float(mv(pw(t),q)[0]/7)))>.1:
                c['offgrid_before_restriction_rejected']+=1
            c['deep_anchor_graphs']+=1
    for p in (13,17,29):
        z=np.exp(2j*math.pi*np.arange(p)/p)
        for h,k in it.product((-4,-3,-1,1,2,4),repeat=2):
            s=np.sum(z**(h+k));want=p if h+k==0 else 0
            ok(abs(s-want)<2e-12,'neutral vs nonresonant equality')
            c['finite_charge_pairings']+=1
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--fault',choices=['buffer','outer']);args=parser.parse_args()
    c=Counter();difference_cover(c,args.fault);stars(c);twin(c,args.fault);lifts(c);print(json.dumps(dict(sorted(c.items())),indent=2))
if __name__=='__main__':main()

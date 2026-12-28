"""Independent exact charged word, moving-record and full-fibre audit; no native asymptotic simulation."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from collections import Counter,defaultdict
from itertools import product,combinations
from random import Random
from math import gcd
import json
from verify_native_cyclic_force_codes_finite import I,Z,roots,house,mats,eye,add,bar,mul,sm,nrm,L,shift,period,plus
counts=Counter()
def check(p,k):
    if not p:raise RuntimeError(k)
    counts[k]+=1
def zprod(xs):
    a=I
    for z in xs:a=mul(a,z)
    return a
def T(U,z,h):
    n=len(U);return [[mul(U[i][j],bar(U[(i+z)%n][(j+h)%n])) for j in range(n)] for i in range(n)]
def prep():
    Q,d=house((1,2,-1));K,e=house((2,1,-1));D=[[roots[(i*i)%3] if i==j else Z for j in range(3)] for i in range(3)]
    A=mats(Q,mats(D,K));return [[mul(A[i][j],roots[(i+j*j)%3]) for j in range(3)] for i in range(3)],(d*e)**2
def qShort(A,m):
    return sum(((j-i)%m or m)<=2 for i,j in zip(A,A[1:]+A[:1])) if A else 0
def tube_records(U,Nrm):
    n=len(U);Q={(a,b):T(U,a,b) for a,b in product(range(n),repeat=2)}
    for l in range(1,8):
        for charges in product(range(n),repeat=l+1):
            if charges[0] and l%2 or charges[-1] and not l%2:
                A=B=eye(n)
                for a,b in zip(charges,charges[1:]):
                    K=[[(n*v[0],n*v[1]) for v in row] for row in Q[a,b]]
                    R=[[(v[0]-Nrm*int(a==0 and b==0),v[1]) for v in row] for row in K]
                    A=mats(A,K);B=mats(B,R)
                check(A==B,'offdiagonal_endpoint_allows_every_charge_zero_scalar_removed')
    rng=Random(471)
    for m in (5,6,7,8):
        X=list(product(range(n),repeat=m))
        f={x:zprod(U[t][v] for t,v in zip(x,shift(x))) for x in X}
        for zrep in range(12):
            w=tuple(rng.randrange(n) for _ in range(m));d=list(w)
            S=sorted(rng.sample(range(m),rng.randrange(0, min(m,4)+1)))
            for t in S:d[t]=(d[t]+rng.randrange(1,n))%n
            d=tuple(d)
            if not any(d):continue
            A=[j for j in S if d[j]]
            check(qShort(A,m)<=qShort(S,m),'deleting_zero_holes_does_not_create_new_short_contacts')
            if not A:A=[next(j for j in range(m) if d[j])]
            pieces=[];seen=set(A)
            for i,j in zip(A,A[1:]+A[:1]):
                h=(j-i)%m or m
                u=max(1,(h-2)//5) if h>=4 else 0
                pts=tuple((i+t)%m for t in range(u+1,h-u)) if h>=4 else ()
                seen.update(pts)
                ts=[Q[d[(i+t)%m],d[(i+t+1)%m]] for t in range(h)]
                if not pts:
                    C=eye(n)
                    for tt in ts:C=mats(C,tt)
                    pieces.append((i,j,pts,C,None,None))
                else:
                    l=eye(n);r=eye(n)
                    for tt in ts[:u+1]:l=mats(l,tt)
                    for tt in ts[-u-1:]:r=mats(r,tt)
                    pieces.append((i,j,pts,l,ts[u+1:-u-1],r))
            sites=sorted(seen);A0={}
            for x in X:
                y=plus(x,d,n);k=tuple(x[j] for j in sites)
                v=mul(f[x],bar(f[y]));A0[k]=add(A0.get(k,Z),v)
            for rec,z in A0.items():
                D0=dict(zip(sites,rec));factors=[]
                for i,j,pts,left,mid,right in pieces:
                    if not pts:v=left[D0[i]][D0[j]]
                    else:v=zprod([left[D0[i]][D0[pts[0]]],*[tt[D0[a]][D0[b]] for a,b,tt in zip(pts,pts[1:],mid)],right[D0[pts[-1]]][D0[j]]])
                    factors.append(v)
                check(zprod(factors)==z,'true_two_colour_moving_charge_complete_label_record')
    for m in range(4,12):
        for S in (list(x) for k in range(min(m,4)+1) for x in combinations(range(m),k)):
            for k in range(len(S)+1):
                for A in combinations(S,k):check(qShort(list(A),m)<=qShort(S,m),'all_small_zero_pattern_contact_subsets')

def saturation():
    rng=Random(5926);failed=False
    for n,m in [(3,3),(3,4),(3,5),(5,3),(7,3),(9,4)]:
        G=list(product(range(n),repeat=m));Z0=(0,)*m; K=[d for d in G if L(d,n)==Z0]
        Es=[d for d in G if sum(bool(z) for z in d)<=1]
        for k in range(4):
            ts=rng.sample(G,2);T2={plus(t,u,n) for t in ts for u in K}
            near={plus(t,e,n) for t in ts for e in Es}
            image={L(d,n) for d in near}-{Z0}
            sat={plus(t,e,n) for t in T2 for e in Es}
            true={d for d in G if L(d,n) in image}
            check(true=={d for d in sat if L(d,n)!=Z0},'full_lifts_of_force_image_equal_saturated_expanded_library')
            if true-near:failed=True
            cnt=Counter()
            for d in true:
                compat=[i for i,t in enumerate(sorted(T2)) if sum(x!=y for x,y in zip(t,d))<=1]
                check(bool(compat),'every_complete_fibre_lift_first_compatible')
                cnt[min(compat)]+=1
            check(sum(cnt.values())==len(true),'once_count_after_first_compatible')
    check(failed,'reject_naive_unsaturated_library')
    for k in range(200):
        n=41**rng.randrange(50,65);delN=n//10**75;w=delN//100;D=rng.randrange(9,24);m=D*rng.randrange(12,40)+rng.randrange(D)
        s=m//D-2;d=[w]*m
        for j in range(s):d[D*j]+=rng.randrange(1,max(2,w//4))
        r=[6*x-d[j-1]-d[(j+1)%m] for j,x in enumerate(d)]
        check(all(delN//100<z<delN for z in r) and period(tuple(r))==m,'native_tower_everywhere_large_clean_primitive_complete_fibres')
        h=gcd(4,(pow(3,m,4)-1)%4)
        check(sum(pow(3,(m-j)%2,h)*z for j,z in enumerate(r))%h==0,'dense_stencil_homogeneous_deck_cancels_without_wrap')
        check(all(d[D*j]-w==4*w-r[(D*j+1)%m] for j in range(s)),'independent_amplitudes_recovered_from_true_neighbour_force')

if __name__=='__main__':
    a,b=prep();tube_records(a,b);saturation()
    print(json.dumps({'status':'PASS','checks':dict(sorted(counts.items())),'scope':'finite charged path and full-fibre checks incl genuine 41-adic profile geometry; no asymptotic promotion'},sort_keys=True))

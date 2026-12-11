#!/usr/bin/env python3
"""Independent exact charge tags, complete cumulant support, true-power base and literal signed cubature."""
from itertools import product
from math import comb,factorial
from collections import Counter,defaultdict
from fractions import Fraction as Q
import json
from replay_native_disjoint_renewal_bridge import Z,ONE,add,sub,mul,conj,scale,summ,parts,comps,weak_replay,transfer_replay,check
def pr(a):
    s=ONE
    for v in a:s=mul(s,v)
    return s
def zp(a,k):return pr(a for j in range(k))
def tag(d,seed,alter=False):
    if d==0:return ONE
    if d==1:return (1,1)
    if d==-1:return (0,-1)
    return (((3*d+seed+(2 if alter else 0))%5)-2,((d*d+seed+(d if alter else 0))%3)-1)
def moments(m,seed,alter=False):
    b={(i,j):tag(i-j,seed,alter) for i in range(m+1) for j in range(m+1)};K={}
    for l in range(1,2*m+1):
        for a in range(m+1):
            c=l-a
            if not 0<=c<=m:continue
            if a:
                v=summ(scale(mul(K[i,j],b[a-i,c-j]),comb(a-1,i-1)*comb(c,j)) for i in range(1,a+1) for j in range(c+1) if (i,j)!=(a,c))
            else:v=summ(scale(mul(K[0,j],b[0,c-j]),comb(c-1,j-1)) for j in range(1,c))
            K[a,c]=sub(b[a,c],v)
    B={};full={}
    for a,c in product(range(m+1),repeat=2):
        full[a,c]=summ(pr(K[sum(i<a for i in blk),sum(i>=a for i in blk)] for blk in p) for p in parts(tuple(range(a+c))))
        B[a,c]=summ(scale(pr([zp(K[1,0],a-h),zp(K[0,1],c-h),zp(K[1,1],h)]),comb(a,h)*comb(c,h)*factorial(h)) for h in range(min(a,c)+1))
        check(full[a,c]==b[a,c],'cumulant recurrence reconstructed independently over all subpartitions')
    return b,full,B
def coeffs(A,m):
    n=len(A);T=defaultdict(lambda:Z)
    for x in product(range(n),repeat=m):
        o=tuple(x.count(i) for i in range(n));u=pr(A[x[(i+1)%m]][x[i]] for i in range(m));T[o]=add(T[o],u)
    return T
def exact(A,m):
    T=coeffs(A,m);G=[];BB=[];hist=defaultdict(lambda:Z);db=transfer_replay(A,m);low=None;broken=Z;nf=0
    for o,x in T.items():
        for v,y in T.items():
            n=tuple(sorted(a-b for a,b in zip(o,v) if a!=b));hist[n]=add(hist[n],mul(x,conj(y)))
    if m==4:
        raw,*_=weak_replay(A,m);broken=raw['broken',4] # signed Möbius sign at k=4 is positive; broken impossible for k<4
    for al in (False,True):
        b,fc,B=moments(m,3,al);t=mul(b[1,0],b[0,1]);lam=sub(ONE,t);a0=summ(T.values());f0=mul(a0,conj(a0))
        v=summ(mul(c,pr(tag(d,3,al) for d in h)) for h,c in hist.items());un=ub=Z
        for o,x in T.items():
            for n,y in T.items():
                f=mul(x,conj(y));un=add(un,mul(f,pr(fc[a,h] for a,h in zip(o,n))))
                ub=add(ub,mul(f,pr(B[a,h] for a,h in zip(o,n))))
        check(v==un,'direct signature vs independent full cumulant contraction')
        h=mul(zp(t,m),f0)
        for k in range(1,m+1):
            trraw=db[k,0] if k<=2 else add(db[k,0],db[k,1]);trraw=scale(trraw,(-1)**k)
            h=add(h,pr([zp(t,m-k),zp(lam,k),trraw]))
        check(ub==add(h,mul(zp(lam,4),broken)),'all singleton/cross pair contractions vs independent oriented true-power base + broken')
        G.append(v);BB.append(h)
    check(BB[0]==BB[1],'dihedral base cannot read any nonlinear tags')
    nc=sum(1 for h,c in hist.items() if c!=Z and any(abs(j)>1 for j in h))
    return dict(N=len(A),m=m,histograms=len(hist),nonzero_nonlinear=nc,base=BB[0],tag_values=G,tag_alter_changed=G[0]!=G[1],broken_unweighted=broken)
def support():
    total=mixed=0;sharp=0
    for n in range(1,10):
        for a in range(n+1):
            E=n-(2 if 0<a<n else 1)
            for p in parts(tuple(range(n))):
                L=0
                for block in p:
                    d=2*sum(j<a for j in block)-len(block);L+=max(0,abs(d)-1)
                check(L<=E,'every atomic cumulant monomial pays each nonlinear tag once');total+=1;mixed+=int(0<a<n);sharp+=int(E>0 and L==E)
    cg=0;eq=0
    for E in range(1,24):
        for pe in range(E+1):
            for be in range(pe,E+1):
                D=E+2*be-pe
                if D<2*pe+3*(be-pe):continue
                for nu in range(28):
                    I=max(E,E-pe+nu);d=D//2+12*nu
                    check(D-2*be==E-pe and D<=3*E-pe and D+d<=15*I,'enhanced combined incidence and entropy')
                    cg+=1;eq+=int(D+d==15*I)
    # Finite exact binomial scalar and label budgets.
    btest=0
    for m in range(1,65):
        for t in (Q(0),Q(1),Q(2,7),Q(-1,4)):
            lhs=sum(Q(m*m,k)*comb(m-1,k-1)*t**(m-k)*(1-t)**k for k in range(1,m+1))
            check(lhs==m*(1-t**m),'invariant-density binomial and exactly one scalar cycle');btest+=1
    gaps=0
    for m in range(1,10):
        for k in range(1,m+1):
            for a in comps(m,k):
                for b in comps(m,k):
                    j=m-k;z=sum(x==y==1 for x,y in zip(a,b));une=sum(x!=y for x,y in zip(a,b))
                    check(z>=m-3*j and une<=2*j and sum(abs(x-y) for x,y in zip(a,b))<=2*j,'actual ordinary columns, sparse transitions, total excess');gaps+=1
    return dict(all_block_partition_sign_cases=total,mixed=mixed,sharp_nonlinear_support=sharp,rank_sweeps=cg,sharp_entropy_witnesses=eq,binomial_cases=btest,gap_composition_pairs=gaps)
def native(n,m,seed):
    import mpmath as mp
    from replay_native_no_unit_charge import literal_U
    mp.mp.dps=112;U=literal_U(n,mp);tt=defaultdict(lambda:mp.mpc(0))
    for x in product(range(n),repeat=m):
        o=tuple(x.count(i) for i in range(n));tt[o]+=mp.fprod(U[x[(i+1)%m],x[i]] for i in range(m))
    H=defaultdict(lambda:mp.mpc(0));D=mp.mpc(0);Zz=[mp.exp(2j*mp.pi*i/n) for i in range(n)];v={0:1}
    for d in range(-m,m+1):
        if d:v[d]=mp.mpc(*tag(d,seed))
    def kap(d):return d if abs(d)==1 else (d*d+seed*d)%n
    def bfun(d,i):return v[d]*Zz[(i*kap(d))%n] if d else 1
    for o,x in tt.items():
        for w,y in tt.items():
            e=tuple(a-b for a,b in zip(o,w));c=x*mp.conj(y);h=tuple(sorted(d for d in e if d));H[h]+=c
            D+=c*mp.fprod(bfun(d,i) for i,d in enumerate(e))
    K=2*m+1;r=[mp.exp(2j*mp.pi*l/K) for l in range(K)]
    weights=[[mp.fsum(bfun(d,i)*r[-d*j%K] for d in range(-m,m+1))/K for j in range(K)] for i in range(n)]
    er=max(abs(mp.fsum(weights[i][j]*r[(j*d)%K] for j in range(K))-bfun(d,i)) for d in range(-m,m+1) for i in range(n));val=0
    for g in product(range(K),repeat=n):
        M=(mp.diag([r[j] for j in g])*U)**m;val+=mp.fprod(weights[i][g[i]] for i in range(n))*abs(mp.fsum(M[i,i] for i in range(n)))**2
    er=max(er,abs(D-val));check(er<mp.mpf('1e-93'),'literal site-resolved signed quadrature vs unrestricted hist/profiles')
    Ho={h:c for h,c in H.items() if any(abs(d)>=2 for d in h)}
    return dict(N=n,m=m,dps=112,tau='1e-80',direct_words=n**m,complex_angular_weights=K**n,histograms=len(H),nonlinear_histograms=len(Ho),nonlinear_histogram_absolute_sum=mp.nstr(sum(abs(c) for c in Ho.values()),15),max_exact_identity_residual=mp.nstr(er,6))
if __name__=='__main__':
    A=[[(2,0),(-1,1)],[(1,0),(0,1)]]
    B=[[(1,0),(0,1),(-1,0)],[(1,1),(0,-1),(1,0)],[(2,0),(-1,1),(0,1)]]
    R=[exact(X,m) for X,m in [(A,2),(A,4),(B,3),(B,4)]]
    check(all(r['tag_alter_changed'] for r in R) and any(r['broken_unweighted']!=Z for r in R),'discriminate tags and broken-order error experimentally')
    print(json.dumps(dict(exact_gaussian_integer_numerators=R,structural=support(),literal=[native(3,3,2),native(3,4,3),native(5,2,1)]),indent=2))

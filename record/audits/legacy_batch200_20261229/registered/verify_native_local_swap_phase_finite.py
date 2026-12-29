"""True unmarked coordinate sums over synthetic exact unitaries; separate native-force and anchor guards."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from collections import Counter
from itertools import product,combinations
from fractions import Fraction as F
from math import gcd,prod
from random import Random
import json
from verify_native_cyclic_force_codes_finite import I,Z,roots,mats,house,nrm,mul,bar,sm,add
cnt=Counter()
def check(x,k):
    if not x: raise RuntimeError(k)
    cnt[k]+=1
def sector(t):
    x,y=2*t[0]-t[1],t[1]  # 2 Re and 2 Im/sqrt(3): Q(zeta3) arithmetic, exact angle partition
    if not (x or y):return None
    if not y:return ('ray',0 if x>0 else 4)
    if not x:return ('ray',2 if y>0 else 6)
    d=x*x-3*y*y
    if not d:raise ArithmeticError('irrational diagonal slope for a nonzero Eisenstein number')
    if x>0 and y>0:j=0 if d>0 else 1
    elif x<0<y:j=3 if d>0 else 2
    elif x<0 and y<0:j=4 if d>0 else 5
    else:j=7 if d>0 else 6
    return ('arc',j)
def matched(t,s):return t!=Z and s!=Z and sector(t)==sector(s)
def scale(s,t):return s*t[0],s*t[1]
def zprod(zs):
    v=I
    for z in zs:v=mul(v,z)
    return v
def ipower(P,h):
    n=len(P);A=[[int(i==j) for j in range(n)] for i in range(n)]
    for _ in range(h):A=[[sum(A[i][s]*P[s][j] for s in range(n)) for j in range(n)] for i in range(n)]
    return A

def check_exact_model(U,den2,m,dates,pairs,bins):
    n=len(U);k=len(pairs);nsite=len(dates)
    P=[[nrm(z) for z in row] for row in U]
    check(mats(U,[[bar(U[j][i]) for j in range(n)] for i in range(n)])==[[(den2,0) if i==j else Z for j in range(n)] for i in range(n)],'exact_unitary_normalization')
    K={(a,b,u,v):zprod([U[u][a],bar(U[u][b]),U[a][v],bar(U[b][v])]) for a,b,u,v in product(range(n),repeat=4)}
    for a,b in product(range(n),repeat=2):
        if a==b:continue
        check(sm(K[a,b,u,v] for u,v in product(range(n),repeat=2))==Z,'exact_unrestricted_one_anchor_orthogonality')
        for u,v,z,t in product(range(n),repeat=4):
            h,q=K[a,b,u,v],K[a,b,z,t]; good=matched(h,q)
            check(good==matched(bar(h),bar(q)),'conjugation_equivariant_local_classification')
            if good:
                xx,yy=mul(h,bar(q));X=2*xx-yy
                check(X>=0 and X*X>=3*yy*yy,'exact_pointwise_matched_angle_and_positive_real_part')
    f={}
    for x in product(range(n),repeat=m):
        f[x]=zprod(U[x[i]][x[(i+1)%m]] for i in range(m))
    actual=Counter();count_seen=0
    for x,w in f.items():
        seen=set()
        for subset in product((False,True),repeat=k):
            y=list(x);ok=True;cut=True
            for on,(c,e) in zip(subset,pairs):
                if not on:continue
                g,t=dates[c],dates[e];a,b=x[g],x[t]
                if a==b or bins[a]!=bins[b]:ok=False;break
                y[g],y[t]=b,a
                cut&=matched(K[a,b,x[(g-1)%m],x[(g+1)%m]],K[a,b,x[(t-1)%m],x[(t+1)%m]])
            if not ok:continue
            y=tuple(y);check(y not in seen,'once_counted_true_coordinate_pairs');seen.add(y)
            z=mul(w,bar(f[y]));count_seen+=1
            for label,flag in [('all',True),('match',cut),('id',not any(subset)),('compulsory',any(subset)),('comp_matched',cut and any(subset))]:
                if flag:actual[label]=add(actual.get(label,Z),z)
    loc={}
    for u,v,z,t in product(range(n),repeat=4):
        ident=sum(P[u][a]*P[a][v]*P[z][b]*P[b][t] for a,b in product(range(n),repeat=2))
        sw=[]
        for a,b in product(range(n),repeat=2):
            if a==b or bins[a]!=bins[b]:continue
            h,q=K[a,b,u,v],K[a,b,z,t]
            sw.append((mul(h,bar(q)),matched(h,q)))
        A=sm(zz for zz,c in sw);M=sm(zz for zz,c in sw if c)
        check(M[1]==0 and M[0]>=0 and A[1]==0,'true_local_sums_matched_nonnegative_unrestricted_real')
        loc[u,v,z,t]={'id':ident,'all':ident+A[0],'match':ident+M[0]}
    flat={s:F(sum(a[s] for a in loc.values()),n*n*den2**4) for s in ('all','match','id')}
    check(flat['id']==flat['all']==1 and 1<flat['match']<=2,'flat_signed_swap_loss_and_matched_gain')
    gaps=[(t-s)%m-2 for s,t in zip(dates,dates[1:]+dates[:1])];B=[ipower(P,g) for g in gaps]
    pred=Counter();pred_flat=Counter()
    for ep in product(range(n),repeat=2*nsite):
        u,v=ep[:nsite],ep[nsite:]
        bridge=prod(B[i][v[i]][u[(i+1)%nsite]] for i in range(nsite))
        for s in ('all','match','id'):
            factor=prod(loc[u[g],v[g],u[h],v[h]][s] for g,h in pairs)
            pred[s]+=factor*bridge;pred_flat[s]+=F(factor,n**nsite*den2**(2*nsite))
    for label in ('all','match','id'):
        check(actual[label]==(pred[label],0),'oriented_raw_path_sum_equals_full_true_bridge_contraction')
        check(pred_flat[label]==flat[label]**k,'flat_multiple_pair_factorization')
    check((pred['all']-pred['id'],0)==actual['compulsory'] and (pred['match']-pred['id'],0)==actual['comp_matched'],'nonempty_package_subtraction_exact')
    err=max(abs(F(n*B0[i][j],den2**g)-1) for B0,g in zip(B,gaps) for i,j in product(range(n),repeat=2))
    prec=F(pred['all'],den2**m);watch=F(pred['match'],den2**m)
    check(abs(prec-1)<=(1+4*err)**(2*k)-1,'true_link_expansion_total_bound')
    if err<=1:
        check((1-err)**(2*k)*flat['match']**k<=watch<=(1+err)**(2*k)*flat['match']**k,'true_positive_bridge_comparison')
    return count_seen

def finite_force_tests():
    rr=Random(625417)
    for it in range(260):
        N=41**rr.randrange(52,69);delta=N//10**75
        G=rr.randrange(5,16);mp=rr.randrange(2,7);W=(2*mp+8)*(G+2)
        B=rr.randrange(4,12);m=(B+10)*W+rr.randrange(W)
        d=[0]*m;hist=Counter()
        for j in range(B):
            openpairs=[rr.randrange(mp)]
            for a in range(mp):
                if rr.randrange(2) or a in openpairs:
                    h=j*W+2*a*(G+2);q=h+G+2;t=rr.randrange(1,delta//100+1)
                    d[h]=t;d[q]=-t
        maxstep=delta//1000;big=maxstep//10;first=rr.randrange(big//2,big)
        sep=[(0,first)]+[(rr.randrange(N//3,N//2),rr.randrange(1,max(2,big//(100*B)))) for _ in range(B-1)]
        for j,(aa,dd) in enumerate(sep):
            h=rr.randrange(1,9);sg=rr.choice((-1,1))
            for z in range(h):
                d[j*W+(2*mp+z)*(G+2)]=sg*dd
                hist[aa]-=sg;hist[aa+dd]+=sg
        r=[6*x-d[j-1]-d[(j+1)%m] for j,x in enumerate(d)]
        check(max(map(abs,r))<delta and sum(r)==4*sum(d),'actual_41_adic_clean_force_and_integer_total')
        check(0<abs(sum(r))<N//2 and abs(sum(r))>=big,'robust_macroscopic_unequal_anchor_lower_bound')
        hm=gcd(4,(pow(3,m,4)-1)%4)
        check(sum(pow(3,(m-j)%2,hm)*v for j,v in enumerate(r))%hm==0,'literal_deck_including_cyclic_seam')
        xnz=[i for i,v in enumerate(r) if v]
        gaps=sorted([(j-i)%m-1 for i,j in zip(xnz,xnz[1:]+xnz[:1])],reverse=True)
        check(gaps[1]<=2*W and 3*W<gaps[0]<14*W,'native_syndetic_unique_long_zero_run')
        for p in range(1,int(m**.5)+1):
            if m%p:continue
            for t in {p,m//p}-{m}:check(any(u!=r[(j+t)%m] for j,u in enumerate(r)),'every_proper_period_rejected')
        check(sum(1 for v in hist.values() if v)==2*B,'many_disjoint_occupation_coordinates')
    for s in range(4096):
        def modnorm(x):return min(x%4096,(-x)%4096)
        H=[h for h in range(1,9) if modnorm(h*s)<=512]
        check(H and min(modnorm(h*s)+16*h for h in H)<1024,'exact_anchor_phase_pigeonhole_plus_sector_margins')
    # A bridge can touch two main blocks; miss one unless at least ceil(B/2) are selected.
    for n in range(3,10):
        edges=[(i,(i+2)%n) for i in range(n)]+[(j,j) for j in range(2)]
        for mask in range(1<<len(edges)):
            q=mask.bit_count()
            touched={t for i,p in enumerate(edges) if mask>>i&1 for t in p}
            check(len(touched)<=2*q and (2*q>=n or len(touched)<n),'compulsory_exchange_zero_untouched_link_bound')

if __name__=='__main__':
    H,d=house((1,2,-1));K,e=house((2,1,-1));D=[[roots[(i*i+i)%3] if i==j else Z for j in range(3)] for i in range(3)]
    A=mats(H,mats(D,K));A=[[mul(A[i][j],roots[(i+j*j)%3]) for j in range(3)] for i in range(3)]
    had=[[I,I],[I,(-1,0)]]
    check_exact_model(A,(d*e)**2,7,[1,4],[(0,1)],[0,0,1])
    check_exact_model(A,(d*e)**2,8,[0,4],[(0,1)],[0,0,0])
    check_exact_model(had,2,12,[0,3,6,9],[(0,2),(1,3)],[0,0])
    check_exact_model(had,2,13,[1,4,7,10],[(0,3),(1,2)],[0,0])
    finite_force_tests()
    print(json.dumps({'status':'PASS','checks':dict(sorted(cnt.items())),'scope':'finite true path sums for synthetic unitaries and 41-adic profile guards; not a native spectral limit'},sort_keys=True))

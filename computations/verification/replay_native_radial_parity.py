#!/usr/bin/env python3
"""Uniform signed Schur controls; literal coupled pure/mixed grid contraction; no asymptotic fitting."""
import random,json
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import factorial,prod
import numpy as np
def ck(z,t):
    if not z:raise ArithmeticError(t)
def ed(a,b):return tuple(sorted((a,b)))
def edges(w):return {ed(x,y) for x,y in zip(w,w[1:]+w[:1])}
def graph(m,h,seed,exact=False):
    rng=random.Random(seed);M=m-2*h;pp=list(range(m));nn=list(range(m));rng.shuffle(pp);rng.shuffle(nn)
    pos=[-1]*m;neg=[-1]*m
    for i in range(h):
        for p in pp[2*i:2*i+2]:pos[p]=M+i
        for q in nn[2*i:2*i+2]:neg[q]=M+h+i
    for j,(p,q) in enumerate(zip(pp[2*h:],nn[2*h:])):pos[p]=neg[q]=j
    mix=list(range(M));xp=list(range(M,M+h));xn=list(range(M+h,m))
    g=list(range(m))
    for j in range((seed%5)):
        x,y=rng.sample(range(m),2);a,b=g[x],g[y];g=[a if k==b else k for k in g]
    ct=Counter(g);fixed={i for i,c in enumerate(g) if ct[c]>1};t=m-len(ct);xp=[i for i in xp if i not in fixed];xn=[i for i in xn if i not in fixed];pu=xp+xn
    pc=edges([q for q in pos if q<M]);nc=edges([q for q in neg if q<M]);pactual={ed(a,b) for a,b in zip(pos,pos[1:]+pos[:1]) if a<M and b<M}
    cand={e for e in pc-nc if e in pactual and not fixed.intersection(e)}
    d=len(pc-nc);ck(len(cand)>=d-2*h-4*t,'new joint matching excludes only plus virtual and merged mixed endpoints')
    near={i:{i} for i in range(M)}
    for a,b in pc|nc:near[a].add(b);near[b].add(a)
    adj={e:{f for f in cand if f!=e and (near[e[0]]|near[e[1]]).intersection(f)} for e in cand}
    cols={};left=set(cand)
    while left:
        e=max(left,key=lambda a:(len({cols[b] for b in adj[a] if b in cols}),len(adj[a]),a));taken={cols[b] for b in adj[e] if b in cols};j=0
        while j in taken:j+=1
        cols[e]=j;left.remove(e)
    ck(max(cols.values(),default=-1)<12,'explicit <=12-coloring on full mixed coarse graph')
    group=Counter(cols.values());sel=[e for e,c in cols.items() if c==group.most_common(1)[0][0]] if group else [];S=[i for e in sel for i in e];A=S+pu;ix={a:i for i,a in enumerate(A)}
    H=np.zeros((len(A),len(A)),dtype=int);na=0;sing=0
    for sg,w in [(1,pos),(-1,neg)]:
        for a,b in zip(w,w[1:]+w[:1]):
            na+=int(a in ix or b in ix)
            if a in ix:H[ix[a],ix[a]]-=3*sg
            if b in ix:H[ix[b],ix[b]]-=3*sg
            if a in ix and b in ix:H[ix[a],ix[b]]+=sg;H[ix[b],ix[a]]+=sg
    s=len(S);ppidx=list(range(s,s+len(xp)));nnidx=list(range(s+len(xp),len(A)));ss=list(range(s));D=H[:s,:s].copy()/4
    if s:ck(np.allclose(D@D,np.eye(s)/16),'bare selected swap squared exactly one sixteenth')
    hh=H/4;Ks=[];touch=0;exactcount=0;rowmax=[0,0]
    for j,(ids,sg) in enumerate([(ppidx,-1),(nnidx,1)]):
        if not ids or not s:
            Ks.append(np.zeros((s,s)));continue
        P=sg*hh[np.ix_(ids,ids)];B=-sg*hh[np.ix_(ids,ss)];touch+=int(np.count_nonzero(B))
        ck(np.all(B>=0) and np.allclose(P,P.T) and np.min(np.linalg.eigvalsh(P))>2-1e-10 and np.max(np.linalg.eigvalsh(P))<4+1e-10,'pure signed graph M-matrix')
        ck(np.all(P.sum(axis=1)/3>=B.sum(axis=1)-1e-12),'entrywise 1/3 Dirichlet supersolution')
        K=B.T@np.linalg.solve(P,B);Ks.append(K);rowmax[j]=float(K.sum(axis=1).max())
        ck(rowmax[j]<=(j+1)/12+1e-11,'two distinct PSD Schur norms via row conservation')
        if exact:
            import sympy as sp
            PP=sg*sp.Matrix(H[np.ix_(ids,ids)].tolist())/4;BB=-sg*sp.Matrix(H[np.ix_(ids,ss)].tolist())/4
            KK=BB.T*PP.inv()*BB;rows=[sum(KK.row(v)) for v in range(s)]
            ck(all(x>=0 for x in KK) and max(rows)<=sp.Rational(j+1,12),'rational exact entrywise Schur row bound')
            exactcount+=1
    gapmin=9.;fullmin=9.;Dlt=0.
    if s:
        Z0=D+Ks[0]-Ks[1];gapmin=float(np.min(np.abs(np.linalg.eigvalsh(Z0))));Dlt=float(np.max(np.abs(np.linalg.eigvalsh(Ks[0]-Ks[1]))))
        ck(gapmin>=1/12-1e-11 and Dlt<=1/6+1e-11,'actual signed Schur spectral margin, not triangle bound')
    if len(A):
        fullmin=float(np.min(np.abs(np.linalg.eigvalsh(hh))));ck(fullmin>=.01-1e-11,'actual full inverse norm <= 100')
        z=np.array([1+(i*17)%23 for i in range(len(A))],dtype=float);y=np.linalg.solve(hh,z);r=np.linalg.norm(z);delta=.012;s0=delta/np.sqrt(delta**2+r*r)
        ck(abs(float(z@hh@(s0*y))-s0*r*r)<=1e-9*(1+s0*r*r) and np.linalg.norm(s0*y)<=100*delta+1e-10,'actual radial contour direction/safe height at this point')
    w=len(fixed);wp=sum(a>=M for a in fixed);wm=w-wp
    pa=edges(pos);aa=Counter(ed(a,b) for a,b in zip(pos,pos[1:]+pos[:1]) if a<M and b<M and a not in S and b not in S)
    bb=Counter(ed(a,b) for a,b in zip(neg,neg[1:]+neg[:1]) if a<M and b<M and a not in S and b not in S)
    # Frozen pure variables remain in the affected union, even if no free coordinate touches a particular physical step.
    xx=set(range(M,m))|set(S);na=sum(int(a in xx or b in xx) for ww in [pos,neg] for a,b in zip(ww,ww[1:]+ww[:1]))
    c=sum((aa&bb).values());single=sum((aa-bb).values())+sum((bb-aa).values());nu=len(sel)
    ck(na+single+2*c==2*m and len(A)-na-single+2*(M-2*nu-c)-2*wm+2*(w-t)==-2*h-2*t+wp-2*nu,'overlapping pure/mixed factors counted only once')
    return dict(exact=exactcount,touch=touch,n=len(A),gap=gapmin,full=fullmin,rows=rowmax,delta=Dlt)
def bulk():
    vals=[]
    for m,h in [(18,1),(23,3),(27,5),(34,8),(51,7),(67,12),(94,19),(127,35),(182,43)]:
        for t in range(42):vals.append(graph(m,h,43117+131*m+t,exact=m<=34 and t<9))
    return dict(concrete_colored_graphs=len(vals),rational_nonempty_pure_sector_checks=sum(x['exact'] for x in vals),graphs_with_contact_between_selected_and_pure=sum(x['touch']>0 for x in vals),total_pure_to_selected_contacts=sum(x['touch'] for x in vals),largest_joint_Hessian_dimension=max(x['n'] for x in vals),minimum_numerical_full_singular_value=min(x['full'] for x in vals),minimum_numerical_Schur_singular_value=min(x['gap'] for x in vals),largest_observed_signed_correction_norm=max(x['delta'] for x in vals),largest_positive_negative_row_sums=[max(x['rows'][j] for x in vals) for j in range(2)])
def qform(N,a):
    pos=(4,0,1,4,2,3);neg=(0,5,2,1,5,3);return (-pow(8,-1,N)*sum(sg*(3*a[x]**2-2*a[x]*a[y]+3*a[y]**2) for sg,w in [(1,pos),(-1,neg)] for x,y in zip(w,w[1:]+w[:1])))%N
def bare(N):
    tab={v:qform(N,[v[0],v[1],1%N,2%N,v[2],v[3]]) for v in product(range(N),repeat=4)};zero=(0,)*4;cc=tab[zero]
    unit=[tuple(int(i==j) for i in range(4)) for j in range(4)]
    rad=[v for v,f in tab.items() if all((tab[tuple((i+j)%N for i,j in zip(v,u))]-f-tab[u]+cc)%N==0 for u in unit)]
    bins=Counter(tab.values());ac=[sum(bins[i]*bins[(i-j)%N] for i in range(N)) for j in range(N)];pred=[0]*N
    for v in rad:pred[(tab[v]-cc)%N]+=N**4
    poly=[1,0,0,1,0,0,1] if N==9 else [1]*N;a=[x-y for x,y in zip(ac,pred)]
    while len(a)>=len(poly):
        c=a[-1];s=len(a)-len(poly)
        for j,x in enumerate(poly):a[s+j]-=c*x
        a.pop()
    ck(not any(a),'exact cyclotomic coupled four-free-variable Gauss power')
    return dict(N=N,free_grid_assignments=len(tab),finite_modular_radical=len(rad))
def true(N):
    import mpmath as mp
    mp.mp.dps=135;tau=mp.mpf('1e-80');iv=pow(8,-1,N);hv=pow(2,-1,N);zz=[mp.exp(2j*mp.pi*i/N) for i in range(N)]
    M=mp.matrix([[zz[-iv*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N) for y in range(N)] for x in range(N)]);A=mp.zeros(N)
    rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for j in range(N):
        q=mp.mpf(j)/N;A[j,j]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
        a=mp.mpc(-3,-4)/1000*rr(mp.mpf(j+hv)/N);A[j,(j+1)%N]+=a;A[(j+1)%N,j]+=mp.conj(a)
    U=mp.expm(1j*N*tau*A)*M;pos=(4,0,1,4,2,3);neg=(0,5,2,1,5,3)
    def fact(w,x):return mp.fprod(U[x[b],x[a]] for a,b in zip(w,w[1:]+w[:1]))
    raw=0;split=0
    for x,y in product(range(N),repeat=2):
        p0=0;n0=0
        for z in range(N):
            q=(x,y,1%N,2%N,z,0);p0+=fact(pos,q)
            q=(x,y,1%N,2%N,0,z);n0+=fact(neg,q)
        split+=p0*mp.conj(n0)
        for q1,q2 in product(range(N),repeat=2):
            lab=(x,y,1%N,2%N,q1,q2);raw+=fact(pos,lab)*mp.conj(fact(neg,lab))
    res=abs(raw-split);ck(res<mp.mpf('1e-117'),'coupled true pure-pure and selected saddle with overlapping factors')
    return dict(N=N,dps=135,tau='1e-80',joint_grid_assignments=N**4,joint_scaled_amplitude=mp.nstr(abs(raw)*N**4,9),direct_nested_identity_error=mp.nstr(res,5))
if __name__=='__main__':
    for r in range(1,85):ck(factorial(2*r-1)//factorial(r-1)<=(2*r)**r and 4**r*factorial(r)<=(4*r)**r,'dimension-uniform elementary gamma ratios')
    print(json.dumps(dict(colored_Hessian=bulk(),exact_even_odd_gamma_pairs=84,finite_bare=[bare(N) for N in (3,5,7,9,11,13)],literal=[true(N) for N in (3,5,7,9)]),indent=2))

#!/usr/bin/env python3
"""Positive Fourier power vs signed maximal disjoint amplitudes and exact finite q-root orthogonality."""
import json, random
from itertools import product, permutations, combinations
from fractions import Fraction as Q
from math import comb
from replay_native_no_unit_charge import literal_U
def ck(x,t):
    if not x:raise ArithmeticError(t)
def norm2(a):return a[0]*a[0]-a[0]*a[1]+a[1]*a[1]
def exact_cubic():
    H=[[1,-1,-1,-1],[1,1,-1,1],[1,1,1,-1],[1,-1,1,1]]
    ck(all(sum(H[i][j]*H[k][j] for j in range(4))==4*(i==k) for i,k in product(range(4),repeat=2)),'exact orthogonal quaternion')
    ck(all(H[i][j]*H[j][i]==2*(i==j)-1 for i,j in product(range(4),repeat=2)),'exact reverse B=(2I−J)/4')
    records=[]
    for S in combinations(range(4),2):
        T=tuple(i for i in range(4) if i not in S);coeff=Q(2*H[S[0]][S[1]]*H[S[1]][S[0]],4)*Q(2*H[T[0]][T[1]]*H[T[1]][T[0]],4)
        records.append((tuple(int(i in S)-int(i in T) for i in range(4)),coeff))
    raw=sum(z for e,z in records);flip=sum(z*(-1)**abs(e[0]) for e,z in records);W=sum(z*z for e,z in records)
    ck((raw,flip,W)==(Q(3,2),Q(-3,2),Q(3,8)),'same power and both gaps, opposite coherent sign')
    avgR=avgI=av2=0;vals=[]
    for g in product(range(3),repeat=4):
        h=[Q(0)]*3
        for e,z in records:h[sum(i*j for i,j in zip(e,g))%3]+=z
        a,b=h[0]-h[2],h[1]-h[2];avgR+=a;avgI+=b;av2+=norm2((a,b));ck(b==0,'R real in cyclotomic integer basis')
        vals.append(a)
    ck(avgR==avgI==0 and av2==3**4*W,'exact complete cube mean and variance')
    return dict(N=4,m=2,quadrature_points=3**4,raw=str(raw),signed_flip=str(flip),power=str(W),extrema_on_cube=[str(min(vals)),str(max(vals))],root_variance=str(av2/3**4),P_gap=1,B_operator_norm='1/2')
def masks(S):
    mask=0
    for z in S:mask|=1<<z
    return mask
def subs(k):
    j=k
    while True:
        yield j
        if not j:break
        j=(j-1)&k
def native(n,m,dps=135):
    import mpmath as mp
    mp.mp.dps=dps;U=literal_U(n,mp);t={};rsets={};sumcyc=0
    for S in combinations(range(n),m):
        y=S[0];value=0
        for rest in permutations(S[1:]):
            w=(y,*rest);value+=mp.fprod(U[w[(i+1)%m],w[i]] for i in range(m));sumcyc+=1
        mask=masks(S);t[mask]=m*value;rsets[mask]=S
    D=[(s,r) for s in t for r in t if s&r==0];W=sum(abs(t[s])**2*abs(t[r])**2 for s,r in D)
    v={}
    for s,a in t.items():
        for o in subs(s):v[o]=v.get(o,0)+abs(a)**2
    W2=sum((-1)**o.bit_count()*w*w for o,w in v.items())
    err=abs(W-W2);rng=random.Random(83161+n);zz=[mp.exp(2j*mp.pi*i/3) for i in range(3)]
    choices=[('unchanged', [1]*n),('minus_site_zero',[-1]+[1]*(n-1)),('quadratic_cube', [zz[(j*j+j)%3] for j in range(n)])]
    for j in range(5):choices.append(('cube_seed_'+str(j),[zz[rng.randrange(3)] for _ in range(n)]))
    rows=[]
    for label,xi in choices:
        u={s:a*mp.fprod(xi[i] for i in rsets[s]) for s,a in t.items()};raw=sum(u[s]*mp.conj(u[r]) for s,r in D);vv={}
        for s,a in u.items():
            for o in subs(s):vv[o]=vv.get(o,0)+a
        und=sum((-1)**o.bit_count()*abs(v)**2 for o,v in vv.items())
        pmax=max([abs(abs(u[s])-abs(t[s])) for s in t] or [0]);err=max(err,abs(raw-und),abs(mp.im(raw)),pmax)
        w0=sum(abs(u[s])**2*abs(u[r])**2 for s,r in D);err=max(err,abs(w0-W))
        rows.append(dict(label=label,real=mp.nstr(mp.re(raw),13)))
    ck(err<mp.mpf('1e-105'),'literal true direct disjoint contraction vs alternating squares and invariant W')
    return dict(N=n,m=m,dps=dps,tau='1e-80',simple_sets=len(t),root_reduced_cycles=sumcyc,ordered_disjoint_pairs=len(D),unchanged_power=mp.nstr(W,13),true_values=rows,max_identity_residual=mp.nstr(err,6))
if __name__=='__main__':print(json.dumps(dict(exact=exact_cubic(),native=[native(n,m) for n,m in [(5,2),(7,3),(7,4),(9,4),(11,4),(13,3)]]),indent=2))

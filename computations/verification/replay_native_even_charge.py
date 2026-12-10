#!/usr/bin/env python3
"""Finite real-Wick/coarsening diagrams, native matched geometry and linear-twist parity checks."""
from itertools import product,combinations,permutations
from collections import defaultdict,Counter
from math import comb,factorial,prod
from fractions import Fraction as Q
import random,json
def ck(z,t):
    if not z:raise ArithmeticError(t)
Z=(0,0);I=(1,0)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cj(a):return a[0],-a[1]
def sc(a,b):return a[0]*b,a[1]*b
def sq(a):return a[0]**2+a[1]**2
def sm(it):
    a=Z
    for v in it:a=add(a,v)
    return a
def pr(it):
    a=I
    for v in it:a=mul(a,v)
    return a
def matmul(a,b):
    n=len(a);return [[sm(mul(a[i][k],b[k][j]) for k in range(n)) for j in range(n)] for i in range(n)]
def parts(n):
    if not n:yield ();return
    for p in parts(n-1):
        for j in range(1+len(set(p))):yield p+(j,)
def moments(n):
    k=[0]*(n+1)
    for a in range(1,n+1):k[a]=int(a%2==0)-sum(comb(a-1,j-1)*k[j]*int((a-j)%2==0) for j in range(1,a))
    return k
def e(a,b):return tuple(sorted((a,b)))
def edges(w):return {e(w[i],w[(i+1)%len(w)]) for i in range(len(w))}
def matrix(n,seed):
    if n==2:return [[I,(0,1)],[(0,1),I]]
    if seed%2:
        v=(1,2,2);return [[(9*int(i==j)-2*v[i]*v[j],0) for j in range(3)] for i in range(3)]
    return [[((i*i+3*j+2*i*j+seed)%5-2,(i+2*j*j+3*seed)%5-2) for j in range(n)] for i in range(n)]
def evenexact(n,m,seed):
    A=matrix(n,seed);T=defaultdict(lambda:Z);ww={}
    for x in product(range(n),repeat=m):
        a=pr(A[x[(j+1)%m]][x[j]] for j in range(m));ww[x]=a;o=tuple(x.count(i) for i in range(n));T[o]=add(T[o],a)
    L=sum(sq(z) for z in T.values());G=sum(prod(factorial(t) for t in o)*sq(z) for o,z in T.items())
    parity=sm(mul(a,cj(b)) for o,a in T.items() for p,b in T.items() if all((i-j)%2==0 for i,j in zip(o,p)))
    signs=0
    for s in product((-1,1),repeat=n):
        U=[[sc(A[i][j],s[i]) for j in range(n)] for i in range(n)];M=U
        for _ in range(m-1):M=matmul(M,U)
        signs+=sq(sm(M[j][j] for j in range(n)))
    ck(parity==(Q(signs,2**n),0),'entire even charge sector equals unit sign ensemble on finite path matrix')
    cum=moments(2*m);by=defaultdict(lambda:Z);cnt=0;rcount=0;assign=0
    for p in parts(2*m):
        sz=Counter(p)
        if any(v%2 for v in sz.values()):continue
        cnt+=1;t=m-len(sz);coef=prod(cum[v] for v in sz.values());ways=Counter({0:1});num=1
        for i,k in sz.items():
            a=p[:m].count(i);b=k-a;c=Counter()
            for cross in range(min(a,b)+1):
                if (a-cross)%2 or (b-cross)%2:continue
                pp=(a-cross)//2;mm=(b-cross)//2;c[pp]+=factorial(a)*factorial(b)//(2**(pp+mm)*factorial(pp)*factorial(mm)*factorial(cross))
            m0=prod(range(1,k,2));ck(sum(c.values())==m0,'exact number of all pairing refinements in an even block');num*=m0
            d=Counter()
            for l,v in ways.items():
                for j,w in c.items():d[l+j]+=v*w
            ways=d
        rcount+=num;allval=Z
        for q in product(range(n),repeat=len(sz)):
            x=tuple(q[j] for j in p);allval=add(allval,mul(ww[x[:m]],cj(ww[x[m:]])));assign+=1
        for h,k in ways.items():by[h,t]=add(by[h,t],sc(allval,Q(coef*k,num)))
    ck(sm(by.values())==parity and by[0,0]==(G,0),'exact distributed cumulant sum and oriented Wick base')
    residue=sm(z for ht,z in by.items() if ht!=(0,0));ck(add(residue,(G-L,0))==(parity[0]-L,0),'nonzero even-charge oriented debias')
    return dict(N=n,m=m,seed=seed,even_partitions=cnt,pairing_refined_diagrams=rcount,block_label_assignments=assign,oriented_Wick=str(G),sign_second=str(parity[0]),even_nonzero_residue=str(parity[0]-L),nonbase_diagrams=str(residue[0]))
def geometries():
    rng=random.Random(120619);count=0;nc=0;defs=Counter();maxs=0;maxpins=0
    for m in (14,17,25,46,67,103):
        for test in range(115):
            h=(0 if test%5==0 else (1 if test%5==1 else rng.randrange(1,m//2+1)));M=m-2*h
            pp=list(range(m));qq=list(range(m));rng.shuffle(pp);rng.shuffle(qq)
            pos=[None]*m;neg=[None]*m
            for i in range(h):
                for p in pp[2*i:2*i+2]:pos[p]=M+i
                for q in qq[2*i:2*i+2]:neg[q]=M+h+i
            for j,(p,q) in enumerate(zip(pp[2*h:],qq[2*h:])):pos[p]=neg[q]=j
            # Arbitrary coarsening of base variables, including mixed/pure identifications.
            mg=list(range(m));t=0
            for _ in range(rng.randint(0,m//3)):
                x,y=rng.sample(range(m),2);a,b=mg[x],mg[y]
                if a!=b:mg=[a if z==b else z for z in mg];t+=1
            ct=Counter(mg);mark={i for i,x in enumerate(mg) if ct[x]>1};w=len(mark);wp=sum(x>=M for x in mark);wm=w-wp
            pa=list(zip(pos,pos[1:]+pos[:1]));na=list(zip(neg,neg[1:]+neg[:1]));ap=sum(x>=M or y>=M for x,y in pa+na)
            nearp={x for x,y in pa+na if x<M and y>=M}|{y for x,y in pa+na if x>=M and y<M}
            E1={e(x,y) for x,y in pa if x<M and y<M};E2={e(x,y) for x,y in na if x<M and y<M}
            ck(ap<=8*h and len(nearp)<=8*h and w<=2*t and wp<=min(2*h,2*t),'native pure incidences and merger rank losses')
            touch=set();matched=0;d=0
            if M>=14:
                vp=[x for x in pos if x<M];vq=[x for x in neg if x<M];P=edges(vp);Q0=edges(vq);d=len(P-Q0)
                ne={i:{i} for i in vp}
                for x,y in P|Q0:ne[x].add(y);ne[y].add(x)
                candidates={a for a in P-Q0 if not (nearp|mark).intersection(a)};ck(all(a in E1-E2 for a in candidates),'surviving candidate is actual one-step exclusive')
                ck(len(candidates)>=d-16*h-4*t,'candidate deficit after all pure/merged exclusions')
                adj={a:{b for b in candidates if a!=b and (ne[a[0]]|ne[a[1]]).intersection(b)} for a in candidates}
                colors={};left=set(candidates)
                while left:
                    x=max(left,key=lambda a:(len({colors[b] for b in adj[a] if b in colors}),len(adj[a]),a));used={colors[b] for b in adj[x] if b in colors};k=0
                    while k in used:k+=1
                    colors[x]=k;left.remove(x)
                ck(max(colors.values(),default=-1)<12,'explicit <=12 coloring of affected geometry')
                groups=Counter(colors.values())
                if groups:
                    k=groups.most_common(1)[0][0];sel=[a for a in candidates if colors[a]==k];matched=len(sel);touch={x for a in sel for x in a}
                ck(12*matched>=d-16*h-4*t,'surviving usable pair count')
            C0=E1&E2;F=E1^E2
            c=sum(not touch.intersection(a) for a in C0);s=sum(not touch.intersection(a) for a in F)
            ck(ap+7*matched+s+2*c==2*m,'all genuine signed factors accounted once')
            if M>=14:ck(s<=2*d+4*h,'remaining single edges including broken virtual corridor mates')
            lhs2=2*h-wp-ap-5*matched-s+2*(M-2*matched-c)-2*wm+2*(w-t)
            ck(lhs2==-2*h-2*t+wp-2*matched and lhs2<=-2*max(h,t)-2*matched,'full doubled exponent incl frozen and restored pure labels')
            count+=1;nc+=len(touch)//2;maxs=max(maxs,matched);maxpins=max(maxpins,w);defs['tiny_M' if M<14 else 'long_M']+=1
    return dict(configurations=count,signed_pairs_selected=nc,largest_selected_matching=maxs,maximum_merged_pair_variables=maxpins,cases=dict(defs))
def native(N,m):
    import mpmath as mp
    mp.mp.dps=135;tau=mp.mpf('1e-80');iv=pow(8,-1,N);hv=pow(2,-1,N);zz=[mp.exp(2j*mp.pi*i/N) for i in range(N)]
    MM=mp.matrix([[zz[-iv*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N) for y in range(N)] for x in range(N)]);A=mp.zeros(N);rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for j in range(N):
        q=mp.mpf(j)/N;A[j,j]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
        a=mp.mpc(-3,-4)/1000*rr(mp.mpf(j+hv)/N);A[j,(j+1)%N]+=a;A[(j+1)%N,j]+=mp.conj(a)
    U=mp.expm(1j*N*tau*A)*MM;T=defaultdict(lambda:mp.mpc(0));nwords=0
    for x in product(range(N),repeat=m):
        a=mp.fprod(U[x[(j+1)%m],x[j]] for j in range(m));T[tuple(x.count(i) for i in range(N))]+=a;nwords+=1
    L=sum(abs(a)**2 for a in T.values());F=[mp.mpc(0) for _ in range(N)];tr=0
    for o,a in T.items():
        for f,b in T.items():
            e0=tuple(i-j for i,j in zip(o,f))
            if not any(e0) or any(j%2 for j in e0):continue
            dip=sum(i*j for i,j in enumerate(e0))%N;F[dip]+=a*mp.conj(b);tr+=1
    vals=[];nph=0;res=0
    for k in range(N):
        val=0
        for eps in product((-1,1),repeat=N):
            V=mp.diag([s*zz[(k*j)%N] for j,s in enumerate(eps)])*U;P=V**m;val+=abs(sum(P[j,j] for j in range(N)))**2;nph+=1
        vals.append(val/(2**N)-L);res=max(res,abs(vals[-1]-sum(zz[(k*d)%N]*v for d,v in enumerate(F))))
    res=max(res,abs(sum(abs(v)**2 for v in vals)/N-sum(abs(v)**2 for v in F)))
    ck(res<mp.mpf('1e-110'),'all native one-bit and linear-dipole charged moments including inverse resolution')
    return dict(N=N,m=m,dps=135,tau='1e-80',true_position_words=nwords,native_even_charge_occupancy_pairs=tr,actual_sign_character_diagonals=nph,unnormalized_even_residue=mp.nstr(vals[0],11),dipole_norm=mp.nstr(mp.sqrt(sum(abs(v)**2 for v in F)),9),max_identity_error=mp.nstr(res,5))
if __name__=='__main__':print(json.dumps(dict(exact=[evenexact(n,m,s) for n,m,s in [(2,3,1),(3,3,1),(3,4,1),(3,4,2),(2,5,1)]],geometry=geometries(),native=[native(3,4),native(3,5),native(5,4),native(7,4)]),indent=2))

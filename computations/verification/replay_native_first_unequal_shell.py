#!/usr/bin/env python3
"""Exact Hardy/marked shell controls and literal native closed/reopened matrix paths."""
from itertools import product,permutations,combinations
from collections import defaultdict,Counter
from fractions import Fraction as Q
from math import prod,factorial
import json

def ck(p,t):
    if not p:raise ArithmeticError(t)
z=(0,0);one=(1,0)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def cj(a):return a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sq(a):return a[0]**2+a[1]**2
def sc(a,n):return a[0]*n,a[1]*n
def sm(t):
    a=z
    for i in t:a=add(a,i)
    return a
def pr(t):
    a=one
    for i in t:a=mul(a,i)
    return a
def mm(a,b):
    n=len(a);return [[sm(mul(a[i][k],b[k][j]) for k in range(n)) for j in range(n)] for i in range(n)]
def edges(x):return {tuple(sorted((x[j],x[(j+1)%len(x)]))) for j in range(len(x))}
def occ(x,n):return tuple(x.count(i) for i in range(n))
def mat(kind):
    if kind=='house':
        v=(1,2,2);return [[(9*int(i==j)-2*v[i]*v[j],0) for j in range(3)] for i in range(3)],9
    if kind=='fourier':
        zz=[(1,0),(0,1),(-1,0),(0,-1)];return [[zz[i*j%4] for j in range(4)] for i in range(4)],2
    if kind=='twisted':
        zz=[(1,0),(0,1),(-1,0),(0,-1)];return [[zz[([1,3,0,2][i]*j+(i*i+i)//2+j)%4] for j in range(4)] for i in range(4)],2
    if kind=='skew':
        A=[[0,-2,-2,-1],[2,0,-1,2],[2,1,0,-2],[1,-2,2,0]];return [[(s,0) for s in r] for r in A],3
def exact(kind,m):
    H,q=mat(kind);n=len(H);V=mm(H,H);M=m-1
    un=mm(H,[[cj(H[j][i]) for j in range(n)] for i in range(n)])
    ck(all(un[i][j]==(q*q*(i==j),0) for i,j in product(range(n),repeat=2)),'exact unitary numerator')
    C=[[mul(V[i][j],cj(H[i][j])) for j in range(n)] for i in range(n)]
    ck(all(sm(C[i])==sc(H[i][i],q*q)==sm(C[j][i] for j in range(n)) for i in range(n)),'both exact diagonal identities for U^2 o conj(U)')
    T=defaultdict(lambda:z);allwords=defaultdict(list)
    for x in product(range(n),repeat=m):
        val=pr(H[x[(j+1)%m]][x[j]] for j in range(m));o=occ(x,n);T[o]=add(T[o],val);allwords[o].append(val)
    b=defaultdict(lambda:z);c=defaultdict(lambda:z);J=0;L=sum(sq(a) for a in T.values());rep=0;raw=z;pc=0
    for o,a in T.items():
        support=sum(t>0 for t in o);rep+=prod(factorial(i) for i in o)*sum(i*(i-1)//2 for i in o)*sq(a)
        for j,oi in enumerate(o):
            if not oi:continue
            k=list(o);k[j]-=1;k=tuple(k);b[k]=add(b[k],a);c[k]=add(c[k],sc(a,oi));J+=sq(a)
        for f in T:
            if sum(abs(i-j) for i,j in zip(o,f))==2:
                # Raw rooted-pair check for small dimensions; distribution over
                # all native coordinate words, not permutation or phase averaging.
                raw=add(raw,mul(a,cj(T[f])));pc+=len(allwords[o])*len(allwords[f])
    row=sum(sq(a) for a in b.values())-J
    ck(raw==(row,0) and sum((m-sum(t>0 for t in o))*sq(a) for o,a in T.items())==m*L-J,'entire unweighted signed shell and occupied support')
    D={};B=defaultdict(lambda:z)
    for x in product(range(n),repeat=M):
        val=pr((V if j==0 else H)[x[(j+1)%M]][x[j]] for j in range(M));o=occ(x,n);D[x]=val;B[o]=add(B[o],val)
    ck(all(c[k]==sc(B[k],m) for k in c),'lowered formal derivative is a single marked U^2 trace')
    diff=sum(sq(sub(b[k],c[k])) for k in b)
    ck(diff<=(m-1)*(m*L-J)<=m*rep,'weighted Hardy-to-ordinary derivative repeat bound')
    eg=sum(sq(a) for a in B.values());G=sum(prod(factorial(t) for t in k)*sq(a) for k,a in B.items())
    rpt=sum(prod(factorial(t) for t in k)*sum(t*(t-1)//2 for t in k)*sq(a) for k,a in B.items())
    ck(0<=G-eg<=rpt,'marked Wick-to-once positive bound')
    W=z;Wrep=z;zero_forward=z;zero_reverse=z;cnt=0
    orig=tuple(range(M));ee=edges(orig);rp={x:sum(t*(t-1)//2 for t in occ(x,n)) for x in D}
    for p in permutations(orig):
        rr=z;rrp=z
        for x,a in D.items():
            c0=mul(a,cj(D[tuple(x[j] for j in p)]));rr=add(rr,c0);rrp=add(rrp,sc(c0,rp[x]))
        W=add(W,rr);Wrep=add(Wrep,rrp);cnt+=1
        if ee!=edges(p):continue
        rev=(p[1]-p[0])%M!=1;marker=(p[0]-int(rev))%M
        mats=[]
        for j in range(M):
            X=V if j==0 else H;Y=V if j==marker else H
            mats.append([[mul(X[a][b],cj(Y[b][a] if rev else Y[a][b])) for b in range(n)] for a in range(n)])
        matprod=mats[0]
        for u in mats[1:]:matprod=mm(u,matprod)
        ck(sm(matprod[i][i] for i in range(n))==rr,'individual marked forward/reverse cyclic root, signed orientation')
        if rev:zero_reverse=add(zero_reverse,rr)
        else:zero_forward=add(zero_forward,rr)
    ck(W==(G,0) and Wrep==(rpt,0),'all marked Wick and corresponding positive retained-repeat exact permutation sums')
    return dict(matrix=kind,N=n,m=m,raw_charge_one_ordered_word_pairs=pc,ordinary_position_words=n**m,marked_position_words=n**M,marked_root_bijections=cnt,root_orientations=2*M,
                exact_R1=str(Q(row,q**(2*m))),exact_marked_once=str(Q(eg,q**(2*m))),exact_marked_forward=str(Q(zero_forward[0],q**(2*m))),exact_marked_reverse=str(Q(zero_reverse[0],q**(2*m))),exact_Hardy_correction_squared=str(Q(diff,q**(2*m))))

def nativeU(N,mp):
    tau=mp.mpf('1e-80');iv=pow(8,-1,N);hv=pow(2,-1,N);z0=[mp.exp(2j*mp.pi*i/N) for i in range(N)]
    M=mp.matrix([[z0[-iv*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N) for y in range(N)] for x in range(N)]);A=mp.zeros(N)
    rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for j in range(N):
        q=mp.mpf(j)/N;A[j,j]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
        a=mp.mpc(-3,-4)/1000*rr(mp.mpf(j+hv)/N);A[j,(j+1)%N]+=a;A[(j+1)%N,j]+=mp.conj(a)
    return mp.expm(1j*N*tau*A)*M,A,M
def native(N,m,grid=False):
    import mpmath as mp
    mp.mp.dps=150;U,A,M0=nativeU(N,mp);V=U*U;K=m-1
    T=defaultdict(lambda:mp.mpc(0));B=defaultdict(lambda:mp.mpc(0));Tword={};Bword={}
    for l,tab in ((m,T),(K,B)):
        for x in product(range(N),repeat=l):
            a=mp.fprod((V if l==K and j==0 else U)[x[(j+1)%l],x[j]] for j in range(l))
            tab[occ(x,N)]+=a;(Tword if l==m else Bword)[x]=a
    b=defaultdict(lambda:mp.mpc(0));c=defaultdict(lambda:mp.mpc(0));J=0
    for o,a in T.items():
        for j in range(N):
            if o[j]:
                k=list(o);k[j]-=1;k=tuple(k);b[k]+=a;c[k]+=o[j]*a;J+=abs(a)**2
    R=sum(a*mp.conj(z0) for o,a in T.items() for p,z0 in T.items() if sum(abs(i-j) for i,j in zip(o,p))==2)
    aerr=abs(R-(sum(abs(a)**2 for a in b.values())-J));err=max(aerr,max(abs(c[k]-m*B[k]) for k in c))
    if N==3 and m==4:
        # A fully independent sum over raw path pairs with no coefficient grouping.
        pos=[(x,occ(x,N),a) for x,a in Tword.items()]
        raw=sum(a*mp.conj(b0) for x,o,a in pos for y,p,b0 in pos if sum(abs(i-j) for i,j in zip(o,p))==2)
        err=max(err,abs(raw-R))
    C=mp.matrix([[V[i,j]*mp.conj(U[i,j]) for j in range(N)] for i in range(N)])
    err=max(err,max(abs(sum(C[i,j] for j in range(N))-U[i,i]) for i in range(N)),max(abs(sum(C[j,i] for j in range(N))-U[i,i]) for i in range(N)))
    eg=sum(abs(x)**2 for x in B.values());qcount=0
    if grid:
        k=m+1;zz=[mp.exp(2j*mp.pi*i/k) for i in range(k)];r2=0;e2=0
        for g in product(range(k),repeat=N-1):
            d=[1]+[zz[i] for i in g];dU=mp.diag(d)*U;pm=dU**m;cm=U*(dU**(m-1));tt=sum(pm[i,i] for i in range(N));ct=sum(cm[i,i] for i in range(N))
            # For the shell extraction |sum d|^2 shifts individual local Fourier degree by 1.
            # k>m is sufficient here only if no alias with a balanced nonzero charge
            # differing from a first-shell charge by k on two coordinates (|diff_i|<=m+1).
            # Use a second grid of k=m+2 below when computing that shell exactly.
            e2+=abs(ct)**2;qcount+=1
        err=max(err,abs(e2/qcount-eg))
        k=m+2;zz=[mp.exp(2j*mp.pi*i/k) for i in range(k)];cnt=0
        for g in product(range(k),repeat=N-1):
            d=[1]+[zz[i] for i in g];p=(mp.diag(d)*U)**m;tt=sum(p[i,i] for i in range(N))
            r2+=(abs(sum(d))**2-N)*abs(tt)**2;cnt+=1
        err=max(err,abs(r2/cnt-R));qcount+=cnt
    ck(err<mp.mpf('1e-120'),'literal original ensemble-free shell/marked and independently sampled return identities')
    return dict(N=N,m=m,tau='1e-80',dps=150,ordinary_words=len(Tword),marked_words=len(Bword),independent_phase_diagonals=qcount,R1=mp.nstr(R.real,12),marked_once=mp.nstr(eg,12),Hardy_discrepancy=mp.nstr(aerr,5),max_identity_residual=mp.nstr(err,5))

def saddle(N):
    import mpmath as mp
    mp.mp.dps=145;U,_,_=nativeU(N,mp);V=U*U;pos=(0,1,2,3,4);neg=(0,2,3,1,4);ex=(0,N//2,N-1);res=0;ops=0;out=[]
    for pp,nn in [(2,1),(1,1),(2,2),(1,2),(4,3)]:
        # Same exclusive ordinary pair {0,1}; neither marked arc is ever that pair.
        steps=[]
        for order,mark,sg in ((pos,pp,1),(neg,nn,-1)):
            for j in range(5):
                a,b=order[j],order[(j+1)%5]
                if a<2 or b<2:steps.append((a,b,j==mark,sg))
        ck(len(steps)==7,'seven incident coarse factors')
        t=sum(v for a,b,v,sg in steps);coarse=0;opened=0
        for i,j in product(range(N),repeat=2):
            x=(i,j,*ex)
            aa=mp.fprod(((V if v else U)[x[b],x[a]] if sg==1 else mp.conj((V if v else U)[x[b],x[a]])) for a,b,v,sg in steps)
            coarse+=aa
            for holes in product(range(N),repeat=t):
                f=1;it=iter(holes)
                for a,b,v,sg in steps:
                    if v:
                        h=next(it);val=U[x[b],h]*U[h,x[a]]
                    else:val=U[x[b],x[a]]
                    f*=val if sg==1 else mp.conj(val)
                opened+=f;ops+=1
        res=max(res,abs(opened-coarse));out.append(dict(t=t,plus_mark=pp,negative_mark=nn,scaled_native_amplitude=mp.nstr(abs(opened)*N**mp.mpf('2.5'),9)))
    ck(res<mp.mpf('1e-119'),'actual reopening of positive/negative unitary holes, including holes on same/different endpoints')
    return dict(N=N,tau='1e-80',dps=145,summed_configurations=ops,geometry=out,max_residual=mp.nstr(res,5))
def schur():
    cases=0;minmargin=None
    for t in (0,1,2):
        for coarse in (-1,1):
            for holes in product(list(product((0,1),(-1,1),(-1,1))),repeat=t):
                a=[Q(0),Q(0)];base=[[Q(0),Q(coarse,4)],[Q(coarse,4),Q(0)]]
                HH=[[Q(0) for _ in range(2+t)] for _ in range(2+t)]
                for i in range(2):
                    for j in range(2):HH[i][j]=base[i][j]
                for k,(vertex,di,mi) in enumerate(holes):
                    dd=Q(di*3,2);of=Q(mi,4);a[vertex]-=of*of/dd;HH[vertex][2+k]=HH[2+k][vertex]=of;HH[2+k][2+k]=dd
                det=sum(((-1)**sum(int(p[i]>p[j]) for i,j in combinations(range(2+t),2)))*prod(HH[i][j] for i,j in enumerate(p)) for p in permutations(range(2+t)))
                Ds=a[0]*a[1]-Q(1,16);ck(det==Ds*prod(HH[i][i] for i in range(2,2+t)) and abs(Ds)>=Q(1,18),'exact finite mixed Schur determinant bound')
                cases+=1;minmargin=abs(Ds) if minmargin is None else min(minmargin,abs(Ds))
    return dict(exact_signed_hole_incidence_hessians=cases,min_abs_Schur_det=str(minmargin))
if __name__=='__main__':
    print(json.dumps(dict(exact=[exact(kind,m) for kind,m in [('house',4),('house',5),('house',6),('fourier',4),('fourier',5),('twisted',4),('twisted',5),('twisted',6),('skew',5)]],schur=schur(),native=[native(3,4,True),native(3,5,True),native(5,4,True),native(7,4)],reopened=[saddle(n) for n in (3,5,7)]),indent=2))

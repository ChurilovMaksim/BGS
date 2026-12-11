#!/usr/bin/env python3
"""Independent exact symplectic characters and actual finite Bloch/coordinate return checks."""
from fractions import Fraction as F
from collections import defaultdict,deque
from itertools import product
from functools import lru_cache
import random,json
import mpmath as mp
L=((3,-4),(-2,3));S=((3,4),(2,3));B=((0,1),(-1,6));I=((1,0),(0,1))
def ck(a,s):
    if not a:raise ArithmeticError(s)
def mm(X,Y):return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*Y)) for row in X)
def mv(X,v):return tuple(sum(u*w for u,w in zip(row,v)) for row in X)
def pw(M,k):
    A=I
    while k:
        if k&1:A=mm(A,M)
        k//=2
        if k:M=mm(M,M)
    return A
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def om(x,y):return x[0]*y[1]-x[1]*y[0]
def lc(x):return tuple(6*t-x[i-1]-x[(i+1)%len(x)] for i,t in enumerate(x))
def std(x,N):
    x%=N;return x if x<=N//2 else x-N
@lru_cache(None)
def fix(M,m):
    (a,b),(c,d)=pw(M,m);a-=1;d-=1;G=abs(a*d-b*c);seen={(0,0)};q=deque(seen)
    while q:
        x,y=q.popleft()
        for u,v in ((d,-c),(-b,a)):
            z=((x+u)%G,(y+v)%G)
            if z not in seen:seen.add(z);q.append(z)
    ck(len(seen)==G,'fixed group size')
    return G,sorted(seen)
def pos(A,v,m,G):
    z=v;x=[]
    for j in range(m):
        x.append(z[0]%G);z=mv(A,z)
    return tuple(x)

def character_geometry(m):
    G,gg=fix(L,m);H,qq=fix(B,m);ck(H==G,'two equal determinant orders')
    W=defaultdict(list)
    for a in gg:W[pos(L,a,m,G)].append(a)
    h=2 if m%2 else 4
    ck(set(map(len,W.values()))=={h} and len(W)*h==G,'covering image and fibers')
    thetas=[pos(B,q,m,G) for q in qq];rng=random.Random(23*m)
    tested=0;twisted=0
    for theta in (thetas if G<=196 else rng.sample(thetas,65)):
        n=tuple(x//G for x in lc(theta));s0=(-4*theta[0],3*theta[0]-theta[-1]);sM=mv(pw(L,m),s0)
        ck(all(j%G==0 for j in sub(sM,s0)),'integer lifted terminal drift')
        if any(sub(sM,s0)):twisted+=1
        for a in (gg if G<=196 else rng.sample(gg,63)):
            aa=sub(mv(pw(L,m),a),a);ck(all(v%G==0 for v in aa),'slot winding integer')
            w=tuple(v//G for v in aa)
            c1=sum(u*v for u,v in zip(n,pos(L,a,m,G)));c2=-om(w,sM)
            ck((c1-c2)%G==0,'Green identity and exact Bloch sign per individual winding')
            tested+=1
    return dict(m=m,G=G,h=h,character_pairs=tested,genuine_endpoint_drift_characters=twisted)

def mf(x):return mp.mpf(x.numerator)/x.denominator if isinstance(x,F) else mp.mpf(x)
def e(x):return mp.expjpi(2*mf(x))
def run(N,m,tauS,prec):
    mp.mp.dps=prec;tau=mp.mpf(tauS);iv=pow(8,-1,N);hv=pow(2,-1,N);rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    M=mp.matrix([[e(F((-iv*(3*x*x-2*x*y+3*y*y))%N,N))/mp.sqrt(N) for y in range(N)] for x in range(N)])
    def Weyl(k):
        l,kk=k;W=mp.zeros(N)
        for x in range(N):W[x,(x+l)%N]=(-1)**((l*kk)%2)*e(F((kk*(x+hv*l))%N,N))
        return W
    @lru_cache(None)
    def V(sd): # sd is the actual phase-space shift in UNDIVIDED grid units
        sx,sp=map(mf,sd);A=mp.zeros(N)
        for x in range(N):
            q=(x+sx)/N
            A[x,x]=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
            vv=mp.mpc(-3,-4)/1000*rr(q+mp.mpf(".5")+mp.mpf(1)/(2*N))*mp.expjpi(2*sp/N)
            A[x,(x+1)%N]+=vv;A[(x+1)%N,x]+=mp.conj(vv)
        return mp.expm(1j*N*tau*A)*M
    def tr(K):return mp.fsum(K[i,i] for i in range(N))
    @lru_cache(None)
    def bloch(t):
        k=sub(mv(pw(S,m),t),t);ck(all(y.denominator==1 for y in k),'terminal plane Weyl index')
        k=tuple(int(x) for x in k);P=mp.eye(N);z=t
        for j in range(m):P=P*V(z);z=mv(S,z)
        val=abs(tr(P*Weyl((k[0],-k[1]))))**2
        return val,abs(tr(P))**2
    G,gg=fix(L,m);_,qq=fix(B,m);theta=[tuple(F(u,G) for u in pos(B,q,m,G)) for q in qq]
    Gf=[tuple(F(u,G) for u in a) for a in gg]
    EC=[bloch(t)[0] for t in Gf]
    C={}
    for a in Gf:
        w=sub(mv(pw(L,m),a),a);C[a]=mp.fsum(zz*e(om(w,t)) for t,zz in zip(Gf,EC))/G
    pc=defaultdict(lambda:mp.mpc(0))
    for a in Gf:
        aa=tuple(int(x*G) for x in a);pc[pos(L,aa,m,G)]+=C[a]
    err=wrong=pck=mp.mpf(0)
    for th in theta:
        n=tuple(int(q) for q in lc(th)); sl=[(-4*th[i],3*th[i]-th[i-1]) for i in range(m)]
        v=mv(pw(L,m),sl[0]);T=mp.eye(N)
        for j in range(m):
            ii=(j+1)%m;T=Weyl((0,n[ii]))*V(sl[ii])*T
        local=abs(tr(T))**2;E,omit=bloch(v)
        po=mp.fsum(c*e(F(sum(j*k for j,k in zip(n,q)),G)) for q,c in pc.items())
        err=max(err,abs(local-E));pck=max(pck,abs(local-po));wrong=max(wrong,abs(local-omit))
    cols=list(product(range(N),repeat=m));U=V((F(0),F(0)))
    amp=[mp.fprod(U[x[(j+1)%m],x[j]] for j in range(m)) for x in cols]
    actual=defaultdict(lambda:mp.mpc(0)); group=defaultdict(lambda:mp.mpc(0))
    # m=1,2 only in dense quantum controls: explicit real inverse with numerator
    # matrix and denominator G=4,32 rather than solving the Bloch DFT backwards.
    adj=((1,),) if m==1 else ((6,2),(2,6))
    for i,x in enumerate(cols):
        for j,y in enumerate(cols):
            z=sub(x,y);ld=lc(z);w=tuple((d-std(d,N))//N for d in ld);q=tuple(t%G for t in mv(adj,w))
            actual[q]+=amp[i]*mp.conj(amp[j])
    allkeys=set(actual)|set(pc);gap=[abs(actual[q]-pc[q]) for q in allkeys]
    ck(abs(sum(actual.values())-sum(pc.values()))<mp.mpf(10)**(-prec+8),'exact totals')
    ck(err<mp.mpf(10)**(-prec+8) and pck<mp.mpf(10)**(-prec+8),'gauge/Bloch and actual winding pushforward')
    ck(abs(mp.im(pc[(0,)*m]))<mp.mpf(10)**(-prec+8) and all(abs(x)<=mp.re(pc[(0,)*m])+mp.mpf(10)**(-prec+8) for x in pc.values()),'positive definite principal bound')
    return dict(N=N,m=m,group_order=G,tau=tauS,precision=prec,all_coordinate_pairs=len(cols)**2,
                gauge_fibre_energy_error=mp.nstr(err,5),independent_full_winding_DFT_error=mp.nstr(pck,5),
                omitting_terminal_max_error=mp.nstr(wrong,8),actual_vs_winding_l2=mp.nstr(mp.sqrt(mp.fsum(v*v for v in gap)),14),
                actual_principal_shadow=mp.nstr(mp.re(actual[(0,)*m]),17),
                winding_pushforward_principal=mp.nstr(mp.re(pc[(0,)*m]),17))
if __name__=='__main__':
    geo=[character_geometry(m) for m in [1,2,3,4,5]]
    dense=[run(n,m,tau,preci) for n,m,tau,preci in [(3,1,'0.037',85),(5,1,'0.037',85),(3,2,'0.037',85),(5,2,'0.037',85),(3,1,'1e-80',200),(5,1,'1e-80',200),(3,2,'1e-80',200)]]
    ck(max(float(v['omitting_terminal_max_error']) for v in dense if v['tau']=='0.037')>0.1,'actual terminal guard')
    print(json.dumps(dict(scope='exact integer Bloch pairing check; actual finite full-winding inverse DFT and independently constructed shifted Hamiltonians; coupling 0.037 is a stress control, not asymptotic evidence',
        exact_character_pairs=sum(r['character_pairs'] for r in geo),geometry=geo,dense=dense),indent=2))

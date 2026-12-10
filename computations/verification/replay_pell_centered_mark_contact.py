#!/usr/bin/env python3
"""Short Pell contact proof: exact modular coefficient, constant, cluster and
lacunarity checks; optional actual small-matrix high-precision regression.
The huge physical dimensions are NOT diagonalized. No statistical inference.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import argparse,hashlib,itertools,json

def chk(x):
    if not x: raise ArithmeticError('certificate failure')
def isprime(r):return r>=2 and all(r%d for d in range(2,isqrt(r)+1))
def pell(r):
    a,b=1,0
    for _ in range(r):a,b=a+2*b,a+b
    return a
def T(n,N=None):
    k,l=n;w=(3*k+2*l,4*k+3*l)
    return w if N is None else tuple(x%N for x in w)
def coeff():
    rk={0:Q(1),1:Q(1,2),7:-Q(1,2),6:-Q(1,4),8:-Q(1,4)}
    def h(k):return rk.get(abs(k),Q(0))
    c={}
    for k in range(-9,10):
        for l in (-1,0,1):
            if l:z=(-3*h(k)/1000,-4*l*h(k)/1000)
            else:z=(h(k)/10+(Q(1,2) if abs(k)==7 else 0)-(Q(1,10) if not k else 0),-(h(k-1)-h(k+1))/200)
            if z!=(0,0):c[k,l]=z
    return c
def proof():
    c=coeff();chk(len(c)==32 and c[(7,0)]==(Q(9,20),0))
    caps=[sum((abs(re)+abs(im))*(abs(k)+abs(l))**p for (k,l),(re,im) in c.items()) for p in (0,1,2)]
    chk(caps[0]<2 and caps[1:]==[Q(7491,1000),Q(51871,1000)])
    chk(2*Q(355,113)*caps[1]<48 and (2*Q(355,113))**2*caps[2]<2050)
    # Geometric displacement moments using lambda >5 for both ends.
    # sums p and (1+|k|)*p^2 where p=.5*lambda^-j (early) or .5*lambda^-(j+1) (late)
    u=Q(1,5);v=u*u
    S=(1+u)/(2*(1-u))
    L=(1/(1-v)**2+v*(1/(1-v)**2+1/(1-v)))/4
    chk(S<1 and L<1)
    chk((Q(48**2,2)+2050+4100)*L+Q(48**2,2)*S**2<10000)
    chk(Q(3969,100)==2*Q(9,20)**2*8*Q(7,2)**2)
    chk(216*4**4<16**4 and Q(39**2,3000*17**2)>Q(1,600))
    chk(600**2*3000**2==3240000000000)
    chk(Q(2091,10)/100**2*(Q(1,2)-Q(41**2,24*100**2))>Q(102,10000))
    chk(1-Q(2092,10)/(2*100**2)>Q(98,100))
    tau=Q(1,10**80);J=10**78;R=110
    rows=[];overlap_rows=0
    for r in range(23,184,2):
        N=pell(r);chk(N>500000*r*r and r*r*N*tau<=Q(1,10**5))
        labels={(k%N,l%N):(k,l) for k,l in c}
        cor={}
        for n,(a,b) in c.items():
            w=n;rec=[]
            for j in range(r):
                wmod=(w[0]%N,w[1]%N)
                if wmod in labels:rec.append((j,labels[wmod]))
                w=T(w,N)
            chk(w==(n[0]%N,n[1]%N))
            cross=sum(a*c[m][0]+b*c[m][1] for _,m in rec)
            chk(cross>0)
            if len(rec)==2:
                chk(cross==Q(18,4000000) and rec[1][0] in (1,r-1))
            else:chk(rec==[(0,n)])
            cor[n]=rec
        chk(sum(len(z)==2 for z in cor.values())==4 and len(cor[(7,0)])==1 and len(cor[(-7,0)])==1)
        overlap_rows+=r*len(c)
        # Check universal generous errors at this exact r: sqrt(r) <=r,
        # sqrt(3)<7/4. The bounds are loose even so.
        chk(Q(3969,100)-(2050*r+20000)*r*N*tau>=39)
        chk(Q(7,4)*1025+(2050*r+70000)*N*tau*r<3000)
        chk(2*r*r*N*tau<1)
        # Every coordinate at four-fold support fits before wrap on each of four blocks.
        W=list(c); maxi=max(max(map(abs,w)) for w in W)
        for j in range((r+3)//4-1):
            W=[T(w) for w in W];maxi=max(maxi,max(max(map(abs,w)) for w in W))
        chk(4*maxi<N)
        # Finite: 5^-R majorizes lambda^-R; 1/(1-lambda^-m)<2.
        K=-(-(N*N*tau).numerator//(N*N*tau).denominator)
        if r<=105:
            chk(K==1)
            eps=8*R*N*tau+96*J*tau/Q(5**R)
            chk(eps<Q(1,10**37))
            # Rational lower sqrt(r)>4.79 at all these r.
            D=2*N*N*tau*(Q(65,100)/Q(479,100)+2*r*N*tau)
            chk(D<Q(28,100) and (1-D*D/2)**2*(1-Q(r,N))>Q(92,100)**2)
            chk(Q(92,100)*Q(102,10000)-Q(1,10**37)*r/Q(98,100)>Q(9,1000))
        else:
            chk(K>1 and 64*N*tau+48*J*tau/Q(5**8)<Q(2,10000))
        rows.append(dict(r=r,N=str(N),positive_raw_orbit_labels=len(c),K=str(K),
                         actual_cluster_contact_gain_floor=str(N//(3240000000000*r*K))))
    r=105;N=pell(r)
    chk(N==7769927470067109254612252866121474934193)
    chk(Q(N,3240000000000*r)>228*10**23 and Q(N,10000*r)>739*10**31)
    chk(Q(9,1000)**2*Q(N,r)>(77*10**15)**2)
    Nk=pell(151);K=-(-(Nk*Nk*tau).numerator//(Nk*Nk*tau).denominator)
    chk(Q(Nk,3240000000000*151*K)>649*10**5)
    Nk=pell(183);K=-(-(Nk*Nk*tau).numerator//(Nk*Nk*tau).denominator)
    chk(Q(Nk,10000*183*K)>9786)
    # Exhaustive actual primitive four-sum support at two small no-wrap
    # blocks. Pair-sum midpoint grouping conserves all ordered multiplicities.
    from collections import defaultdict
    counts=[]
    for L0 in (4,6,9):
        labels=[];W=list(c)
        for j in range(L0):
            labels.extend((j,w) for w in W);W=[T(w) for w in W]
        pairs=defaultdict(set)
        for j,w in labels:
            for k,vv in labels:
                pairs[w[0]+vv[0],w[1]+vv[1]].add((j,k))
        hits=set()
        for (x,y),t in pairs.items():
            if (-x,-y) in pairs:
                for a in t:
                    for b in pairs[-x,-y]:
                        js=sorted(a+b)
                        chk(js[1]-js[0]<=2 and js[3]-js[2]<=2)
                        hits.add(a+b)
        chk(len(hits)<=216*L0**2)
        counts.append([L0,len(hits),len(pairs)])
    return dict(raw_symbol_abs_masses=list(map(str,caps)),modular_return_rows=overlap_rows,
                finite_odd_indices=rows,lacunary_four_tuple_rows=counts,
                fixed_charge=J,warning="finite fixed tau; infinite claim has shrinking coupling; no huge matrices diagonalized")
def small_matrices():
    # r=3,N=7 is an independent matrix regression OUTSIDE the proved
    # r>=23 family. It tests (3) and its finite-fibre sign with both literal
    # and amplified coupling. Not used to prove the tower estimates.
    import mpmath as mp
    mp.mp.dps=190
    N=7;r=3;c=coeff();lam=3+2*mp.sqrt(2);u=(mp.mpf('.5'),-1/(2*mp.sqrt(2)))
    s=(-1/(2*lam),-1/(2*mp.sqrt(2)*lam))
    mpq=lambda q:mp.mpf(q.numerator)/q.denominator
    e=lambda x:mp.exp(2j*mp.pi*x)
    root=[e(mp.mpf(j)/N) for j in range(N)]
    M=mp.matrix(N);i8=pow(8,-1,N);i2=pow(2,-1,N)
    for x in range(N):
        for y in range(N):M[x,y]=root[-i8*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N)
    def Gen(w):
        A=mp.matrix(N)
        for (a,b),(cr,ci) in c.items():
            z=(mpq(cr)+1j*mpq(ci))*e((a*w[0]+b*w[1])/N)
            for x in range(N):A[x,(x+b)%N]+=z*root[a*(x+i2*b)%N]
        return A
    def tr(X):return sum(X[j,j] for j in range(N))/N
    def hs(X):return mp.sqrt(max(0,mp.re(tr(X.H*X))))
    G=Gen((0,0));rho=tr(M**r)
    chk(hs(M**r-rho*mp.eye(N))<mp.mpf('1e-186'))
    R=5
    results=[]
    for st in ('1e-80','0.00001'):
        t=mp.mpf(st);x=N*t;U=mp.expm(1j*x*G)*M
        Q0=lambda w:mp.expm(1j*x*Gen(w))*M
        H=mp.matrix(N);families=[]
        for w0 in (u,s):
            shifts=[]
            for k in range(R):shifts.append(tuple(v*lam**(-k) for v in w0))
            families.append(shifts)
        for side,shifts in enumerate(families):
            for l,w in enumerate(shifts):
                j=l if side==0 else -(l+1)
                H += (M**j)*(-N**2*((Gen(w)+Gen(tuple(-v for v in w)))/2-G))*(M**(-j))
        Ac=mp.matrix(N)
        for sign in (-1,1):
            early,late=mp.eye(N),mp.eye(N)
            for w in families[0]:early=early*Q0(tuple(sign*v for v in w))
            for w in reversed(families[1]):late=late*Q0(tuple(sign*v for v in w))
            Ac+=(U**(-R)*late)*(early*U**(-R))/2
        B=(mp.conj(rho)*U**r-rho*(U**r).H)/(2j*r*x)
        H0=sum((M**j*G*M**(-j) for j in range(r)),mp.matrix(N))/r
        err=hs(Ac-mp.eye(N)+1j*t*H/N)
        chk(err<10000*t*t)
        actual=-N*mp.im(tr((Ac-mp.eye(N))*B))/t
        bare=mp.re(tr(H*H0))
        chk(abs(actual-bare)<(2050*r+20000)*N*abs(t))
        chk(bare>0 and actual>0)
        results.append(dict(N=N,r=r,R=R,tau=st,centered_hs_remainder_over_tau2=mp.nstr(err/t**2,13),
                            detected_covariance=mp.nstr(actual,16),bare_reference=mp.nstr(bare,16)))
    return results
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--matrix',action='store_true');opt=p.parse_args()
    ans=proof()
    if opt.matrix:ans['physical_small_matched_edges']=small_matrices()
    ans['self_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(ans,sort_keys=True))

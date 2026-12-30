#!/usr/bin/env python3
import argparse, itertools, json, random
from fractions import Fraction as Q
from dataclasses import dataclass


def require(h,msg):
    if not h: raise RuntimeError(msg)

@dataclass(frozen=True)
class G:
    r: Q = Q(0)
    i: Q = Q(0)
    @staticmethod
    def to(x): return x if isinstance(x,G) else G(Q(x),Q(0))
    def __add__(a,b):
        b=G.to(b); return G(a.r+b.r,a.i+b.i)
    __radd__=__add__
    def __neg__(a):return G(-a.r,-a.i)
    def __sub__(a,b):return a+(-G.to(b))
    def __rsub__(a,b):return G.to(b)+(-a)
    def __mul__(a,b):
        b=G.to(b); return G(a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r)
    __rmul__=__mul__
    def conj(a):return G(a.r,-a.i)
    def __truediv__(a,b):
        b=G.to(b); c=b.r*b.r+b.i*b.i; x=a*b.conj();return G(x.r/c,x.i/c)
    def __rtruediv__(a,b):return G.to(b)/a
    def __pow__(a,n):
        if n<0:return (1/a)**(-n)
        q=G(Q(1)); b=a
        while n:
            if n&1:q=q*b
            b=b*b;n//=2
        return q
I=G(Q(0),Q(1))
def z(t):return (1+I*t)/(1-I*t)
def cot(a,b):return I*(a+b)/(a-b)
def p(xs,m):return sum((a**m for a in xs),G())

def loop(xs,m):
    # units pi/N=1; derivative is 2im z^m
    d=2*I*m*p(xs,m)
    for a,b in itertools.combinations(xs,2):
        d+=2*(2*I*m*a**m if a==b else cot(a,b)*(a**m-b**m))
    return d

def formula(xs,m):
    if m==0:return G()
    if m<0:return formula(xs,-m).conj()
    return 2*I*(len(xs)*p(xs,m)+sum((p(xs,k)*p(xs,m-k) for k in range(1,m)),G()))

def tests():
    rng=random.Random(631); modes=pairs=probes=0
    for _ in range(100):
        n=rng.randrange(2,8); xs=[z(Q(rng.randrange(-6,7),7)) for j in range(n)]
        for m in range(0,12):
            require(loop(xs,m)==formula(xs,m),'positive Fourier loop factor N')
            if m:
                require(loop(xs,-m)==formula(xs,-m),'negative Fourier loop')
                d=n*(p(xs,m)*p(xs,-m)-m)+(p(xs,-m)*sum((p(xs,k)*p(xs,m-k) for k in range(1,m)),G())).r
                direct=p(xs,-m)*loop(xs,m)-p(xs,m)*loop(xs,-m)-4*I*m*n
                require(direct==4*I*d,'opposite Fourier screened wedge')
                pairs+=1
            modes+=1
        for w in [G(Q(1,3),Q(1,4)),G(Q(3,2),Q(1,7)),G(Q(-1,4),Q(1,5))]:
            rw=[cot(w,a) for a in xs]; H=sum(rw,G())
            val=sum((r*r+1 for r in rw),G())
            for i,j in itertools.combinations(range(n),2):
                ri,rj=rw[i],rw[j]
                q=ri*ri+1 if xs[i]==xs[j] else cot(xs[i],xs[j])*(ri-rj)
                require(q==ri*rj+1,'cotangent pair loop')
                val+=2*q;probes+=1
            require(val==H*H+n*n,'secular loop constant')
            for ww in [G(Q(1,7),Q(-1,3)),G(Q(7,4),Q(1,2))]:
                for a,ri in zip(xs,rw):
                    rj=cot(ww,a)
                    require(ri*rj==cot(w,ww)*(rj-ri)-1,'secular product divided difference')
                    probes+=1
    return {'modes':modes,'opposite_mode':pairs,'rational_resolvent':probes}

def physical():
    import mpmath as mp
    mp.mp.dps=109; tau=mp.mpf('1e-80'); tol=mp.mpf('1e-86'); out=[]
    def tr(M):return sum(M[i,i] for i in range(M.rows))
    for N in (3,5,7,9,11):
        root=[mp.exp(2j*mp.pi*j/N) for j in range(N)]; i8=pow(8,-1,N)
        M=mp.matrix(N); A=mp.matrix(N); R=lambda x:(1-mp.cos(14*mp.pi*x/N))*(1+mp.cos(2*mp.pi*x/N))
        for x in range(N):
            for y in range(N):M[x,y]=root[(-i8*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
            A[x,x]=mp.cos(14*mp.pi*x/N)+R(x)/10+R(x)*mp.sin(2*mp.pi*x/N)/100-mp.mpf(1)/10
            A[x,(x+1)%N]=mp.mpc(-3,-4)/5*R((x+(N+1)//2)%N)/200
            A[(x+1)%N,x]=mp.conj(A[x,(x+1)%N])
        U=mp.expm(1j*N*tau*A)*M; E=mp.eye(N)
        require(mp.norm(U.H*U-E)<tol,'actual literal unitary')
        require(mp.norm(U-M)>tau/100,'actual literal tiny kick must not be rounded to bare')
        # z=e^(2 pi i w/N) in upper-half-plane disk. H via actual resolvent.
        z0=mp.mpc(mp.mpf(1)/50,mp.mpf(1)/100)
        H=1j*mp.pi/N*tr((z0*E+U)*(z0*E-U)**-1)
        powers=[mp.mpc(N)]; P=E
        for k in range(1,71):P=P*U.H;powers.append(tr(P))
        value=-4*(mp.pi/N)**2*sum(z0**m*(N*powers[m]+sum(powers[k]*powers[m-k] for k in range(1,m))) for m in range(1,71))
        err=abs(H**2+mp.pi**2-value)
        require(err<tol,'actual native secular loop against independently computed power traces')
        out.append({'N':N,'error':str(err)})
    return out

def adverse(mode):
    xs=[z(Q(1,3)),z(Q(2,3)),z(Q(-1,5))]
    if mode=='bad-loop-Nminusm':
        m=2;wrong=2*I*((len(xs)-m)*p(xs,m)+p(xs,1)**2);require(loop(xs,m)==wrong,'lost diagonal derivative')
    elif mode=='bad-loop-resolvent-constant':
        w=G(Q(1,4));r=[cot(w,a) for a in xs];H=sum(r,G());val=H*H+len(xs)**2;require(val==H*H,'missing secular loop constant')
    elif mode=='bad-opposite-mode':
        m=2; require(p(xs,-m)*loop(xs,m)-p(xs,m)*loop(xs,-m)==p(xs,-m)*loop(xs,m)-p(xs,m)*loop(xs,-m)-4*I*m*len(xs),'lost diagonal wedge derivative')
    else: raise ValueError(mode)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--adverse',choices=['bad-loop-Nminusm','bad-loop-resolvent-constant','bad-opposite-mode']); a=ap.parse_args()
    if a.adverse:
        adverse(a.adverse);raise RuntimeError('invalid implementation unexpectedly passed')
    r=tests();r['literal_native']=physical();print(json.dumps(r,sort_keys=True,indent=2))
if __name__=='__main__':main()

#!/usr/bin/env python3
import argparse,itertools,json,random
from fractions import Fraction as Q
from verify_native_screened_ward_loop import require


def det(A):
    n=len(A);A=[row[:] for row in A];D=Q(1)
    for i in range(n):
        j=next((k for k in range(i,n) if A[k][i]),None)
        if j is None:return Q(0)
        if j!=i:A[j],A[i]=A[i],A[j];D=-D
        pivot=A[i][i];D*=pivot
        for k in range(i+1,n):
            c=A[k][i]/pivot
            for l in range(i+1,n):A[k][l]-=c*A[i][l]
    return D

def sylvester(rng):
    cnt=0
    for _ in range(1200):
        r=rng.randrange(1,7);s=rng.randrange(1,7);T=[[Q(rng.randrange(-7,8),17) for j in range(s)] for i in range(r)]
        A=[[Q(i==j)-sum(T[i][k]*T[j][k] for k in range(s)) for j in range(r)] for i in range(r)]
        B=[[Q(i==j)-sum(T[k][i]*T[k][j] for k in range(r)) for j in range(s)] for i in range(s)]
        require(det(A)==det(B),'frequency dual Fredholm finite Sylvester')
        cnt+=1
    return cnt

def void_events():
    ncases=0
    for N in range(3,10):
        for pattern in itertools.product((0,1),repeat=N):
            def V(d):return sum(not any(pattern[(s+j)%N] for j in range(d)) for s in range(N))
            for d in range(1,N):
                for h in range(1,min(d,N-d)+1):
                    event=0
                    for s in range(N):
                        A=[pattern[(s+j)%N] for j in range(h)]
                        C=[pattern[(s+j)%N] for j in range(h,d)]
                        B=[pattern[(s+j)%N] for j in range(d,d+h)]
                        event+=bool(any(A) and not any(C) and any(B))
                    require(V(d-h)-2*V(d)+V(d+h)==event,'stationary two-strip void identity')
                    ncases+=1
    return ncases

def nystrom():
    import numpy as np
    from numpy.polynomial.legendre import leggauss
    from numpy.polynomial.hermite import hermgauss
    from math import sqrt,pi
    q,w=leggauss(110);t,v=hermgauss(160)
    def determinant(M):
        vals=np.linalg.eigvalsh((M+M.T)/2)
        require(vals[-1]<1+1e-12 and vals[0]>-1e-10,'positive Nystrom contraction')
        return float(np.prod(1-vals))
    def dual(d,beta,sigma):
        if d==0:return 1.
        z=d*q/2;ww=d*w/2;K=beta*sqrt(2*pi)*sigma*np.exp(-2*pi*pi*sigma*sigma*(z[:,None]-z[None,:])**2)
        return determinant(K*np.sqrt(ww[:,None]*ww[None,:]))
    duality=[]
    for beta,sigma,d in itertools.product((.2,.65),(.25,.55),(0.5,1.,1.7)):
        x=sqrt(2)*sigma*t;ww=beta*sqrt(2)*sigma*v
        K=d*np.sinc(d*(x[:,None]-x[None,:]));left=determinant(K*np.sqrt(ww[:,None]*ww[None,:]));right=dual(d,beta,sigma)
        require(abs(left-right)<1e-8,'Gaussian real and frequency dual determinant')
        duality.append({'beta':beta,'sigma':sigma,'d':d,'error':abs(left-right)})
    convex=[]
    for beta,sigma in itertools.product((.2,.65,.85),(.25,.55)):
        for d,h in ((.4,.15),(.8,.3),(1.2,.4),(1.7,.3)):
            vl=dual(d-h,beta,sigma);vm=dual(d,beta,sigma);vr=dual(d+h,beta,sigma)
            delta=vl-2*vm+vr;require(delta>0 and vl>vm>vr,'strict midpoint-convex decreasing dual void')
            convex.append({'beta':beta,'sigma':sigma,'d':d,'h':h,'second_difference':delta})
    jan=[]
    for beta,sigma in itertools.product((.2,.65,.85),(.25,.55)):
        d=1.6;z=d*q/2;ww=d*w/2;S=np.sqrt(ww)
        fun=lambda x,y:beta*sqrt(2*pi)*sigma*np.exp(-2*pi*pi*sigma*sigma*(x[:,None]-y[None,:])**2)
        B=fun(z,z)*S[:,None]*S[None,:];V=determinant(B)
        for xy in [np.array([-.65,.55]),np.array([-.2,.2]),np.array([-.45,.11,.52])]:
            R=fun(xy,xy)+(fun(xy,z)*S[None,:])@np.linalg.solve(np.eye(len(z))-B,fun(z,xy)*S[:,None]); density=V*np.linalg.det(R)
            require(density>0,'positive Janossy density for distinct sites')
            jan.append({'beta':beta,'sigma':sigma,'num':len(xy),'density':float(density)})
    # Strict Jensen incl mean below 1 without intensity preservation.
    mix=[]
    for beta,sigma in ((.3,.25),(.7,.5)):
        for d1,d2,p in ((0.,2.,.5),(.2,1.3,.5),(.5,1.5,.5),(.5,1.1,.4)):
            mean=p*d1+(1-p)*d2
            require(mean<=1+1e-15,'mixed mean≤1 setup')
            lhs=p*dual(d1,beta,sigma)+(1-p)*dual(d2,beta,sigma); benchmark=dual(1.,beta,sigma)
            require(lhs>benchmark,'strict decreasing convex bounded density pin')
            mix.append({'mean':mean,'gap':lhs-benchmark})
    return {'duality':duality,'convex':convex,'janossy':jan,'mixture':mix}

def adverse(mode):
    if mode=='bad-dual-dim':
        T=[[Q(1,2),Q(1,3)]];left=det([[1-sum(x*x for x in T[0])]]);right=1-sum(x*x for x in T[0])**2;require(left==right,'wrong finite dual determinant')
    elif mode=='bad-strip-sign':require(3-2*2+2==3-2*2-2,'inclusion-exclusion last void sign')
    else: raise ValueError(mode)

def main():
    a=argparse.ArgumentParser();a.add_argument('--adverse',choices=['bad-dual-dim','bad-strip-sign']);args=a.parse_args()
    if args.adverse:adverse(args.adverse);raise RuntimeError('invalid implementation did not fail')
    rng=random.Random(741);r={'sylvester':sylvester(rng),'void_event_cases':void_events(),'nystrom':nystrom()};print(json.dumps(r,sort_keys=True,indent=2))
if __name__=='__main__':main()

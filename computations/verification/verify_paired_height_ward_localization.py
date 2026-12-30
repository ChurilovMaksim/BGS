#!/usr/bin/env python3
import argparse,itertools,json,random
from fractions import Fraction as Q
from verify_native_screened_ward_loop import require


def algebra(rng):
    ncases=0
    for _ in range(2500):
        x=Q(rng.randrange(-1000,1001),13);y=Q(rng.randrange(1,100),37)
        z1=x*x+y*y;z2=x*x+4*y*y
        lhs=2*y/z1-2*y/z2; rhs=6*y**3/(z1*z2)
        require(lhs==rhs and rhs>0,'positive paired-height kernel tail cancellation')
        dp=-4*y*x/z1**2+4*y*x/z2**2
        exdp=-12*y**3*x*(2*x*x+5*y*y)/(z1*z2)**2
        require(dp==exdp,'paired-height derivative cancellation')
        ncases+=1
    return ncases

def kernel():
    import numpy as np
    rng=np.random.default_rng(1168);out=[]
    for N in (5,11,101,1001):
        c=np.pi/N; dist=lambda x:np.abs((x+N/2)%N-N/2)
        for t,y in ((0,.2),(1,1),(-1.3,2.1),(2.2,.3)):
            h=np.sinh(c*y);ch=np.cosh(c*y); H=h*h; J=4*H*ch*ch;const=3+2*H;pref=2*c*h**3*ch
            def f(x):
                q=np.sin(c*(x-t))**2;return pref*(const-2*q)/((H+q)*(J+q))
            def fp(x):
                q=np.sin(c*(x-t))**2;return f(x)*(-2/(const-2*q)-1/(H+q)-1/(J+q))*c*np.sin(2*c*(x-t))
            def reg(x):return -c*np.sin(2*c*x)/(2*(np.sinh(c)**2+np.sin(c*x)**2))
            testx=np.linspace(-N/2,N/2,12001);norm=float(np.max((1+dist(testx))**3*np.abs(f(testx)))+np.max((1+dist(testx))**4*np.abs(fp(testx))))
            x=rng.uniform(-N/2,N/2,5000);w=rng.uniform(-N/2,N/2,5000)
            x=np.concatenate([x,x[:100],np.full(100,N/2),np.zeros(100)])
            w=np.concatenate([w,x[:100],-N/2+np.linspace(.001,.2,100),np.linspace(N/5,N/2,100)])
            d=(x-w+N/2)%N-N/2;core=np.empty_like(d); mask=np.abs(d)>1e-12
            core[mask]=c/np.tan(c*d[mask])*(f(x[mask])-f(w[mask]));core[~mask]=fp(x[~mask])
            jc=core-f(x)*reg(w)-f(w)*reg(x)
            ratio=float(np.max(np.abs(jc)*(1+dist(x))**2*(1+dist(w))**2/norm));require(ratio<40,'stronger corrected pair kernel sampled bound')
            # Independently compare stable arithmetic to the original paired-cot expression.
            q=np.sin(c*(testx-t))**2
            original=2*c*np.sinh(2*c*y)/(2*(np.sinh(c*y)**2+q))-c*np.sinh(4*c*y)/(2*(np.sinh(2*c*y)**2+q))
            diff=float(np.max(np.abs(f(testx)-original)));require(diff<1e-10,'stable periodized paired formula')
            out.append({'N':N,'height':y,'center':t,'sampled_max_ratio':ratio,'max_abs_stable_error':diff,'pairs':len(x)})
    return out

def approximation():
    import numpy as np
    from numpy.polynomial.legendre import leggauss
    q,w=leggauss(600); w=w*(1-q*q)**3
    xx=np.concatenate([np.linspace(-5,5,1201),np.array([-1000.,-100.,-40.,-10.,10.,40.,100.,1000.])]); u=np.where(np.abs(xx)<1,(1-xx*xx)**3,0);up=np.where(np.abs(xx)<1,-6*xx*(1-xx*xx)**2,0)
    results=[]
    for y in (.4,.2,.1,.05):
        d=xx[:,None]-q[None,:];p=d*d+y*y;q2=d*d+4*y*y
        V=np.sum((6*y**3/np.pi/(p*q2))*w,axis=1)
        W=np.sum((-12*y**3/np.pi*d*(p+q2)/(p*q2)**2)*w,axis=1)
        err=float(np.max((1+np.abs(xx))**3*np.abs(V-u))+np.max((1+np.abs(xx))**4*np.abs(W-up)))
        results.append({'height':y,'sampled_stronger_C1_error':err})
    require(results[-1]['sampled_stronger_C1_error']<results[0]['sampled_stronger_C1_error'],'weighted paired-height convolution improvement')
    return results

def actual():
    import mpmath as mp
    mp.mp.dps=106; tau=mp.mpf('1e-80'); tol=mp.mpf('1e-95');out=[]
    for N in (3,5,7,9,11):
        M=mp.matrix(N); A=mp.matrix(N); i8=pow(8,-1,N);root=[mp.exp(2j*mp.pi*j/N) for j in range(N)]
        R=lambda x:(1-mp.cos(14*mp.pi*x/N))*(1+mp.cos(2*mp.pi*x/N))
        for x in range(N):
            for y in range(N):M[x,y]=root[(-i8*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
            A[x,x]=mp.cos(14*mp.pi*x/N)+R(x)/10+R(x)*mp.sin(2*mp.pi*x/N)/100-mp.mpf(1)/10
            A[x,(x+1)%N]=mp.mpc(-3,-4)/5*R((x+(N+1)//2)%N)/200
            A[(x+1)%N,x]=mp.conj(A[x,(x+1)%N])
        U=mp.expm(1j*N*tau*A)*M; E=mp.eye(N)
        require(mp.norm(U-M)>tau/100,'actual literal tiny kick not bare')
        c=mp.pi/N; eta=mp.mpf('.7'); t=mp.mpf('.35');phi=mp.exp(-2j*c*t); Qop=(2*E-phi*U-mp.conj(phi)*U.H)/4
        def B(y):
            z=mp.exp(2j*c*mp.mpc(t,y));H=1j*c*(z*E+U)*(z*E-U)**-1
            return (H.H-H)/(2j)
        paired=(2*B(eta)-B(2*eta))/mp.pi
        h=mp.sinh(c*eta);ch=mp.cosh(c*eta); H=h*h;J=4*H*ch*ch
        stable=2*c*h**3*ch/mp.pi*(((3+2*H)*E-2*Qop)*(H*E+Qop)**-1*(J*E+Qop)**-1)
        err=mp.norm(paired-stable);require(err<tol,'actual literal paired positive spectral kernel')
        eig=mp.eighe(paired,eigvals_only=True);lo=min(eig)
        require(lo>0,'paired literal physical kernel strictly positive')
        out.append({'N':N,'error':str(err),'min_eigenvalue':str(lo)})
    return out

def adverse(mode):
    x,y=Q(3),Q(1)
    if mode=='bad-single-height': require(2*y/(x*x+y*y)==6*y**3/((x*x+y*y)*(x*x+4*y*y)),'single height retains bad tail')
    elif mode=='bad-sign': require(2*y/(x*x+y*y)+2*y/(x*x+4*y*y)==6*y**3/((x*x+y*y)*(x*x+4*y*y)),'paired-height requires difference')
    elif mode=='bad-derivative':
        require(-4*y*x/(x*x+y*y)**2==-12*y**3*x*(2*x*x+5*y*y)/((x*x+y*y)*(x*x+4*y*y))**2,'derivative loses paired cancellation')
    else: raise ValueError(mode)

def main():
    a=argparse.ArgumentParser();a.add_argument('--adverse',choices=['bad-single-height','bad-sign','bad-derivative']);args=a.parse_args()
    if args.adverse:adverse(args.adverse);raise RuntimeError('invalid implementation did not fail')
    rng=random.Random(741);r={'paired_algebra':algebra(rng),'kernel':kernel(),'approximation':approximation(),'literal_native':actual()};print(json.dumps(r,sort_keys=True,indent=2))
if __name__=='__main__':main()

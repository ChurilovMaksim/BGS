#!/usr/bin/env python3
import argparse,json,math,random,itertools
from fractions import Fraction as Q
from verify_native_screened_ward_loop import require


def ratio_approximation():
    import numpy as np
    out=[]
    for N,b,t,s in itertools.product((11,41,101,1001),(.2,1.3,4.),(.1,.8,2.4),(-.7,.35)):
        y=np.linspace(-N/2,N/2,12001); c=np.pi/N
        B=c*np.sinh(b/N)/(2*(np.sinh(b/(2*N))**2+np.sin(c*(y-s))**2))
        errs=[]
        for a in (b/20,b/60,b/180):
            den=2*(np.sinh((b-a)/(2*N))**2+np.sin(c*(y-s))**2)
            delta=2*(np.sinh((b+a)/(2*N))**2-np.sinh((b-a)/(2*N))**2)
            q=np.log1p(delta/den); k=int(math.floor(np.pi*t/(2*a)+.5))
            rel=float(np.max(np.abs(k*q-t*B)/B)); require(rel<10*(1+t/b)*a,'integer same-radius Laplace approximation')
            deriv_rel=float(np.max(np.abs(q-2*a/np.pi*B)/B)); require(deriv_rel<10*a*a/b,'native ratio to Poisson derivative uniform')
            errs.append(rel)
        out.append({'N':N,'b':b,'t':t,'s':s,'relative_error_smallest_a':errs[-1]})
    return out

def common_height():
    import numpy as np
    from numpy.polynomial.legendre import leggauss
    q,w=leggauss(1000);q=12*q;w=12*w
    h=[lambda x:.7/((x-.2)**2+.7**2), lambda x: 2.*(x-.3)/((x-.3)**2+1.4**2)**2,
       lambda x:(.4-x)/((.4-x)**2+.9**2)-(-.3-x)/((-.3-x)**2+1.7**2)]
    xx=np.linspace(-15,15,1601);out=[]
    for eta in (.6,.25,.1):
        P=eta/np.pi/((xx[:,None]-q[None,:])**2+eta*eta)
        vals=[]
        for f in h:
            approx=P@(w*f(q));error=float(np.trapezoid(np.abs(approx-f(xx)),xx));vals.append(error)
        out.append({'common_height':eta,'sampled_L1_errors':vals})
    require(sum(out[-1]['sampled_L1_errors'])<sum(out[0]['sampled_L1_errors']),'common fixed-height observation smoothing')
    return out

def finite_stencil(rng):
    cases=0
    for _ in range(1200):
        B0=rng.random()*200;Bs=[B0*rng.random()*3 for j in range(3)];powers=[rng.randrange(0,4) for j in range(3)];degree=sum(powers)
        alpha=.7;ts=[rng.random() for j in range(3)];G=math.exp(-alpha*B0-sum(t*x for t,x in zip(ts,Bs)))
        exact=G*math.prod(x**k for x,k in zip(Bs,powers))
        for delta in (.02,.005,.001):
            if degree==0:approx=G
            else:approx=G*math.prod(((-math.expm1(-delta*x)/delta)**k) for x,k in zip(Bs,powers))
            # elementary 1-e^-s between s-s²/2 and s; telescoping product.
            errbound=delta/2*degree*3*B0*exact+1e-14
            require(abs(exact-approx)<=errbound,'reference-damped fixed forward differences')
            cases+=1
    return cases

def bernstein():
    import numpy as np
    from scipy.special import comb
    z=np.linspace(0,1,1001);B=-np.log(np.clip(z,1e-100,1));F=np.maximum(0,1-B/3)**3
    # target e^B F of z, zero for B≥3; bounded continuous on closed cube.
    G=np.exp(np.minimum(B,3))*F;out=[]
    for n in (16,64,256):
        j=np.arange(n+1);q=j/n;BB=-np.log(np.clip(q,1e-100,1));samples=np.exp(np.minimum(BB,3))*np.maximum(0,1-BB/3)**3
        from scipy.stats import binom
        approx=z*(binom.pmf(j[None,:],n,z[:,None])@samples)
        err=float(np.max(np.abs(approx-F)));out.append({'degree':n,'sup_sampled_error':err})
    require(out[-1]['sup_sampled_error']<out[0]['sup_sampled_error'],'positive exponential polynomial density')
    return out

def actual():
    import mpmath as mp
    mp.mp.dps=106; tau=mp.mpf('1e-80');out=[]
    for N in (3,5,7,9,11):
        M=mp.matrix(N); A=mp.matrix(N);i8=pow(8,-1,N);root=[mp.exp(2j*mp.pi*j/N) for j in range(N)]
        R=lambda x:(1-mp.cos(14*mp.pi*x/N))*(1+mp.cos(2*mp.pi*x/N))
        for x in range(N):
            for y in range(N):M[x,y]=root[(-i8*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
            A[x,x]=mp.cos(14*mp.pi*x/N)+R(x)/10+R(x)*mp.sin(2*mp.pi*x/N)/100-mp.mpf(1)/10
            A[x,(x+1)%N]=mp.mpc(-3,-4)/5*R((x+(N+1)//2)%N)/200;A[(x+1)%N,x]=mp.conj(A[x,(x+1)%N])
        U=mp.expm(1j*N*tau*A)*M; E=mp.eye(N)
        require(mp.norm(U-M)>tau/100,'actual literal tiny kick not bare')
        b0=mp.mpf('1.7'); ts=[mp.mpf('.35'),mp.mpf('.6'),mp.mpf('.21')]; shifts=[mp.mpf('-.2'),mp.mpf('.3'),mp.mpf('1.1')]
        for origin in map(mp.mpf,('.1','.6')):
            P=[]
            for s in shifts:
                phase=mp.exp(-2j*mp.pi*(origin+s/N)); rr=mp.exp(-b0/N)*phase
                B=mp.pi/N*mp.re(sum(((E+rr*U)*(E-rr*U)**-1)[i,i] for i in range(N)));P.append(B)
            target=mp.exp(-sum(t*x for t,x in zip(ts,P)))
            for a0 in map(mp.mpf,('.05','.013','.004')):
                prod=mp.mpf(1)
                for t,s in zip(ts,shifts):
                    k=int(mp.floor(mp.pi*t/(2*a0)+mp.mpf('.5')));phase=mp.exp(-2j*mp.pi*(origin+s/N));An=mp.exp(-(b0+a0)/N);Cn=mp.exp(-(b0-a0)/N)
                    Z=mp.exp(-2*a0)*abs(mp.det(E-Cn*phase*U)/mp.det(E-An*phase*U))**2
                    require(0<Z<=1,'actual positive ratio mark');prod*=Z**k
                err=abs(target-prod);require(err<5*a0,'actual native common-pair Laplace approximation')
                out.append({'N':N,'origin':str(origin),'a':str(a0),'error':str(err)})
    return out

def adverse(mode):
    if mode=='bad-difference': require(Q(3)-2*Q(2)+Q(1)==Q(3)-Q(2)+Q(1),'second difference coefficient')
    elif mode=='bad-probe-coefficient':
        import math
        N=5;b=1.3;a=1e-4;B=math.pi/N*math.sinh(b/N)/(math.cosh(b/N)-1);q=math.log((math.cosh((b+a)/N)-1)/(math.cosh((b-a)/N)-1));require(abs(q/a-B)<1e-3,'must retain 2/pi Poisson coefficient')
    elif mode=='bad-accuracy':
        eps=Q(1,7);W=eps;T=Q(0);M=eps;U=-eps;require(abs(W-U)<=eps,'two independent approximation errors require factor two')
    else: raise ValueError(mode)

def main():
    a=argparse.ArgumentParser();a.add_argument('--adverse',choices=['bad-difference','bad-probe-coefficient','bad-accuracy']);args=a.parse_args()
    if args.adverse:adverse(args.adverse);raise RuntimeError('invalid implementation did not fail')
    rng=random.Random(741);r={'ratio_approx':ratio_approximation(),'common_height':common_height(),'finite_stencils':finite_stencil(rng),'bernstein':bernstein(),'literal_native':actual()};print(json.dumps(r,sort_keys=True,indent=2))
if __name__=='__main__':main()

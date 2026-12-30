#!/usr/bin/env python3
import argparse,json,random
from fractions import Fraction as Q
from verify_native_screened_ward_loop import require


def exact(rng):
    ncases=0
    for _ in range(3000):
        A=Q(rng.randrange(1,30),51);C=A+Q(rng.randrange(1,20),51);N=rng.randrange(1,31);t=Q(rng.randrange(-100,101),100)
        require(0<A<C<1,'radius setup')
        actual=(A/C)*(1+C*C-2*C*t)/(1+A*A-2*A*t)
        h=(C+1/C-2*t)/(A+1/A-2*t)
        require(actual==h and 0<h<=1,'exact normalized positive radius factor')
        x=A*A;T=C/A
        matched=1+x*(1-T)**2/((1-x)*(1-x*T*T))*(1-(x*T*T)**N)
        reference=1+(A-C)**2/((1-A*A)*(1-C*C))*(1-C**(2*N))
        require(matched==reference,'exact projected matched finite Haar expression')
        ncases+=1
    return ncases

def kernels():
    import numpy as np
    out=[]
    for a,b in ((.1,.2),(.5,1.3),(1.2,1.4),(2.,5.)):
        errs=[]
        for N in (11,41,101,1001,10001):
            c=np.pi/N
            x=np.linspace(-N/2,N/2,12001);den=2*(np.sinh((b-a)/(2*N))**2+np.sin(c*x)**2)
            delta=2*(np.sinh((b+a)/(2*N))**2-np.sinh((b-a)/(2*N))**2)
            q=np.log1p(delta/den);ratio=float(np.max(q*(1+x*x)));require(ratio<100*(1+b*b+a*a)/(b-a)**2,'uniform positive ratio tail')
            xx=np.linspace(-2,2,1001);den2=2*(np.sinh((b-a)/(2*N))**2+np.sin(c*xx)**2);qn=np.log1p(delta/den2)
            line=np.log1p(4*a*b/((b-a)**2+4*np.pi*np.pi*xx**2));err=float(np.max(np.abs(qn-line)));errs.append(err)
            require(np.min(q)>=0,'positive bounded mark')
            out.append({'a':a,'b':b,'N':N,'weighted_tail_max':ratio,'compact_error':err})
        require(errs[-1]<errs[0] and errs[-1]<1e-6,'positive ratio compact limit')
    return out

def actual():
    import mpmath as mp
    mp.mp.dps=106; tau=mp.mpf('1e-80');tol=mp.mpf('1e-95');out=[]
    for N in (3,5,7,9,11):
        M=mp.matrix(N); A0=mp.matrix(N); i8=pow(8,-1,N);root=[mp.exp(2j*mp.pi*j/N) for j in range(N)]
        R=lambda x:(1-mp.cos(14*mp.pi*x/N))*(1+mp.cos(2*mp.pi*x/N))
        for x in range(N):
            for y in range(N):M[x,y]=root[(-i8*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
            A0[x,x]=mp.cos(14*mp.pi*x/N)+R(x)/10+R(x)*mp.sin(2*mp.pi*x/N)/100-mp.mpf(1)/10
            A0[x,(x+1)%N]=mp.mpc(-3,-4)/5*R((x+(N+1)//2)%N)/200
            A0[(x+1)%N,x]=mp.conj(A0[x,(x+1)%N])
        U=mp.expm(1j*N*tau*A0)*M; E=mp.eye(N)
        require(mp.norm(U-M)>tau/100,'actual literal tiny kick not bare')
        for aa,bb in ((mp.mpf('.4'),mp.mpf('.9')),(mp.mpf('1'),mp.mpf('1.01'))):
            A=mp.exp(-(bb+aa)/N);C=mp.exp(-(bb-aa)/N);phase=mp.exp(mp.mpc(0,'.37'));Z=mp.exp(-2*aa)*abs(mp.det(E-C*phase*U)/mp.det(E-A*phase*U))**2
            H=phase*U+mp.conj(phase)*U.H;Qnum=(C+1/C)*E-H;Qden=(A+1/A)*E-H
            bounded=mp.det(Qnum)/mp.det(Qden);err=abs(Z-bounded)
            require(err<tol and 0<mp.re(bounded)<=1,'actual literal bounded positive ratio via Hermitian determinant')
            out.append({'N':N,'a':str(aa),'b':str(bb),'error':str(err)})
    return out

def adverse(mode):
    A=Q(1,4);C=Q(2,3);t=Q(2,5)
    if mode=='bad-normalization':require((1+C*C-2*C*t)/(1+A*A-2*A*t)==(C+1/C-2*t)/(A+1/A-2*t),'missing e^-2a normalization')
    elif mode=='bad-reflection':
        N=3;correct=1+(A-C)**2/((1-A*A)*(1-C*C))*(1-C**(2*N));wrong=1+(A-C)**2/((1-A*A)*(1-C*C));require(correct==wrong,'missing triangular reflection')
    else: raise ValueError(mode)

def main():
    a=argparse.ArgumentParser();a.add_argument('--adverse',choices=['bad-normalization','bad-reflection']);args=a.parse_args()
    if args.adverse:adverse(args.adverse);raise RuntimeError('invalid implementation did not fail')
    rng=random.Random(741);r={'exact_ratio':exact(rng),'kernels':kernels(),'literal_native':actual()};print(json.dumps(r,sort_keys=True,indent=2))
if __name__=='__main__':main()

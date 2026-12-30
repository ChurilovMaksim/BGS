#!/usr/bin/env python3
import argparse, itertools, json, math, random
from fractions import Fraction as Q
from verify_native_screened_ward_loop import G, I, z, cot, require


def exact_scalar(rng):
    ncases=0
    for _ in range(500):
        n=rng.randrange(2,12); xs=[z(Q(rng.randrange(-7,8),9)) for j in range(n)]
        w=G(Q(rng.randrange(1,5),11),Q(rng.randrange(1,7),11)); norm=(w*w.conj()).r; C=(1+norm)/(1-norm)
        rr=[cot(w,x) for x in xs]; aa=[r.r for r in rr]; u=[-r.i for r in rr]; v=[2*a*b for a,b in zip(aa,u)]
        ap=[2*C*b-2*b*b for b in u]; vp=[2*a1*b+2*a*v1 for a1,b,a,v1 in zip(ap,u,aa,v)]
        B=sum(u); A=sum(aa); V=sum(v); By=sum(ap); Q2=sum(b*b for b in u);Q3=sum(b**3 for b in u);Q4=sum(b**4 for b in u)
        Au=sum(v); Av=sum(vp)
        for i,j in itertools.combinations(range(n),2):
            if xs[i]==xs[j]:au=v[i];av=vp[i]
            else:
                clk=cot(xs[i],xs[j]);au=(clk*(u[i]-u[j])).r;av=(clk*(v[i]-v[j])).r
            Au+=2*au;Av+=2*av
        require(Au==2*A*B and Av==2*By*B+2*A*V,'positive loop and derivative')
        actual=V*Au-B*Av+sum(a*b-c*d for a,b,c,d in zip(u,vp,v,v))
        Q3y=6*C*Q3-6*Q4;Q2t=-2*sum(b*v1 for b,v1 in zip(u,v))
        formula=Q(2,3)*(Q3y-3*B*B*By)
        require(actual==formula,'unmarked scalar positive derivative')
        # g(B)=B^2, so the exact first mark derivative is 2B.
        mark=sum(2*B*v1*(V*b-B*v1) for b,v1 in zip(u,v))
        mark_formula=2*B*((-V)*Q2t/2-B*(4*C*Q3-4*Q2+Q(2,3)*Q3y))
        require(mark==mark_formula,'marked scalar positive derivative')
        ncases+=1
    return ncases

def center(rng):
    ncases=0
    for _ in range(700):
        n=rng.randrange(1,15); fs=[Q(rng.randrange(-7,8),11) for i in range(n-1)];fs+=[-sum(fs)]
        hs=[Q(rng.randrange(-15,16),17) for i in range(n)]
        raw=sum(fs[i]*hs[j]+fs[j]*hs[i] for i,j in itertools.combinations(range(n),2))
        require(raw==-sum(a*b for a,b in zip(fs,hs)),'screened center correction sign')
        ncases+=1
    return ncases

def numerical_kernel():
    import numpy as np
    rng=np.random.default_rng(1168); out=[]
    for N in (5,11,101,1001):
        c=np.pi/N
        dist=lambda x:np.abs((x+N/2)%N-N/2)
        for t,y in ((0,.2),(1,1),(-1.3,2.1),(2.2,.3)):
            def f(x):
                d=2*(np.sinh(c*y)**2+np.sin(c*(x-t))**2)
                return c*np.sinh(2*c*y)/d
            def fp(x):
                d=2*(np.sinh(c*y)**2+np.sin(c*(x-t))**2)
                return -2*c*c*np.sinh(2*c*y)*np.sin(2*c*(x-t))/(d*d)
            def reg(x):return -c*np.sin(2*c*x)/(2*(np.sinh(c)**2+np.sin(c*x)**2))
            testx=np.linspace(-N/2,N/2,8001,endpoint=True)
            norm=float(np.max((1+dist(testx))**2*np.abs(f(testx)))+np.max((1+dist(testx))**3*np.abs(fp(testx))))
            x=rng.uniform(-N/2,N/2,5000);w=rng.uniform(-N/2,N/2,5000)
            # Exact coincident labels, very close nearby pairs, seam-near pairs and far separated pairs.
            x=np.concatenate([x,x[:100],np.full(100,N/2),np.zeros(100)])
            w=np.concatenate([w,x[:100],-N/2+np.linspace(.001,.2,100),np.linspace(N/5,N/2,100)])
            d=(x-w+N/2)%N-N/2
            core=np.empty_like(d); mask=np.abs(d)>1e-12
            core[mask]=c/np.tan(c*d[mask])*(f(x[mask])-f(w[mask]));core[~mask]=fp(x[~mask])
            J=core-f(x)*reg(w)-f(w)*reg(x)
            ratio=float(np.max(np.abs(J)*(1+dist(x))**1.5*(1+dist(w))**1.5/norm))
            require(ratio<40,'weighted corrected pair kernel sampled bound')
            out.append({'N':N,'t':t,'height':y,'normalized_max':ratio,'pairs':len(x)})
    return out

def approximation():
    import numpy as np
    from numpy.polynomial.legendre import leggauss
    q,w=leggauss(450); w=w*(1-q*q)**3
    xx=np.concatenate([np.linspace(-5,5,1201),np.array([-100.,-40.,-10.,10.,40.,100.])])
    u=np.where(np.abs(xx)<1,(1-xx*xx)**3,0);up=np.where(np.abs(xx)<1,-6*xx*(1-xx*xx)**2,0)
    results=[]
    for y in (.4,.2,.1,.05):
        d=xx[:,None]-q[None,:]
        V=np.sum((y/np.pi/(d*d+y*y))*w,axis=1)
        W=np.sum((-2*y/np.pi*d/(d*d+y*y)**2)*w,axis=1)
        err=float(np.max((1+np.abs(xx))**2*np.abs(V-u))+np.max((1+np.abs(xx))**3*np.abs(W-up)))
        results.append({'height':y,'sampled_weighted_C1_error':err})
    require(results[-1]['sampled_weighted_C1_error']<results[0]['sampled_weighted_C1_error'],'weighted positive Poisson convolution improvement')
    return results

def physical():
    import mpmath as mp
    mp.mp.dps=106; tau=mp.mpf('1e-80'); tol=mp.mpf('1e-95'); out=[]
    def tr(M):return sum(M[i,i] for i in range(M.rows))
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
        c=mp.pi/N
        for y in (mp.mpf('.7'),mp.mpf('1.3')):
            w=mp.mpc('.35',y);zz=mp.exp(2j*c*w); C=mp.coth(2*c*y)
            Qr=1j*c*(zz*E+U)*(zz*E-U)**-1
            Bop=(Qr.H-Qr)/(2j);Aop=(Qr+Qr.H)/2
            Vop=2*Aop*Bop; Apop=2*c*C*Bop-2*Bop**2; Vpop=2*Apop*Bop+2*Aop*Vop
            B=tr(Bop);Amean=tr(Aop);V=tr(Vop);By=tr(Apop)
            Q2=tr(Bop**2); Q3=tr(Bop**3); Q4=tr(Bop**4); Q3y=6*c*C*Q3-6*Q4; Q2t=-2*tr(Bop*Vop)
            direct=V*(2*Amean*B)-B*(2*By*B+2*Amean*V)+tr(Bop*Vpop-Vop**2)
            formula=mp.mpf(2)/3*(Q3y-3*B*B*By)
            mark=tr(2*B*Vop*(V*Bop-B*Vop))
            markfull=2*B*((-V)*Q2t/2-B*(4*c*C*Q3-4*c*c*Q2+mp.mpf(2)/3*Q3y))
            err=max(abs(direct-formula),abs(mark-markfull));require(err<tol,'actual literal positive marked residual formula')
            out.append({'N':N,'height':str(y),'error':str(err)})
    return out

def adverse(mode):
    if mode=='bad-correction':
        f=[Q(1),Q(-1)]; h=[Q(2),Q(3)];require(sum(f[i]*h[j]+f[j]*h[i] for i,j in itertools.combinations(range(2),2))==sum(a*b for a,b in zip(f,h)),'center correction sign')
    elif mode=='bad-cr':
        B=Q(2);By=Q(3);require(2*B*B*By==-2*B*B*By,'Cauchy-Riemann height sign')
    elif mode=='missing-q3-height':
        B=Q(2);Q3y=Q(1);By=Q(5);require(-2*B*B*By==Q(2,3)*(Q3y-3*B*B*By),'individual cube derivative')
    else: raise ValueError(mode)

def main():
    a=argparse.ArgumentParser();a.add_argument('--adverse',choices=['bad-correction','bad-cr','missing-q3-height']);args=a.parse_args()
    if args.adverse:adverse(args.adverse);raise RuntimeError('invalid implementation did not fail')
    rng=random.Random(277); r={'exact_scalar':exact_scalar(rng),'center':center(rng),'kernel':numerical_kernel(),'approximation':approximation(),'literal_native':physical()};print(json.dumps(r,sort_keys=True,indent=2))
if __name__=='__main__':main()

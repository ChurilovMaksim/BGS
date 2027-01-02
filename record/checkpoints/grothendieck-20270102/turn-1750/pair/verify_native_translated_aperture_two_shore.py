import json, math
import numpy as np
rng=np.random.default_rng(42)
def check(b):
    if not b: raise RuntimeError('failed')
max_center=0.; max_fejer=0.; max_poisson=0.; max_error_ratio=0.; cases=0
for n in (3,5,7,9):
    coords=[(i,j) for i in range(n) for j in range(n)]; idx={x:i for i,x in enumerate(coords)}
    seed=np.exp(-np.pi*np.minimum(np.arange(n),n-np.arange(n))**2/n).astype(complex); seed/=np.linalg.norm(seed)
    G=np.array([np.roll(seed,i)*np.exp(2j*np.pi*j*np.arange(n)/n) for i,j in coords]); Q=np.einsum('zi,zj->zij',G,G.conj())
    check(np.linalg.norm(Q.sum(0)/n-np.eye(n))<1e-10)
    for _ in range(4):
        W,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))); th=rng.uniform(-np.pi,np.pi,n); U=(W*np.exp(1j*th))@W.conj().T
        g=rng.uniform(0,1,size=n*n); g[rng.random(n*n)<.5]=0; a=g.mean(); Cs=np.array([np.einsum('z,zij->ij',[g[idx[((z[0]-c[0])%n,(z[1]-c[1])%n)]] for z in coords],Q)/n for c in coords]); As=Cs-a*np.eye(n); v=np.mean([np.trace(A@A).real/n for A in As]); check(np.linalg.norm(As.mean(0))<1e-10)
        k=np.array([np.mean([g[idx[((y[0]+d[0])%n,(y[1]+d[1])%n)]]*g[idx[y]] for y in coords]) for d in coords]); check(abs(k.sum()-n*n*a*a)<1e-10)
        for m in (1,3,7):
            Um=np.linalg.matrix_power(U,m); lhs=np.mean([np.trace(C@Um.conj().T@C@Um).real/n for C in Cs]); rhs=0
            for d,weight in zip(coords,k):
                rhs+=weight*sum(abs(np.vdot(G[idx[((y[0]+d[0])%n,(y[1]+d[1])%n)]],Um@G[idx[y]]))**2 for y in coords)/n**3
            max_center=max(max_center,abs(lhs-rhs)); check(abs(lhs-rhs)<1e-10)
        Aev=np.array([W.conj().T@A@W for A in As]); mass=np.mean(abs(Aev)**2,axis=0)/n; gap=th[:,None]-th[None,:]; check(abs(mass.sum()-v)<1e-10)
        omega=rng.uniform(-np.pi,np.pi); T=5; r=np.array([np.sum(mass*np.exp(1j*m*gap)) for m in range(1,T)])
        f=np.abs(sum(np.exp(1j*m*(gap-omega)) for m in range(T))/T)**2
        actual=np.sum(mass*f); expected=v/T+2*np.real(np.sum((T-np.arange(1,T))*r*np.exp(-1j*np.arange(1,T)*omega)))/T**2; max_fejer=max(max_fejer,abs(actual-expected)); check(abs(actual-expected)<1e-10)
        ss,tt=.7,1.3; s1=np.exp(-ss/n); t1=np.exp(-tt/n)
        P=lambda p,x:(1-p*p)/(1+p*p-2*p*np.cos(x))
        formula=np.sum(mass*P(s1*t1,gap-omega))/n
        phases=np.arange(4096)*2*np.pi/4096; integral=0; err=0
        D1=np.diag(rng.normal(size=n));D1/=n*np.linalg.norm(D1,2)
        D2=np.diag(rng.normal(size=n));D2/=n*np.linalg.norm(D2,2)
        h1=P(s1,th[None,:]-phases[:,None])/n;h2=P(t1,th[None,:]-phases[:,None]+omega)/n
        kernel=n*mass
        true=np.einsum('pi,ij,pj->p',h1,kernel,h2)
        mod=np.einsum('pi,ij,pj->p',h1+np.diag(D1),kernel,h2+np.diag(D2))
        integral=true.mean();err=np.mean(abs(mod-true))
        max_poisson=max(max_poisson,abs(integral-formula)); check(abs(integral-formula)<1e-9); check(err<=3*v/n+1e-11); max_error_ratio=max(max_error_ratio,err/max(v/n,1e-15)); cases+=1
print(json.dumps(dict(cases=cases,center_identities=cases*3,max_center_error=max_center,max_fejer_error=max_fejer,max_poisson_error=max_poisson,max_root_error_over_v_div_N=max_error_ratio),sort_keys=True,indent=2))

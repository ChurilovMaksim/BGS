if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Independent finite constructions for the actual stationary colored filter, SU logarithms and bounded doublets."""
import numpy as np,itertools as it,math,json
from collections import Counter
cc=Counter();mx={};rng=np.random.default_rng(41312267)
def ck(v,k):
    if not bool(v):raise RuntimeError(k)
    cc[k]+=1
def same(x,y,k,tol=4e-9):
    u=np.max(abs(np.asarray(x)-np.asarray(y)));mx[k]=max(mx.get(k,0.),float(u));ck(u<=tol*(1+np.max(abs(np.asarray(y)))),k)
def hu(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/abs(np.diag(r)))
def adj(q):return q.conj().T
def expi(s,x):
    l,q=np.linalg.eigh(x);return (q*np.exp(1j*s*l)[None,:])@adj(q)
def pts(n):
    X=list(it.product(range(n),repeat=2));j=np.arange(n);v=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-5,6));v/=np.linalg.norm(v)
    g=np.array([np.roll(v,a)*np.exp(2j*np.pi*b*j/n) for a,b in X]);E=np.array([np.outer(x,x.conj()) for x in g])/n
    F=np.array([[np.exp(2j*np.pi*(a*d-b*c)/n) for a,b in X] for c,d in X])/n
    cs=(j+n//2)%n-n//2;u=sum(np.exp(-np.pi*.5*(cs+n*m)**2/n) for m in range(-5,6));t=n*np.outer(u,u).ravel();t[0]=0
    C=(adj(F)@(t[:,None]*F)).real;l,q=np.linalg.eigh(C)
    return np.einsum('xy,yij->xij',(q*np.sqrt(np.maximum(l,0))[None,:]).T,E)
def prep(n,widths):
    Q=hu(n);E=pts(n);th=np.array(widths);U=(Q*np.exp(1j*th)[None,:])@adj(Q)
    ell=.4;I=np.eye(n);df=np.angle(np.exp(1j*th[:,None])*np.exp(-1j*th[None,:]));M=np.maximum(0,1-abs(df)/ell)
    # Independent finite symmetric Fourier sum; tail controlled by 2 sum j^-2.
    j=np.arange(-900,901);p=ell/(2*np.pi)*np.sinc(j*ell/(2*np.pi))**2;red=np.einsum('j,jkl->kl',p,np.exp(1j*j[:,None,None]*df[None,:,:]))
    ck(max(abs(red-M).ravel())<=4/(np.pi*ell*900),'convex-physical-infinite-time-filter-tail')
    fi=adj(Q)@E@Q;fe=M*fi
    same(fe[:,M==0],np.zeros_like(fe[:,M==0]),'exact-time-filter-decouples-all-offcomponent-entries')
    # Find actual graph components independently by graph closure.
    todo=set(range(n));bl=[]
    while todo:
        b={min(todo)};todo-=b
        while True:
            add={j for j in todo if any(abs(df[i,j])<ell for i in b)}
            if not add:break
            b|=add;todo-=add
        bl.append(np.array(sorted(b)))
    for r in bl:
        if len(r)<2:continue
        sigma=lambda a:a-np.trace(a,axis1=-1,axis2=-2)[:,None,None]*np.eye(len(r))/len(r)
        g0=sigma(fi[:,r][:,:,r]);g1=sigma(fe[:,r][:,:,r])
        if max(abs(df[r][:,r]).ravel())<=ell/2:
            ck(np.sum(abs(g1)**2)+1e-10>=np.sum(abs(g0)**2)/4,'noncentral-all-shared-fields-survive-within-microblock')
    for _ in range(90):
        z=rng.normal(size=n*n);H=np.einsum('a,aij->ij',z,fe);s=.15
        actual=expi(s,H)@np.diag(np.exp(1j*th));ax=Q@actual@adj(Q)
        eigout=np.linalg.eigvals(ax)
        new=[]
        for B in bl:
            A=H[B][:,B];a0=A-np.trace(A)*np.eye(len(B))/len(B)
            bb=np.diag(th[B]-np.mean(th[B]))
            if max(abs(df[B][:,B]).ravel())<=ell/2 and len(B)>=2:
                pblock=expi(s,a0)@expi(1,bb);test=np.angle(np.linalg.eigvals(pblock));delta=max(test)-min(test)
                same(sum(test),0.,'zero-sum-principal-eigenphase-lifts')
                ck(np.linalg.norm(s*a0+bb)<=np.pi/2*np.linalg.norm(expi(s,a0)-expi(-1,bb))+1e-10,'noncommuting-matrix-log-inverse-in-HS')
                ck(np.linalg.norm(s*a0+bb)<=np.pi/2*math.sqrt(len(B))*delta+1e-10,'actual-output-arc-controls-affine-centered-block')
            psub=expi(s,A)@np.diag(np.exp(1j*th[B]));new.extend(np.linalg.eigvals(psub))
        from scipy.optimize import linear_sum_assignment
        w=abs(np.array(new)[:,None]-eigout[None,:]);ix=linear_sum_assignment(w);same(w[ix],np.zeros(n),'all-full-physical-unprojected-filtered-eigenphases')
        # Optional bounded different ensemble, no cross-block collision possible.
        hc=np.zeros_like(H);radius=.12/n;active=[]
        for B in bl:
            if len(B)==2 and max(abs(df[B][:,B]).ravel())<=ell/2:
                g=fe[:,B][:,:,B];g-=np.trace(g,axis1=-1,axis2=-2)[:,None,None]*np.eye(2)/2
                y=np.einsum('a,aij->ij',z,g)/np.linalg.norm(g);b=y/(1+np.linalg.norm(y))
                hc[np.ix_(B,B)]=b;active.append(B)
        for B,BB in it.combinations(bl,2):
            vB=expi(radius,hc[B][:,B])@np.diag(np.exp(1j*th[B]));vC=expi(radius,hc[BB][:,BB])@np.diag(np.exp(1j*th[BB]))
            mins=min(abs(np.angle(np.linalg.eigvals(vB)[:,None]/np.linalg.eigvals(vC)[None,:])).ravel())
            ck(mins+1e-9>=ell-2*radius,'bounded-designed-ensemble-no-new-cross-component-gaps')
    for t in [0.,.03,.7,1.3,3.,8.]:
        for x in [-4.,-1.,-.01,0.,.6,2.,4.]:
            g=lambda x:x/(1+math.sqrt(x*x+t*t))
            der=(g(x+1e-6)-g(x-1e-6))/2e-6
            ck(der+3e-6>=(1+np.hypot(x,t))**(-2),'radial-no-atom-lower-slope-even-at-zero')
    # Wrong scalar-only law leaves the near doublet exactly unchanged.
    for B in bl:
        if len(B)!=2:continue
        t0=th[B];tau=.4;dc=abs(np.angle(np.exp(1j*(t0[0]-t0[1]))));dc2=abs(np.angle(np.exp(1j*(t0[0]+tau))/np.exp(1j*(t0[1]+tau))))
        same(dc,dc2,'wrong-only-block-scalar-shifts-cannot-regularize')
prep(5,[.01,.07,1.4,1.5,2.4])
prep(7,[.01,.07,.12,1.,1.02,2.,2.8])
prep(9,[.01,.07,.62,1.1,1.3,1.9,1.91,2.6,2.8])
print(json.dumps({'status':'PASS','construction':'joint colored physical Gaussian directions, direct covariance filter, full matrix eigenspectra, bounded and unbounded ensembles','total':sum(cc.values()),'checks':dict(cc),'max_errors':mx},sort_keys=True,indent=2))

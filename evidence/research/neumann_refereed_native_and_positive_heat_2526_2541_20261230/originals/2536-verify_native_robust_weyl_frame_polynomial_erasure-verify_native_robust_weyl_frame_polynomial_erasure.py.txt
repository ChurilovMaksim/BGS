#!/usr/bin/env python3
"""Finite Weyl erasures, translated union, mixed shifts, and elementary entropy bookkeeping."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np,itertools,math,json
from scipy.linalg import expm
def need(b,s):
    if not b:raise ArithmeticError(s)
def H(p):
    p=np.asarray(p);p=p[p>0];return -float(p@np.log(p))
def B2(e):
    if e<=1e-14 or e>=1-1e-14:return 0.
    return -e*math.log(e)-(1-e)*math.log(1-e)
def weyl(n,u,v):
    j=np.arange(n);M=np.zeros((n,n),complex);M[j,(j+v)%n]=np.exp(2j*np.pi*u*(j+v/2)/n);return M
def sample(r,n):
    x=r.normal(size=n)+1j*r.normal(size=n);return x/np.linalg.norm(x)
def nu(x,y):
    n=len(x);# diagonal gauge factors do not affect squared amplitudes
    ix=np.arange(n)[:,None];v=np.arange(n)[None,:];cs=np.conj(x)[:,None]*y[(ix+v)%n]
    return np.abs(np.fft.ifft(cs,axis=0))**2*n
def conv(x,y):return np.fft.ifft2(np.fft.fft2(x)*np.fft.fft2(y)).real
def refl(x):return np.roll(np.roll(x[::-1,::-1],1,axis=0),1,axis=1)
def mask(n,centers,R):
    j=np.arange(n);v=np.minimum(j,n-j);a=np.hypot(v[:,None],v[None,:])<=R
    return np.logical_or.reduce([np.roll(a,z,axis=(0,1)) for z in centers])
def trajectory_entropy(n=31,q=4):
    # Every item is a true positive discrete probability; exact soft letters and
    # prediction bookkeeping on a modular hyperbolic cat. The finite run does not
    # presume the asymptotic native entropy lower rate.
    r=np.random.default_rng(1263);U,V=np.indices((n,n));P=np.zeros((n,n));
    for _ in range(3):P+=nu(sample(r,n),sample(r,n))/3
    coords=np.stack([U.ravel(),V.ravel()],axis=1);idx=P.ravel();centers=r.integers(0,n,(11,2));d=np.abs(coords[:,None,:]-centers[None,:,:]);d=np.minimum(d,n-d);ds=np.linalg.norm(d,axis=2);near=ds.argmin(1);covered=ds.min(1)<=1.3;J=np.where(covered,near,len(centers));states=coords.copy();cent=centers.copy();cindex=np.append(np.arange(len(centers)),0)
    T=np.array([[3,2],[4,3]]);K=4;words=[np.ones(len(idx))];errors=[];targs=[]
    for j in range(q):
        bit=((states[:,0]>=n/2).astype(int)+2*(states[:,1]>=n/2)).astype(int)
        cb=(cent[:,0]>=n/2).astype(int)+2*(cent[:,1]>=n/2).astype(int)
        noisy=((states[:,0]%7==0)|(states[:,1]%7==0));probs=np.stack([np.where(noisy,.17,(bit==k).astype(float)) for k in range(K)],axis=1);probs[np.arange(len(bit)),bit]+=np.where(noisy,.32,0);need(np.max(abs(probs.sum(1)-1))<2e-15,'soft partition')
        pred=cb[cindex[J]];errors.append(float(idx@(1-probs[np.arange(len(bit)),pred])))
        words=[v*probs[:,k] for v in words for k in range(K)];states=states@T.T%n;cent=cent@T.T%n
    law=np.array([v@idx for v in words]);px=np.bincount(J,weights=idx,minlength=len(centers)+1);ent=H(law);eb=np.mean(errors);up=H(px)+q*(B2(eb)+eb*math.log(K-1));need(ent<=up+1e-10,'joint entropy Fano on actual soft distribution')
    # Boundary occupancy per grid, averaged not necessarily uniform in each date.
    shifts=13;w=np.linspace(0,1,4099);h0=.25;tot=np.zeros((len(w),),int)
    for s in range(shifts):
        dd=np.mod(w-s*h0/shifts,h0);tot+=np.minimum(dd,h0-dd)<h0/(3*shifts)
    need(max(tot)<=1,'disjoint finite translated enlarged strips')
    return dict(word_entropy=ent,fano_bound=up,hard_miss=float(1-idx[covered].sum()),mean_prediction_error=float(eb),width_grid=shifts)
def main():
    rng=np.random.default_rng(52397);cc=dict(convolutions=0,misidentified_raw=0,amplitude=0,union_max=0,mixed=0,arbitrary_probe=0,moving=0,word_povm=0,wrong_factorized_time=0,finite_frame=0,quasi=0)
    er=dict(conv=0.,direct_weyl=0.,tz=0.);reports=[]
    for n in (5,9,13,17,31,41):
        j=np.arange(n);g=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-5,6));g/=np.linalg.norm(g);k=nu(g,g);Q,R=np.indices((n,n))
        W=np.array([weyl(n,u,v) for u,v in itertools.product(range(n),repeat=2)]) if n<=17 else None
        for it in range(6):
            x=sample(rng,n) if it else g;y=sample(rng,n) if it%3 else np.roll(g,2)
            a=nu(x,y);mx=nu(x,g);my=nu(y,g);lhs=conv(a,k);rhs=conv(mx,refl(my));err=np.max(abs(lhs-rhs));er['conv']=max(er['conv'],float(err));need(err<2e-13,'true finite smoothed ambiguity identity');cc['convolutions']+=1
            cc['misidentified_raw']+=int(np.max(abs(a-rhs))>1e-4);cc['arbitrary_probe']+=1
            if W is not None:
                exact=np.abs(np.array([np.vdot(x,w@y) for w in W]))**2/n;err=np.max(abs(exact-a.ravel()));er['direct_weyl']=max(er['direct_weyl'],float(err));need(err<2e-13,'ordinary native Weyl chart');cc['amplitude']+=n*n
            centers=[tuple(rng.integers(0,n,2)) for _ in range(2+it%2)];r=.8+it%3;D=2.1;S=mask(n,centers,r);S2=mask(n,centers,r+D);event=max(0.,1-float(k[~mask(n,[(0,0)],D)].sum()))
            masses=conv(mx,refl(S2.astype(float)));need(event*float(a[S].sum())<=masses.max()+2e-13,'adversarial translated maximal positive smoothing');cc['union_max']+=1
        # Same actual orbit, moving probes and ball centers; maximize each translation
        # before pooling the union, with no false product of two time-averages.
        U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];x=sample(rng,n);Y=[];A=[];H0=[];Ypsi=[];allsets=[];ev=k[mask(n,[(0,0)],.8)].sum()
        for jj in range(6):
            x=U@x;y=g if jj%2 else sample(rng,n);A.append(nu(x,y));Y.append(nu(x,g));Ypsi.append(nu(y,g))
            cen=[tuple(rng.integers(0,n,2))];S=mask(n,cen,.7);S2=mask(n,cen,1.5);H0.append(float(A[-1][S].sum()))
            scores=conv(Y[-1],refl(S2.astype(float)));shift=np.unravel_index(scores.argmax(),scores.shape);z=np.roll(S2,shift,(0,1));need(abs(Y[-1][z].sum()-scores.max())<2e-12,'maximizing translation orientation');allsets.append(z)
        un=np.logical_or.reduce(allsets);avg=np.mean(Y,axis=0);need(ev*np.mean(H0)<=avg[un].sum()+1e-12,'one pooled union of all independently shifted moving libraries');cc['moving']+=1
        late=np.mean([conv(z,refl(y)) for z,y in zip(Y,Ypsi)],axis=0);false=conv(avg,refl(np.mean(Ypsi,axis=0)));cc['wrong_factorized_time']+=int(np.max(abs(late-false))>1e-8)
        sigma_list=[sample(rng,n) for _ in range(3)];weights=(.2,.31,.49);y=sample(rng,n)
        mixed=sum(w*nu(x,y) for w,x in zip(weights,sigma_list));mixmu=sum(w*nu(x,g) for w,x in zip(weights,sigma_list));need(np.max(abs(conv(mixed,k)-conv(mixmu,refl(nu(y,g)))))<1e-12,'mixed convolution, no commutation assumed');cc['mixed']+=1
        if W is not None:
            sigma=sum(w*np.outer(x,x.conj()) for w,x in zip(weights,sigma_list));tw=sum(w.conj().T@sigma@w for w in W)/n;need(np.linalg.norm(tw-np.eye(n))<2e-12,'full Weyl frame in mixed normalization');cc['finite_frame']+=1
    # Simultaneous shift of an entire sequential POVM: bound must not multiply
    # trace-distance by the number of outcomes, even for long words.
    for n in (3,5,7):
        U=expm(1j*np.diag(np.linspace(-.11,.12,n)));g=sample(rng,n);st=.6*np.diag(np.ones(n))/n+.4*np.outer(g,g.conj())
        V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];d=np.linspace(.03,.93,n);P=[(V*np.sqrt(d))@V.conj().T,(V*np.sqrt(1-d))@V.conj().T]
        one=np.linalg.norm(U@st@U.conj().T-st,ord='nuc')
        for q in (2,4,6):
            ops=[np.eye(n)]
            for j in range(q):
                v=np.linalg.matrix_power(U,j);Ps=[v.conj().T@p@v for p in P];ops=[p@a for a in ops for p in Ps]
            E=np.array([o.conj().T@o for o in ops]);need(np.linalg.norm(E.sum(0)-np.eye(n))<2e-12,'exact sequential POVM')
            p=np.einsum('iab,ba->i',E,st).real
            for t in (-3,-1,1,4):
                v=np.linalg.matrix_power(U,t);ss=v@st@v.conj().T;pp=np.einsum('iab,ba->i',E,ss).real;tv=.5*abs(p-pp).sum()
                need(tv<=.5*np.linalg.norm(ss-st,ord='nuc')+2e-12 and tv<=.5*abs(t)*one+2e-12,'joint outcome common shift contraction')
                e=min(tv,1.);need(abs(H(p)-H(pp))<=B2(e)+e*q*math.log(2)+2e-12,'mixed entropy continuity without outcome count penalty')
                cc['word_povm']+=1;cc['quasi']+=1
    need(cc['misidentified_raw']>30 and cc['wrong_factorized_time']>=5,'wrong raw and time-product controls')
    return dict(status='PASS',scope='Exact discrete finite Gabor identity and mixed shifts, actual word probability Fano algebra; finite results do not prove the inherited true entropy of TRACE1109.',counts=cc,max_errors=er,finite_fano=trajectory_entropy())
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))

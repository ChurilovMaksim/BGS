"""Finite tests of the exact matrix-space mechanisms of the all-Jordan obstruction; plain NumPy."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, itertools, json
from numpy.linalg import norm,eigvalsh,eigh,svd
rng=np.random.default_rng(411002)
def herm(d):
    z=[]
    for i in range(d):
        h=np.zeros((d,d),complex);h[i,i]=1;z.append(h)
        for j in range(i):
            h=np.zeros((d,d),complex);h[i,j]=h[j,i]=1/np.sqrt(2);z.append(h)
            h=np.zeros((d,d),complex);h[i,j]=1j/np.sqrt(2);h[j,i]=-1j/np.sqrt(2);z.append(h)
    return np.array(z)
def pin(b,x):
    return np.einsum('aij,a->ij',b, np.einsum('aij,ij->a',b.conj(),x))
def blockdiag(X,Y):
    n,m=X.shape[0],Y.shape[0];z=np.zeros((n+m,n+m),complex);z[:n,:n]=X;z[n:,n:]=Y;return z
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q*(np.diag(r)/np.abs(np.diag(r)))
def jord(d,quat):
    b=herm(d)
    if quat:
        assert d%2==0;k=d//2;o=np.block([[np.zeros((k,k)),np.eye(k)],[-np.eye(k),np.zeros((k,k))]]);t=o@b.transpose(0,2,1)@o.T
    else:t=b.transpose(0,2,1)
    w,v=eigh(np.einsum('aij,bij->ab',b.conj(),t).real); assert np.max(abs(abs(w)-1))<2e-12
    plus=np.einsum('aj,aik->jik',v[:,w>0],b);minus=np.einsum('aj,aik->jik',v[:,w<0],b)
    n,m=len(plus),len(minus);assert n==d*(d+(-1 if quat else 1))//2
    assert norm((plus@plus).sum(0)-(n/d)*np.eye(d))<1e-11
    # Ordinary coefficients of i[Bi,Bj] on entire minus sector, exact full covariance.
    xy=plus[:,None]@plus[None,:];br=1j*(xy-xy.transpose(1,0,2,3))
    c=np.einsum('xij,abij->xab',minus.conj(),br,optimize=True).reshape(m,-1)
    err=norm(br.reshape(n*n,-1)-c.T@minus.reshape(m,-1))
    cov=c@c.T.conj(); ev=eigvalsh(cov);assert err<2e-10 and ev[0]>0 and ev[-1]-ev[0]<5e-10
    rawmass=(d/n**2)*ev.sum();assert .4 <rawmass<=4+1e-8
    for _ in range(5):
        h=haar(d);h=(h+h.conj().T)/2
        q=pin(plus,h); assert eigvalsh(pin(plus,h@h)-q@q).min()>-2e-11
        x=haar(d)[:,0,None];assert eigvalsh(pin(plus,x@x.conj().T)).min()>-2e-11
    return n,m,rawmass
def mixed(d,t,u):
    b=herm(d); N=d*(t+u); blocks=[np.kron(e,np.eye(t)) for e in b];opp=[np.kron(e.T,np.eye(u)) for e in b]
    pl=np.array([blockdiag(x,y) for x,y in zip(blocks,opp)])/np.sqrt(t+u)
    alg0=np.array([blockdiag(x,np.zeros((d*u,d*u))) for x in blocks])/np.sqrt(t)
    alg1=np.array([blockdiag(np.zeros((d*t,d*t)),y) for y in opp])/np.sqrt(u);alg=np.concatenate((alg0,alg1))
    g=haar(N); dp=[d*t,d*u]; off=[0,dp[0]]; ts=[t,u]
    lhs=0
    for i,S in enumerate([alg0,alg1]):
        mapmat=np.einsum('aij,bij->ab',alg.conj(),g@S@g.conj().T,optimize=True)
        lhs+=dp[i]/N*norm(mapmat)**2/d**2
    rhs=0
    for i,j in itertools.product(range(2),repeat=2):
        G=g[off[i]:off[i]+dp[i],off[j]:off[j]+dp[j]]
        m=norm(G)**2
        sv=svd(G.reshape(d,ts[i],d,ts[j]).transpose(0,2,1,3).reshape(d*d,-1)/np.sqrt(m),compute_uv=False)
        rhs+=m*m/(N*dp[i])*sum(sv**4)
    assert abs(lhs-rhs)<2e-12
    for _ in range(3):
        x,y=np.einsum('ra,aij->rij',rng.normal(size=(2,d*d)),b); z=1j*(x@y-y@x)
        Px=blockdiag(np.kron(x,np.eye(t)),np.kron(x.T,np.eye(u)));Py=blockdiag(np.kron(y,np.eye(t)),np.kron(y.T,np.eye(u)))
        minus=blockdiag(np.kron(z,np.eye(t)),-np.kron(z.T,np.eye(u)));assert norm(1j*(Px@Py-Py@Px)-minus)<1e-9
        plus=blockdiag(np.kron(z,np.eye(t)),np.kron(z.T,np.eye(u)));assert norm((plus+minus)/2-blockdiag(np.kron(z,np.eye(t)),np.zeros((d*u,d*u))))<1e-10
        h=haar(N); h=(h+h.conj().T)/2;q=pin(pl,h);assert eigvalsh(pin(pl,h@h)-q@q).min()>-1e-10
    return True
def spin():
    from functools import reduce
    ntests=0;I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);kron=lambda xs:reduce(np.kron,xs)
    for k in range(1,5):
        a=[]
        for i in range(k):
            for v in [X,Y]:a.append(kron([Z]*i+[v]+[I]*(k-i-1)))
        a.append(kron([Z]*k)); n=2**k
        for A,B in itertools.combinations(a,2):
            assert norm(A@B+B@A)<1e-10;ntests+=1
        e=[1j*a[2*i]@a[2*i+1] for i in range(k)]
        for sig in itertools.product([1,-1],repeat=k):
            p=np.eye(n)
            for s,z in zip(sig,e): p=p@(np.eye(n)+s*z)/2
            assert np.isclose(np.trace(p),1)
    return ntests
if __name__=="__main__":
    rs=[jord(d,False) for d in [3,4,5,6,7,8]]+[jord(d,True) for d in [4,6,8,10]]
    ms=sum(mixed(d,t,u) for d,t,u in itertools.product([2,3,4],[1,2],[1,2,5]) for trial in range(2))
    pc=0
    for l in range(2,31):
        for b in [1,2,4,9]:
            v=rng.normal(size=l);peirce=b*sum((v[i]-v[j])**2 for i in range(l) for j in range(i))/(l+b*l*(l-1)/2)
            assert peirce+1e-12>=np.mean((v-v.mean())**2);pc+=1
    print(json.dumps(dict(seed=411002,complete_bracket_covariances=len(rs),normalized_mass_range=[min(z[2] for z in rs),max(z[2] for z in rs)],complex_orientation_weighted_purity=ms,noncommuting_Kadison_and_positivity=2*5*len(rs)+3*ms,oriented_mixed_brackets=3*ms,spin_anticommuting_pairs=spin(),Peirce_variance=pc),sort_keys=True,indent=2))

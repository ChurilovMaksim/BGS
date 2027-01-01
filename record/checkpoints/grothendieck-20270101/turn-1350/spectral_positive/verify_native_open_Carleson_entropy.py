import numpy as np,json
from scipy.optimize import brentq
rng=np.random.default_rng(907123)

# Circular distance in unfolded turns.
def dist(x,y,N):return np.abs((np.asarray(x)-y+N/2)%N-N/2)

def check(N,old,w,lam,M,D):
    xx=(np.angle(lam)/(2*np.pi)*N)%N
    yy=-N*np.log(np.maximum(abs(lam),1e-300)); yy=np.maximum(0,yy)
    deep=(yy>=2*M)&(yy<=N/16)
    lev=np.full(len(lam),-1,dtype=int); idx=np.full(len(lam),-1,dtype=int)
    for i in np.flatnonzero(deep):
        j=max(0,int(np.floor(np.log2(N/yy[i])))); L=N/2**j
        assert L/2-1e-8<=yy[i]<=L+1e-8
        lev[i]=j;idx[i]=int(xx[i]/L)
    kept=deep.copy(); maxmark=0.; maxflux=0.;noccupied=0
    for j,k in sorted(set(zip(lev[deep],idx[deep]))):
        L=N/2**j; center=(k+.5)*L; inJ=dist(old,center,N)<1.5*L
        nold=int(inJ.sum()); Z=float(w[inJ].sum()*N)
        assigned=(lev==j)&(idx==k)
        desc=np.sum((dist(xx,center,N)<=L/2+1e-8)&(yy>1e-8)&(yy<=L+1e-8))
        maxmark=max(maxmark,Z/L);maxflux=max(maxflux,desc/(nold+1));noccupied+=1
        assert Z/L<500, (N,j,k,Z/L)
        assert desc<=12*(nold+1), (N,j,k,desc,nold)
        if nold>D*L: kept[assigned]=False
    # Every dyadic ancestor satisfies Carleson after deletion; check exact counts.
    maxcar=0.
    for i in np.flatnonzero(kept):
        j=lev[i]; k=idx[i]
        for jj in range(j+1):
            L=N/2**jj;kk=k//2**(j-jj);center=(kk+.5)*L
            desc=np.sum(kept&(lev>=jj)&(dist(xx,center,N)<=L/2+1e-8))
            maxcar=max(maxcar,desc/L)
            assert desc/L<=12*(D+1/max(2*M,1e-8)),(N,jj,desc/L,D)
    # Positive field decomposition and bound of good deep contribution.
    x=np.arange(4096)*N/4096+.173*N/4096;r=np.exp(-M/N)
    z=r*np.exp(2j*np.pi*x/N)
    V=np.zeros(len(x)); bad=np.zeros(len(x))
    for i in np.flatnonzero(deep):
        g=.5*np.log1p((1-r*r)*(1-abs(lam[i])**2)/abs(z-lam[i])**2)
        bound=20*M*yy[i]/(yy[i]**2+dist(x,xx[i],N)**2)
        assert np.all(g<=bound+1e-10)
        if kept[i]: V+=g
        else: bad+=g
    removed=int((deep&~kept).sum())
    assert np.mean(V*V)**.5<=100*M*(D+1/max(2*M,1e-8))
    if N<500: assert abs(np.mean(bad)-M*removed/N)<.03
    return dict(N=N,M=M,D=D,occupied=noccupied,deep=int(deep.sum()),removed=removed,max_mark_over_length=maxmark,max_flux_ratio=maxflux,max_carleson=maxcar,L2_good=float(np.mean(V*V)**.5))

results=[]
for N in (31,101,257):
 for species in ('clock','random','vacuum','clumped'):
    if species=='clock': old=np.arange(N,dtype=float)
    elif species=='random': old=np.sort(rng.uniform(0,N,N))
    elif species=='vacuum': old=np.linspace(0,.1,N)
    else: old=np.r_[np.repeat([0.,N/3,N*2/3],N//3),np.full(N%3,N*.9)]
    v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v)
    Q=np.linalg.qr(np.column_stack([v,np.eye(N)[:,:N-1]]))[0][:,1:]
    C=Q.conj().T@np.diag(np.exp(2j*np.pi*old/N))@Q
    lam=np.linalg.eigvals(C)
    for M in (.1,.5,1.2):
        row=check(N,old,abs(v)**2,lam,M,25);row['species']=species;results.append(row)
# Extreme true cyclic Clark model S(z)=z b_lambda(z)^(N-1), one huge deep-root cluster.
N=1001;a=.12;M=.03;la=np.exp(-a/N)
# For positive real lambda, continuous argument of b(e^{it}) increases 0→2pi.
def beta(t):
    b=(np.exp(1j*t)-la)/(1-la*np.exp(1j*t));p=np.angle(b)
    if t>np.pi and p<0:p+=2*np.pi
    if t<=np.pi and p<0:p+=2*np.pi
    return t+(N-1)*p
# Stable monotone explicit beta with endpoints handled.
def beta(t):
    if t<=0:return 0.
    if t>=2*np.pi:return 2*np.pi*N
    q=2*np.arctan2((1+la)*np.sin(t/2),(1-la)*np.cos(t/2))
    return t+(N-1)*q
ang=np.array([0.] + [brentq(lambda t:beta(t)-2*np.pi*j,0,2*np.pi,xtol=1e-15) for j in range(1,N)])
speed=1+(N-1)*(1-la*la)/abs(np.exp(1j*ang)-la)**2
w=1/speed;w/=w.sum();old=ang*N/(2*np.pi);lam=np.full(N-1,la+0j)
row=check(N,old,w,lam,M,500);row['species']='explicit_overloaded_true_Clark';assert row['removed']>0;results.append(row)
with open('verify_native_open_Carleson_entropy.json','w') as f:json.dump({'status':'PASS','cases':results,'count':len(results)},f,indent=2)

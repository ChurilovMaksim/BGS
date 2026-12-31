if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""All-angle soft log: direct superoperator Hessian, finite Weyl field and literal-energy arithmetic."""
import numpy as np, math,json,itertools as it
from fractions import Fraction as F
from collections import Counter
cc=Counter();mx={};rng=np.random.default_rng(43308152)
def ck(v,k):
    if not bool(v):raise RuntimeError(k)
    cc[k]+=1
def same(x,y,k,tol=3e-8):
    u=np.max(abs(np.asarray(x)-np.asarray(y)));mx[k]=max(mx.get(k,0.),float(u))
    ck(u<=tol*(1+np.max(abs(np.asarray(y)))),k)
def adj(x):return x.conj().T
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/abs(np.diag(r)))
for x,y,a in it.product([F(j,5) for j in range(-23,24)],[F(j,7) for j in range(-17,18)],[F(i,29) for i in [0,1,3,7,17,28]]):
    if x+y==0:continue
    z=(1-x*y)/(x+y); l=[x,y,z]
    weights=[1/(1+a*t*t) for t in l]; X=-(1-a)*sum(l[i]*(l[(i+1)%3]+l[(i+2)%3])*weights[i] for i in range(3))
    ck(sum(l[(i+1)%3]*l[(i+2)%3]*weights[i] for i in range(3))>=0 and X>=-3,'exact-adversarial-soft-cot-triple')
    for t in l[:1]:
        g=(1+t*t)/(1+a*t*t);Y=(1-a)*t/(1+a*t*t);fpp=-(1-a)*(1+t*t)*(1-a*t*t)/(4*(1+a*t*t)**2)
        ck(t*Y==g-1 and t*Y/2+fpp>=(g-2)/4 and abs(fpp)<=g/4,'exact-pair-Hessian-positive-plus-bounded-error')
for n in [3,5,7]:
    j=np.arange(n);D=list(it.product(range(n),repeat=2))
    def W(a,b):return np.diag(np.exp(2j*np.pi*((b*(j+(a*pow(2,-1,n))%n))%n)/n))@np.roll(np.eye(n),-a,axis=0)
    Wd=np.array([W(a,b) for a,b in D])
    for alp in [.085,.51]:
        k=np.array([sum(np.exp(-np.pi*alp*(min(a,n-a)+l*n)**2/n) for l in range(-12,13)) for a in range(n)])
        p=np.outer(k,k).ravel();p/=sum(p);eps=n*p[0]
        ch=np.array([[np.exp(2j*np.pi*(a*y-b*x)/n) for x,y in D] for a,b in D]);b=(ch@p).real
        dirs=[];eye=np.eye(n)
        for ii,(a,h) in enumerate(D):
            if (a,h)==(0,0) or (a,h)>((-a)%n,(-h)%n):continue
            w=Wd[ii];co=math.sqrt(max(0,1-b[ii]))/(math.sqrt(2)*n)
            dirs += [co*(w+adj(w)),-1j*co*(w-adj(w))]
        dirs=np.array(dirs);C=np.array([np.kron(a,eye)-np.kron(eye,a.conj()) for a in dirs])
        same(sum(dirs@dirs),np.eye(n)*(1-p[0]),'exact-casimir-variance-no-identity')
        for fixture in range(4):
            q=haar(n)
            th=np.sort(rng.uniform(-2.8,2.8,size=n))
            if fixture==1:th[:2]=[.139,.1391]
            if fixture==2:th[:2]=[.23,.23]
            if fixture==3:th[:]=0
            U=(q*np.exp(1j*th))@adj(q);S=np.kron(U,U.conj());Wi=adj(q)@Wd@q
            B=(np.diagonal(Wi,axis1=-2,axis2=-1).T*p)@np.diagonal(Wi,axis1=-2,axis2=-1).conj()
            K=np.einsum('s,sij->ij',p,abs(Wi)**2);E=adj(q)@dirs@q
            same(B.imag,0,'real-positive-return-kernel');B=B.real
            ck(np.min(B)>-2e-8 and np.max(B)<=eps+1e-8 and np.max(K)<=eps+1e-8,'finite-Weyl-two-distinct-pointwise-heat-controls')
            same(B.sum(axis=1),eps*np.ones(n),'B-row-sum-is-not-one')
            same(K.sum(axis=1),np.ones(n),'K-transition-stochastic')
            same(np.sum(abs(E)**2,axis=0),(1-B)/n,'direct-complex-offdiagonal-transition')
            ed=np.diagonal(E,axis1=-2,axis2=-1).real
            same(ed.T@ed,(np.eye(n)-K)/n,'real-diagonal-angle-velocity-covariance')
            for r in [.51,.77,.91]:
                R=np.linalg.inv(np.eye(n*n)-r*S);CS=C@S
                direct=.25*np.einsum('ij,ji->',R,np.sum(r*(C@CS)+r*r*(CS@R@CS),axis=0)).real
                delta=th[:,None]-th[None,:];den=abs(1-r*np.exp(1j*delta))**2;G=(1+r)**2/den
                bound=(1-4*eps)/(4*n)*np.sum(np.triu(G,1))-n*(n-1)/8
                ck(direct+2e-8>=bound,'matrix-logdet-soft-gen-inequality-including-exact-collisions')
                if fixture>=2:continue
                Y=2*r*np.sin(delta)/den
                H_i=Y.sum(axis=1)
                cot=np.zeros_like(Y);mask=~np.eye(n,dtype='bool');cot[mask]=1/np.tan(delta[mask]/2)
                fp2=r*np.cos(delta)/den-2*r*r*np.sin(delta)**2/den**2
                aval=sum((2-B[i,i]-B[k,k]+2*K[i,k])*fp2[i,k]/(2*n)+(1-B[i,k])*cot[i,k]*(H_i[i]-H_i[k])/(4*n) for i,k in it.combinations(range(n),2))
                same(direct,aval,'matrix-Hessian-vs-angular-Ito-no-missing-two-or-pi',2e-7)
                for i,k,l in it.permutations(range(n),3):
                    ck(abs(cot[i,k]*(Y[i,l]-Y[k,l]))<=(G[i,l]+G[k,l])/2+1e-7,'near-pair-three-state-cancellation-before-summation')
                    if abs(cot[i,k]*Y[i,l])>(G[i,l]+G[k,l])*2:cc['wrong-unsubtracted-anisotropic-estimate-negative']+=1
# Exact geometric tower Fourier and source bounds. Rational comparisons precede floating illustrations.
for n in range(1,151):
    N=41**n; T=5*N//41
    for m in [1,5,41,5*41**max(0,n-2),T,3*T,17*T+5]:
        amp=1+8*sum(5*41**j for j in range(n) if m%(5*41**j)==0)
        sq=1+sum((41**(2*j)-41**(2*j-2)) for j in range(1,n+1) if m%(5*41**(j-1))==0)
        ck(amp**2==sq,'all-bare-clock-families-and-singleton')
    if n<=25:
        w=F(16*N*N,5*10**80)
        ck(w<14 and F(168,10)*w/(50-w)*(1+95)<630,'finite-all-cross-tooth-energy-error-with-no-log-d')
        if n<=23:ck(w<F(1,10**5) and F(168,10)*w/(50-w)*(1+95)<F(1,1000),'sharper-first-23-very-tight-source')
        eps=(1/64+1/math.sqrt(N))**2
        ck(eps<1/32,'literal-broad-planck-law-positive-fourier-row')
    for d in [1.,.1,.0001]:
        # stable ordinary scalar positive series, independent of all pair inequalities
        ee=-math.log(-math.expm1(-d/N))/N+sum(336/41*41.**(-l)*(-math.log(-math.expm1(-5*d/41.**(l+1)))) for l in range(n))
        ck(ee<22+8.5*math.log(1/d),'direct-positive-bare-abel-energy-series')
for c,limit in [(22,F(25,10**7)),(750,F(2,10**5))]:
    est=F(1,10**8)*F(8,7)*(F(1,2)+2*(c+9*F(9211,1000)))
    ck(est<limit,'native-microtime-output-target-normalized')
ck(cc['wrong-unsubtracted-anisotropic-estimate-negative']>20,'must-expose-directional-singularity')
print(json.dumps(dict(status='PASS',total=sum(cc.values()),checks=dict(cc),max_errors=mx,finite_scope='matrix Hessian of finite determinant on V tensor conjugate(V), no stochastic integration replacing proof'),sort_keys=True,indent=2))

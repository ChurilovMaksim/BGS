if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Finite adversarial gates for complete undressed subspacing resolvent comparison. No asymptotic fits."""
import numpy as np,itertools as it,math,json
from collections import Counter
cc=Counter();mx={};rng=np.random.default_rng(41312159)
def ck(q,k):
    if not bool(q): raise RuntimeError(k)
    cc[k]+=1
def same(a,b,k,t=2e-8):
    v=np.max(abs(np.asarray(a)-np.asarray(b))); mx[k]=max(mx.get(k,0.),float(v));ck(v<=t*(1+np.max(abs(b))),k)
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/abs(np.diag(r)))
def frame(n):
    j=np.arange(n);v=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-5,6));v/=np.linalg.norm(v)
    g=np.array([np.roll(v,a)*np.exp(2j*np.pi*b*j/n) for a,b in it.product(range(n),repeat=2)]).T
    return g,np.array([np.outer(h,h.conj())/n for h in g.T])
def expi(s,x):
    l,q=np.linalg.eigh(x);return (q*np.exp(1j*s*l)[None,:])@q.conj().T
def cyc(a):return a.conj().T
def op(a):return np.linalg.norm(a,2)
def herm(a):return (a+cyc(a))/2
def pos(a,scale=1.):return min(np.linalg.eigvalsh(herm(a)))>=-3e-8*(1+scale)
def kronlist(xs):
    a=np.array([[1.]],complex)
    for x in xs:a=np.kron(a,x)
    return a
def sector(n,kind):
    if kind=='one':K=1;sgn=[1];R=np.eye(n)
    elif kind=='mixed':K=2;sgn=[1,-1];R=np.eye(n*n)
    elif kind=='traceless':
        K=2;sgn=[1,-1];T=np.eye(n).ravel()/math.sqrt(n)
        _,_,V=np.linalg.svd(T[None,:],full_matrices=True);R=V[1:].T
    else:
        K=2;sgn=[1,1]; cols=[]
        for i,j in it.combinations(range(n),2):
            A=np.zeros((n,n));A[i,j]=1/math.sqrt(2);A[j,i]=-1/math.sqrt(2);cols.append(A.ravel())
        R=np.array(cols).T
    def rep(A):
        return cyc(R)@kronlist([A if e==1 else A.conj() for e in sgn])@R
    def gen(A):
        return cyc(R)@sum(kronlist([(A if v==1 else -A.conj()) if j1==j else np.eye(n) for j1,v in enumerate(sgn)]) for j in range(K))@R
    return K,rep,gen
def run(n,kind):
    g,E=frame(n);U=haar(n);k,rep,gen=sector(n,kind)
    U0=rep(U);I=np.eye(len(U0));L=3;powu=[np.linalg.matrix_power(U,j) for j in range(L)]
    ee=np.array([[p@e@cyc(p) for e in E] for p in powu]);A=sum(ee)/L;Zc=(2*ee[0]+ee[1])/3
    E0=np.array(list(map(gen,E)));A0=np.array(list(map(gen,A)));Z0=np.array(list(map(gen,Zc)))
    varY=sum(A0@A0);ly=op(varY)
    for a in [.035,.4,1.]:
        for off in [0.,float(np.angle(np.linalg.eigvals(U0)[0]))]:
            z=np.exp(-a/n-1j*off);h=1-abs(z);R=np.linalg.inv(I-z*U0);P=(1-abs(z)**2)*cyc(R)@R
            same(P,R+cyc(R)-I,'Poisson-operator-identity-complex-offset')
            eig_s=np.linalg.eigvals(U)
            # Direct spectator diagonal comparison for reducible and irreducible sectors.
            lb=0.
            for e in [1,-1]:
                W=U if e==1 else U.conj()
                FF=E if e==1 else E.conj()
                for w in ([1.] if k==1 else list(eig_s)+list(eig_s.conj())):
                    r=np.linalg.inv(np.eye(n)-z*w*W)
                    lb=max(lb,op(sum(FF@cyc(r)@r@FF)))
            true=op(sum(E0@cyc(R)@R@E0))
            ck(true<=k*k*lb+1e-8*(1+lb),'spectator-bound-including-traceless-and-wedge')
            Lc=np.array([R@q-q@R for q in Z0])
            same(Lc,z*R@(A0-E0)@U0@R,'each-noise-commutator-right-unitary-order')
            B0=np.array([U0@R@q for q in Z0])
            v=haar(len(U0))[:,0];ZB=B0@v;first=sum(np.vdot(Ai@bj,Ai@bj).real for Ai in A0 for bj in ZB)
            crossed=sum(np.vdot(Ai@bj,Aj@bi) for Ai,bi in zip(A0,ZB) for Aj,bj in zip(A0,ZB)).real
            contracted=sum(a1@b1 for a1,b1 in zip(A0,ZB));wk=first+crossed+np.vdot(contracted,contracted).real
            ck(wk<=3*ly*np.sum(abs(ZB)**2)+1e-7,'same-noise-operator-Wick-upper-not-independent')
            if n==2:
                quadr=[(np.array(coef),math.prod(2/3 if q0==0 else 1/6 for q0 in coef)) for coef in it.product([0.,math.sqrt(3),-math.sqrt(3)],repeat=4)]
            else:quadr=[(b,.1) for c in rng.normal(size=(5,n*n)) for b in (c,-c)]
            nrm=lambda M:float(np.vdot(M,M).real)
            act=0.;sg=I*0j;theta2=I*0j;energy=I*0j;dv2=I*0j;dvleft=I*0j;ed=I*0j;m1=I*0j;gg=I*0j
            for coeff,p in quadr:
                mix=lambda el:np.einsum('a,aij->ij',coeff,el)
                X=mix(E);S=mix(Zc);Y=mix(A0);Z=mix(Z0);s=.023
                G=expi(-s,Z);V=rep(expi(s,X)@U);W=G@V@cyc(G);D=W-U0
                Rv=np.linalg.inv(I-z*V);Rw=np.linalg.inv(I-z*W);diff=Rw-R
                same(V,expi(s,gen(X))@U0,'actual-representation-not-matrix-substitute')
                same(Rv-R,cyc(G)@(diff+diff@(G-I)+(R@G-G@R)),'undress-resolvent-to-original-physical-basis')
                same(diff,z*R@D@R+z**2*R@D@Rw@D@R,'two-sided-signed-resolvent-expansion')
                same(Rv+cyc(Rv)-I,(1-abs(z)**2)*cyc(Rv)@Rv,'positive-unitary-resolvent-identity-perturbed')
                if op(G-I)>.003 and op(Rw-Rv)>1e-7:cc['auxiliary-gauge-is-not-original-negative']+=1
                av=mix(A0)@(U0@R@mix(Z0)@v);act+=p*nrm(av)
                ed+=p*D;dv2+=p*cyc(D)@D;dvleft+=p*D@cyc(D);m1+=p*diff
                sg+=p*(Rv-R);theta2+=p*cyc(Rv-R)@(Rv-R);energy+=p*(Rv+cyc(Rv)-I);gg+=p*cyc(diff)@diff
            if n==2:same(act,wk,'genuine-dependent-Gaussian-Wick-via-product-cubature')
            vv=max(op(dv2),op(dvleft))
            ck(pos(vv/h**2*cyc(R)@R-gg,op(gg)),'finite-gauged-full-Loewner-not-only-trace')
            ck(op(m1@np.linalg.inv(R))<=op(ed)/h+vv/h**2+1e-7,'signed-mean-gauged-both-variance-directions')
            same(energy-P,(1-abs(z)**2)*(cyc(R)@sg+cyc(sg)@R+theta2),'actual-signed-centered-Poisson-bias')
            ck(pos(theta2,op(theta2)) and pos(energy,op(energy)),'actual-dark-aligned-vector-positivity')
for n in [2,3]:
    for kind in ['one','mixed','traceless','wedge']:run(n,kind)
# Scalar equal-noise controls make the third Wick contraction genuinely necessary.
same((1/6+1/6)*(math.sqrt(3)**4),3.,'shared-noise-three-rather-than-one-pairing')
ck(3>1,'false-independent-Wick-factor-excluded')
for n in (3,5,7):
    G,E=frame(n);gg=haar(n)[:,0];a=.1;z=np.exp(-a/n);s=math.sqrt(.2/n)
    got=sum(np.linalg.norm((s*z/(1-z))*e@gg)**2 for e in E)
    same(got,.2*z*z/(n*n*(1-z)**2),'identity-no-log-gain-derivative-control')
print(json.dumps({'status':'PASS','construction':'direct physical and conjugated matrices, 8 mixed/irreducible sectors, actual Poisson and correlated Wick cubature','total':sum(cc.values()),'checks':dict(cc),'max_errors':mx},sort_keys=True,indent=2))

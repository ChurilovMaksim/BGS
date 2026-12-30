if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""True exterior factorial sums, varying complex windows and shared physical noise; direct common-origin checks."""
import numpy as np,itertools as it,math,json
from collections import Counter
cc=Counter();mx={};rng=np.random.default_rng(41312221)
def ck(x,k):
    if not bool(x):raise RuntimeError(k)
    cc[k]+=1
def same(x,y,k,tol=4e-9):
    e=np.max(abs(np.asarray(x)-np.asarray(y)));mx[k]=max(mx.get(k,0.),float(e));ck(e<=tol*(1+np.max(abs(y))),k)
def hu(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/abs(np.diag(r)))
def expi(s,x):
    l,q=np.linalg.eigh(x);return (q*np.exp(1j*s*l)[None,:])@q.conj().T
def ten(xs):
    a=1.
    for x in xs:a=np.kron(a,x)
    return a
def ex(q,II):
    import itertools as I
    return sum(((-1)**sum(p[i]>p[j] for i,j in I.combinations(range(len(p)),2)))*ten([q[:,II[i]] for i in p]) for p in I.permutations(range(len(II))))/math.sqrt(math.factorial(len(II)))
def phi(n):
    j=np.arange(n);v=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-5,6));v/=np.linalg.norm(v)
    g=[np.roll(v,a)*np.exp(2j*np.pi*b*j/n) for a,b in it.product(range(n),repeat=2)]
    return np.array([np.outer(x,x.conj())/n for x in g])
def run(n,kind):
    Q=hu(n);th=np.arange(n)*1.3 if kind=='generic' else np.array([0.]*(n-1)+[.8]);U=(Q*np.exp(1j*th)[None,:])@Q.conj().T
    E=phi(n);c=rng.normal(size=n*n);X=sum(a*b for a,b in zip(c,E));V=expi(.04,X)@U
    for k in range(1,min(3,n)+1):
        PP=list(it.permutations(range(n),k));II=list(it.combinations(range(n),k));A=np.array([ex(Q,J) for J in II]).T
        same(A.conj().T@A,np.eye(len(II)),'true-alternator-source-basis')
        for s in [.15,.7]:
            z=np.array([np.exp(-s*(1+.2*j)/n-1j*(.01+.4*j)) for j in range(k)])
            if kind=='generic' and k>=2:z[1]=z[0] # include duplicate offset as well as distinct labels.
            f0=np.prod(1-abs(z)**2);source=[np.linalg.inv(np.eye(n)-w*U) for w in z]
            for M in [U,V]:
                phases=np.linalg.eigvals(M)
                rr=[np.linalg.inv(np.eye(n)-w*M) for w in z];T=ten(rr)
                p=(1-abs(z)**2)[:,None]/abs(1-z[:,None]*phases[None,:])**2
                D=sum(np.prod([p[b,j] for b,j in enumerate(ids)]) for ids in PP)
                true=math.factorial(k)*f0*np.sum(abs(T@A)**2)
                same(D,true,'distinct-target-label-trace-via-perturbed-operator-source-wedge',3e-8)
                if k>=2:ck(np.prod(p.sum(axis=1))>D+1e-10,'ordinary-density-product-not-factorial')
                if M is U:
                    for col,J in zip(A.T,II):
                        baseline=sum(np.prod([np.linalg.norm(rr[b]@Q[:,j])**2 for b,j in enumerate(order)]) for order in it.permutations(J))/math.factorial(k)
                        same(np.linalg.norm(T@col)**2,baseline,'unequal-window-orthogonal-source-weights',2e-8)
                if k>=2 and not np.all(z==z[0]):
                    AA=A@A.conj().T
                    ck(np.linalg.norm(AA@T-T@AA)>1e-7,'different-resolvents-need-not-preserve-alternator')
            # Globally shared 2-point draw vs independent reassignment to each leg.
            if k>=2:
                pvec=ten([Q[:,j] for j in range(k)]);atA=ten(source)
                rg=lambda b,j:np.linalg.inv(np.eye(n)-z[j]*expi(b*.06,X)@U)
                common=sum(ten([rg(b,j) for j in range(k)]) for b in [-1,1])/2
                independent=sum(ten([rg(q,j) for j,q in enumerate(ind)]) for ind in it.product([-1,1],repeat=k))/2**k
                ck(np.linalg.norm((common-independent)@pvec)>1e-6,'true-fields-shared-not-independent-permutation')
def count(n,points,boxes):
    k=len(boxes);breaks={0.,float(n)}
    for t,b in it.product(points,boxes):
        for d in b: breaks.add(float((t-d)%n))
    s=sorted(breaks);result=0.
    for lo,hi in zip(s,s[1:]):
        u=(lo+hi)/2
        ok=np.array([[((t-u-b0)%n)<(b1-b0) for t in points] for b0,b1 in boxes])
        result+=(hi-lo)*sum(all(ok[b,j] for b,j in enumerate(q)) for q in it.permutations(range(n),k))/n
    return result
for n in (3,4,5):
    for kind in ['generic','degenerate']:run(n,kind)
for n in [5,7,9]:
    for points in [np.arange(n)*1.,np.array([.035]*(n-1)+[n-1/4]),rng.uniform(0,n,size=n)]:
        bins=np.bincount(np.floor(points).astype(int),minlength=n)
        for k in [1,2,3]:
            C=np.sum(bins**k)/n
            for _ in range(5):
                starts=rng.uniform(-2*n,2*n,size=k)
                boxes=[(t,t+1) for t in starts]
                ck(count(n,points,boxes)<=3**k*C+1e-9,'arbitrarily-translated-unit-box-holder')
            lo=count(n,points,[(-1,1)]*k)
            lower=sum(math.prod(max(0,a-j) for j in range(k)) for a in bins)/n
            ck(lo+1e-9>=lower,'same-order-falling-factorial-controls-unbounded-source-count')
            for d in [.03,.001]:
                v=count(n,points,[(.19,.19+d)]+[(-1,1)]*(k-1))
                ck(v<=d*(2*5+1)**(k-1)*C+1e-9,'shared-origin-hard-window-boundary-transversality')
        qn=1<<14;x=n*np.arange(qn)/qn
        for a in [.1,.5]:
            r=np.exp(-a/n);ker=(1-r*r)/abs(1-r*np.exp(2j*np.pi*x/n))**2/n
            same(n*np.mean(ker),1.,'length-N-circular-Poisson-has-unit-mass')
            ck(n*np.sum(ker[np.minimum(x,n-x)>.4])/qn<=4*a/.4,'uniform-periodic-Cauchy-tail')
print(json.dumps({'status':'PASS','construction':'direct actual static noncommuting matrices plus all target label permutations, independent hard-window origin integration','total':sum(cc.values()),'checks':dict(cc),'max_errors':mx},sort_keys=True,indent=2))

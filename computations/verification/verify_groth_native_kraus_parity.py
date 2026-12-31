"""Finite algebra replays only; not a numerical test at the literal asymptotic tau."""
import itertools, math
import numpy as np
from fractions import Fraction as F

def require(c, label):
    if not c: raise RuntimeError(label)
def norm(a): return np.linalg.norm(a)
def adj(a): return a.conj().T
def tr(a):return np.trace(a)/a.shape[0]
def eps(a,b):return a[0]*b[1]-a[1]*b[0]
def plus(a,b,n):return tuple((a[i]+b[i])%n for i in range(2))
def minus(a,b,n):return tuple((a[i]-b[i])%n for i in range(2))
def random_u(n,rng):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(a);return q*np.diag(r)/np.abs(np.diag(r))
def weyl(n,a,doubled=False):
    a,b=a
    if doubled: b=2*b
    j=np.arange(n);v=np.zeros((n,n),complex)
    v[j,(j+a)%n]=np.exp(2j*np.pi*((b*(j+pow(2,-1,n)*a))%n)/n)
    return v
rng=np.random.default_rng(34907)
counts={k:0 for k in ['cross','purity','relative','coset','parity','blocks','excursions','rectangles']}
maxerr=0.
for n in [3,5,7]:
    labels=list(itertools.product(range(n),repeat=2))
    w={a:weyl(n,a) for a in labels};w2={a:weyl(n,a,True) for a in labels}
    for _ in range(3):
        U=random_u(n,rng);c={a:tr(adj(w[a])@U) for a in labels}
        q=np.array([[tr(adj(w[b])@U@w[a]@adj(U)) for a in labels] for b in labels])
        require(abs(sum(abs(v)**2 for v in c.values())-1)<2e-12,'Weyl Parseval')
        R={d:sum(c[plus(a,d,n)]*c[minus(a,d,n)]*w2[a] for a in labels) for d in labels}
        I=np.eye(n);require(norm(sum(adj(r)@r for r in R.values())-I)<2e-12,'right Kraus completeness')
        require(norm(sum(r@adj(r) for r in R.values())-I)<2e-12,'left Kraus completeness')
        require(max(norm(R[d]-R[minus((0,0),d,n)]) for d in labels)<2e-12,'Kraus parity')
        gamma=sum(tr((adj(r)@r)@(adj(r)@r)).real for r in R.values())
        require(gamma<=np.sum(abs(q)**4)/n**2+2e-12,'actual global fourth moment purity inequality')
        counts['purity']+=1
        # exact parity Wigner right-multiplication flatness, and scalar coupling purity
        P=np.eye(n)[(-np.arange(n))%n]
        for a,b in itertools.product(labels,repeat=2):
            E=abs(tr(adj(w2[b])@w2[a]@P))
            require(abs(E-1/n)<2e-12,'flat parity transform')
            counts['parity']+=1
        for g in labels:
            # cross Fourier Parseval for arbitrary unitary center terminal
            X=random_u(n,rng)
            vals=np.stack([R[plus(d,g,n)]@X@adj(R[d]) for d in labels])
            FT=np.exp(2j*np.pi*np.array([[eps(a,d) for d in labels] for a in labels])/n)
            Cs=np.einsum('ad,dij->aij',FT,vals)
            val=np.sum(abs(Cs)**2)/n
            expected=n*np.sum(abs(vals)**2)
            err=abs(val-expected);maxerr=max(maxerr,err)
            require(err<2e-11,'cross Parseval')
            require(val<=n*n*gamma+2e-11,'cross purity')
            counts['cross']+=1
        for r in labels:
            p=np.array([abs(q[labels.index(plus(a,r,n)),i])**2 for i,a in enumerate(labels)]).mean()
            conv=sum(abs(c[plus(z,r,n)])**2*abs(c[z])**2 for z in labels)
            require(abs(p-conv)<2e-12,'innovation coset formula')
            counts['coset']+=1
        for i in range(13):
            r=labels[rng.integers(len(labels))];rp=labels[rng.integers(len(labels))]
            g=minus(rp,r,n);a=minus((0,0),plus(rp,r,n),n)
            X=random_u(n,rng)
            direct=sum(tr(adj(w2[rp])@w2[u]@w2[r]@adj(w2[d]))*R[u]@X@adj(R[d]) for u,d in itertools.product(labels,repeat=2))
            formula=np.exp(2j*np.pi*eps(g,r)/n)*sum(np.exp(2j*np.pi*eps(a,d)/n)*R[plus(d,g,n)]@X@adj(R[d]) for d in labels)
            err=norm(direct-formula);maxerr=max(maxerr,err)
            require(err<2e-11,'exact relative cross block')
            counts['relative']+=1
# Exact cyclic binary-run count; count includes empty and full separately.
for m in range(2,13):
    got={}
    for b in itertools.product([0,1],repeat=m):
        switches=sum(b[j]!=b[(j+1)%m] for j in range(m));got[switches]=got.get(switches,0)+1
    for changes,v in got.items():
        require(v==2*math.comb(m,changes),'cyclic run count')
        counts['excursions']+=1
# Exact sparse date block trace excursion bound: generic fixtures, not a native gap test.
for m in range(3,11):
    for _ in range(12):
        dim=4;g=.005;kappa=.58
        selected=sorted(rng.choice(m,size=rng.integers(1,m+1),replace=False));word=[]
        for i in range(m):
            W=np.zeros((dim,dim),complex);W[0,0]=1
            if i in selected:
                W[1:,1:]=kappa*random_u(dim-1,rng)
                b=rng.normal(size=dim-1)+1j*rng.normal(size=dim-1);c=rng.normal(size=dim-1)+1j*rng.normal(size=dim-1)
                W[0,1:]=np.sqrt(g)*b/norm(b);W[1:,0]=np.sqrt(g)*c/norm(c)
            else: W[1:,1:]=random_u(dim-1,rng)
            word.append(W)
        prod=np.eye(dim,dtype=complex);comp=np.eye(dim-1,dtype=complex)
        for W in word:prod=W@prod;comp=W[1:,1:]@comp
        mixed=np.trace(prod)-1-np.trace(comp)
        require(abs(mixed)<=math.exp(len(selected)*g/(1-kappa))-1+2e-12,'cyclic excursion bound')
        require(abs(np.trace(comp))<=(dim-1)*kappa**len(selected)+2e-12,'all complement bound')
        counts['blocks']+=1
# Actual Fourier determinant scalar arithmetic; check explicit non-real rectangle leading factor.
g1=complex(1/20,-1/200);g2=complex(0,-1/400)
require(abs((g1*g1*g2.conjugate()).imag-float(F(99,16000000)))<1e-18,'rectangle phase')
counts['rectangles']+=1
# Literal rational Fourier convolution, exact symbolic check.
import sympy as sp
I=sp.I; Rat=sp.Rational; J=sp.Matrix([[0,1],[-1,0]])
def add(*xs):
    o={}
    for x in xs:
        for k,v in x.items():o[k]=sp.expand(o.get(k,0)+v)
    return {k:v for k,v in o.items() if v}
def sc(x,a): return {k:sp.expand(a*v) for k,v in x.items()}
def mul(a,b): return add(*[{(k[0]+l[0],k[1]+l[1]):v*w} for k,v in a.items() for l,w in b.items()])
def cos(k): return {k:Rat(1,2),(-k[0],-k[1]):Rat(1,2)}
one={(0,0):1}
r=mul(add(one,sc(cos((7,0)),-1)),add(one,cos((1,0))))
rs={k:v*(-1)**abs(k[0]) for k,v in r.items()}
sin={(1,0):-I/2,(-1,0):I/2}
cp={(0,1):(-3-4*I)/10,(0,-1):(-3+4*I)/10}
g=add(cos((7,0)),sc(r,Rat(1,10)),sc(mul(r,sin),Rat(1,100)),sc(mul(rs,cp),Rat(1,100)),{(0,0):-Rat(1,10)})
require(g[(1,0)]==Rat(1,20)-I/200 and g[(2,0)]==-I/400,'literal q Fourier coefficients')
X={k:-I*v*J*sp.Matrix(k) for k,v in g.items()}
for k,target in [((1,0),-3*I/4000000),((1,1),-147*I/32000000)]:
    Y=sp.zeros(2,1)
    for l in X:
        m=(k[0]-l[0],k[1]-l[1])
        if m in X:Y+=I*X[l].dot(sp.Matrix(m))*X[m]
    value=sp.Matrix.hstack(X[k],sp.conjugate(Y)).det()+sp.Matrix.hstack(Y,sp.conjugate(X[k])).det()
    require(sp.simplify(value-target)==0,'literal cubic displacement determinant')
    counts['rectangles']+=1
# Exact doubled rail and Jacobian witness; no finite numerical tiny-tau extrapolation.
q,pang=sp.symbols('q p',real=True)
amp=Rat(1,100)*(1+sp.cos(7*q))*(1-sp.cos(q))
require(sp.simplify(amp- Rat(1,25)*sp.cos(7*q/2)**2*sp.sin(q/2)**2)==0,'rail factor')
require(amp.subs(q,sp.pi/2)==Rat(1,100),'witness value')
require(sp.diff(amp,q,2).subs(q,sp.pi/2)==Rat(14,100),'witness derivative')
# Raw orientation graph. Exact algebraic comparisons, not float boundaries.
sq=sp.sqrt(2)
states={(x,y) for x in range(-4,5) for y in range(-6,7)
        if bool(sp.Abs(x+y/sq)<=3*sq-3) and bool(sp.Abs(x-y/sq)<=3+3*sq)}
edges={((x,y),(3*x+2*y+a,4*x+3*y),a) for x,y in states for a in [-6,-2,2,6]
       if (3*x+2*y+a,4*x+3*y) in states}
require(len(states)==27 and len(edges)==20,'exact orientation graph size')
nxt={a:b for a,b,_ in edges};require(len(nxt)==20,'at most one outgoing')
for h in [1,3,5,7,9,15,51,205,841,1025]:
    accepted=[]
    for v in states:
        w=v
        for _ in range(h):
            w=nxt.get(w)
            if w is None:break
        if w==(-v[0],-v[1]): accepted.append(v)
    require(set(accepted)=={(-1,1),(1,-1),(-3,3),(3,-3)},'four anti orientations')
    counts['excursions']+=1
print('PASS',counts,'maximum exact-algebra numerical residual',round(maxerr,12))

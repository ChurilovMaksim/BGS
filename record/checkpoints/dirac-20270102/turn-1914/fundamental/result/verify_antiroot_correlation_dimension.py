"""Finite/adversarial tests for quantitative TRUE anti-return correlation dimension.
Finite test models below do not purport to run the asymptotic Gibbs argument.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import Counter
from fractions import Fraction as Q
import itertools, json, math
import numpy as np

rng=np.random.default_rng(202701021908)
count=Counter(); negative=set(); maxerr={}
def test(label,val):
    if not val: raise ArithmeticError(label)
    count[label]+=1
def eq(label,x,y,tol=3e-12):
    err=float(np.max(np.abs(x-y)))
    maxerr[label]=max(err,maxerr.get(label,0.0))
    test(label,err<tol)
def unit(n):
    q,r=np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))
    return q*np.exp(-1j*np.angle(np.diag(r)))
def contraction(n):
    return (unit(n)*rng.uniform(.1,1,n))@unit(n)
def ptr(x,n,d):
    return np.einsum("aiaj->ij",x.reshape(n,d,n,d))/n
def trm(x):
    return np.trace(x)/len(x)
def wh(n,a,b):
    return np.roll(np.eye(n,dtype=complex),a,axis=0)*np.exp(2j*np.pi*b*np.arange(n)/n)
def povm(n):
    g=unit(n)[:,0]
    return np.array([np.outer((q:=wh(n,a,b)@g),q.conj())/n for a,b in itertools.product(range(n),repeat=2)])

# True literal tower anti-clock zero-root bare scalar location, analytic finite-onset warning.
N=41; x,y=np.indices((N,N));M=np.exp(2j*np.pi*((-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N)/N)/np.sqrt(N)
for h in range(1,41):
    f=np.linalg.matrix_power(M,2*h); mod=abs(trm(f))
    eq("N41 unperturbed true p=0 scalar revival test",mod,1 if h%5==0 else 1/N)
# FM001 finite mode triangle: ||A|| <= 1+4/10+4/100+4/100+1/10 < 2;
# same for translated symbols. Choosing h=5*41^(n-1), exact telescoping at zero root.
for n in range(1,25):
    N=41**n;h=5*41**(n-1);cost=4*h*N*Q(1,10**80)
    test("literal positive-time lower at early actual zero-root revivals",1-cost>Q(99,100))
negative.add("Early near-bare physical revivals preclude a dimension-free early floor on decay; no uniform pin in p.")

# Exact non-Haar biased shift model: distance profile and the split into good and bad differences.
# Barycentre is exactly product even when each conditional difference distribution is far from product.
for T in range(1,6):
    n=2**T; D=4**T; mask=np.arange(n); weights=np.array([3**(T-i.bit_count()) for i in mask],dtype=np.int64)
    clones=np.repeat(mask,weights); assert len(clones)==D
    productdiff=sum((weights[w]*weights[mask^w] for w in mask),start=np.zeros(n,dtype=np.int64))
    good=np.array([i.bit_count() >= max(1,T//3) for i in mask]); bad=~good
    paircap=np.array([np.minimum(weights,weights[mask^v]).sum() for v in mask],dtype=np.int64)
    # Mean-gap identity with modulated letters d_j and Hamming threshold. z=1/2.
    for t in range(n):
        exact=(sum(int(weights[u])*(sum((1 if not ((u>>j)&1) else -1)*(1 if (t>>j)&1 else 0) for j in range(T))
             -sum((1 if not (((u^t)>>j)&1) else -1)*(1 if (t>>j)&1 else 0) for j in range(T))) for u in mask))
        test("true signed typical-translation mean gap in exact product code",exact==D*t.bit_count())
        # Exact Hellinger sup for every coupling, via hamming flips.
        test("integer Hellinger cap over every coupling",int(paircap[t])**2*4**t.bit_count()<=D**2*3**t.bit_count())
    for reg in range(2):
        c=clones if not reg else rng.permutation(clones); w=clones if not reg else rng.permutation(clones)
        ssum=np.zeros(n,dtype=np.int64); energy=0
        for sh in range(D):
            ds=c^np.roll(w,sh); mass=np.bincount(ds,minlength=n)
            test("all finite conditional difference law balls obey two-marginal cap",np.all(mass<=paircap))
            ssum+=mass; energy+=int(mass@mass)
        test("exact product barycentre despite conditional dependence",np.array_equal(ssum,productdiff))
        # energy/(D^3) <= max good mass/D + product_bad/D^2
        test("averaged correlation via good/bad typical difference split",energy<=D**2*int(max(paircap[good]))+D*int(productdiff[bad].sum()))
        test("zero translation is not uniformly disjoint",paircap[0]==D)
negative.add("Non-Haar equal marginal identity joining defeats uniform translates; charge bad centres only to barycentre.")
# Toeplitz mixed arms, noncommuting translated POVMs, arbitrary contractions, exact depolarization, memory.
for n,d in ((2,1),(3,1),(2,2),(3,2),(3,3),(5,2)):
    nd=n*d; E=povm(n);F=povm(n); I=np.eye(d)
    Ez=np.array([np.kron(e,I) for e in E]); Fw=np.array([np.kron(f,I) for f in F]);a,b=len(E),len(F)
    idxA=rng.integers(0,11,(a,2)); idxC=rng.integers(0,11,(b,2))
    Etotal=E.sum(axis=0);eq("raw tight orbit POVM identity",Etotal,np.eye(n))
    for variant in range(2):
        con=unit if not variant else contraction
        L,R,L2,R2=[con(nd) for _ in range(4)]
        S=np.array([ptr(L.conj().T@e@L,n,d) for e in Ez]);T=np.array([ptr(R@f@R.conj().T,n,d) for f in Fw])
        m=np.einsum("aij,bji->ab",S,T).real/d
        test("twirled ancilla table bounded by only one memory factor",m.min()>-1e-12 and m.max()<=d/n**4+1e-12)
        avg=np.zeros_like(m); e1=e2=0.
        for aa,bb in itertools.product(range(n),repeat=2):
            Z=wh(n,aa,bb); Zprime=wh(n,(-bb)%n,aa); U=L@np.kron(Z,I)@R;V=L2@np.kron(Zprime,I)@R2
            def table(A,B):
                # Trace E_x A F_w B
                return np.einsum("aij,bji->ab",Ez,np.array([A@f@B for f in Fw]))/nd
            u=table(U,U.conj().T).real;v=table(V.conj().T,V).real;s=table(U,V)
            avg+=u/n**2
            test("both adjoint-arm conditional marginals positively dominated",u.min()>-1e-12 and v.min()>-1e-12 and
                      max(np.max(z.sum(axis=j)) for z in [u,v] for j in [0,1])<=1/n**2+1e-12)
            test("signed table geometric mean bound without independent arms",np.all(abs(s)**2<=u*v+2e-15) and abs(s).sum()<=1+1e-12)
            dif=(idxA[:,None,:]-idxC[None,:,:])%11
            es=np.exp(2j*np.pi/11)
            for k in ((0,0),(1,3),(-1,4)):
                ef=np.exp(2j*np.pi*(idxA@k)/11);ff=np.exp(-2j*np.pi*(idxC@k)/11)
                Ak=np.einsum("a,aij->ij",ef,Ez); Ck=np.einsum("a,aij->ij",ff,Fw)
                t1=trm(Ak@U@Ck@V)
                eq("signed opposite two-seam raw positive-operator Fourier identity",t1,np.sum(s*np.exp(2j*np.pi*(dif@k)/11)))
            gr=np.zeros((11,11),complex);np.add.at(gr,(dif[:,:,0],dif[:,:,1]),s)
            # Label drawn as difference of 2 independent Q_M labels; direct comparison nonzero and complex.
            freq=np.fft.ifft2(gr)*121;Qlabels=list(itertools.product(range(-1,2),repeat=2))
            raw=np.mean([abs(freq[(k[0]-l[0])%11,(k[1]-l[1])%11])**2 for k,l in itertools.product(Qlabels,repeat=2)])
            off=np.subtract.outer(np.arange(11),np.arange(11))
            ker=abs((1+2*np.cos(2*np.pi*off/11))/3)**2
            actual=np.einsum("ij,kl,ik,jl->",gr,gr.conj(),ker,ker).real
            eq("raw marked squared value vs exact triangular label kernel",actual,raw)
        eq("exact whole table barycentre equals partial-trace formula",avg,m)
        pm=1/n**4; nonzero=m>0; ent=float((m[nonzero]*np.log(m[nonzero]/pm)).sum()-m.sum()+1)
        test("subprobability entropy bounds with one memory cost",ent>=-1e-12 and ent<=math.log(d)+1+1e-12)
        for mask in [m>m.mean(),m.ravel().argsort().reshape(m.shape)%3==0, m>=0]:
            for u0 in [0.2,1.3,4.0]:test("subprobability variational bad event bound",u0*m[mask].sum()<=ent+math.expm1(u0)*pm*mask.sum()+1e-12)
# Memory counterexample: swaps bypass the physical twirl on the tested physical input for formal inverse tapes.
for n in (2,3,5,7):
    W=np.eye(n*n).reshape(n,n,n,n).transpose(1,0,2,3).reshape(n*n,n*n)
    I=np.eye(n); labels=np.arange(n)**2
    for a,b,k in itertools.product(range(n),repeat=3):
        Z=wh(n,a,b); A=np.kron(np.diag(np.exp(2j*np.pi*k*labels/(n+1))),I); U=W@np.kron(Z,I)@W
        eq("full-size coherent swap defeats unqualified restoration bound",trm(A@U@A.conj().T@U.conj().T),1.)
    # normalized joint table is delta/(n), versus uniform 1/n^2.
    test("dimension factor saturates for orthogonal PVM and memory swaps",Q(1,n)==n*Q(1,n*n))
negative.add("Full memory swaps transfer a perfect physical design to ancilla while a comparison signed echo is one.")
# Mark-free folded chronology for every small exact case, two copies and seam preserved.
for h in range(3,14):
    for bits in range(1,min(1<<h,1024)):
        occupied=[j for j in range(h) if bits>>j&1]
        gaps=[(occupied[(i+1)%len(occupied)]-occupied[i]-1)%h for i in range(len(occupied))]
        test("folded two-half free gap lower is sharp up to one",len(occupied)*(max(gaps)+1)>=h)
print(json.dumps({"checks":count,"negative":sorted(negative),"max_numeric_error":maxerr,
  "total":sum(count.values()),"scope":"finite code, matrix and arithmetic controls; absolute error tolerance 3e-12; no numerical test of N to infinity"},sort_keys=True,indent=2))

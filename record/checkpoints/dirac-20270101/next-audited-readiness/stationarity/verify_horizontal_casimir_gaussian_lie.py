if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import hashlib,json, pathlib, math
import numpy as np
from collections import Counter
from fractions import Fraction
p=pathlib.Path(__file__).parent
sources={
 'native_horizontal_casimir_clipped_gaussian_lie_word_closure.md':'aa64f4a9b9248e510595ab0dd4410f5a7cdce393a9e9ad6eb57c3213b4701127',
 'native_horizontal_casimir_gaussian_repeated_lie_words_and_noncollapse.md':'7a59c07a93e2bdb28a7ae3c5266973b3841e18ab340c2e7cf983d20381bf71d1',
}
for f,h in sources.items(): assert hashlib.sha256((p/f).read_bytes()).hexdigest()==h
rng=np.random.default_rng(20270101)
counts=Counter(); errs=Counter()
def ht(a): return (a+a.conj().T)/2
def fn(a): return np.linalg.norm(a)**2
def nn(a): return fn(a)/a.shape[0]
def root(a):
    z,v=np.linalg.eigh(ht(a))
    assert z.min()>-1e-8
    return (v*np.sqrt(np.maximum(z,0)))@v.conj().T
def gap(a,b,k):
    e=abs(a-b); errs[k]=max(errs[k],float(e)); assert e<1e-8
    counts[k]+=1
def unitary(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q

def basis(n,d):
    # normalized real Hermitian coordinates, independent of proof's vec construction
    hs=[]
    for i in range(n):
        x=np.zeros((n,n),complex); x[i,i]=1
        x-=np.eye(n)/n
        hs.append(x)
    for i in range(n):
        for j in range(i):
            x=np.zeros((n,n),complex); x[i,j]=x[j,i]=1/math.sqrt(2); hs.append(x)
            x=np.zeros((n,n),complex); x[i,j]=1j/math.sqrt(2); x[j,i]=-1j/math.sqrt(2); hs.append(x)
    # orthogonal positive eigenspace builds traceless real Hilbert basis
    f=np.array([v.ravel() for v in hs]); z,v=np.linalg.eigh((f@f.conj().T).real)
    b=(v[:,z>1e-8].T@f)/np.sqrt(z[z>1e-8,None])
    q,_=np.linalg.qr(rng.normal(size=(len(b),d)))
    out=np.sqrt(n)*(q.T@b).reshape(d,n,n)
    assert np.max(np.abs(out.reshape(d,-1)@out.reshape(d,-1).conj().T/n-np.eye(d)))<1e-9
    return out

def clip(a):
    d,n,_=a.shape; s=np.sum(a@a,axis=0)/d
    z,v=np.linalg.eigh(s); q=v[:,z<=4]@v[:,z<=4].conj().T
    b=q@a@q; b=b-np.trace(b,axis1=1,axis2=2)[:,None,None]*np.eye(n)/n
    return s,q,b
for n in (3,5,8,12,16):
  for d in (1, min(5,n*n-1), min(n,n*n-1)):
    for rep in range(8):
        a=basis(n,d); s,q,b=clip(a)
        v=a.reshape(d,-1).T/np.sqrt(n); proj=v@v.conj().T
        # First physical marginal, computed separately from the mixed state
        rr=np.einsum('ajbj->ab',proj.reshape(n,n,n,n))/d
        gap(fn(rr-s/n),0,'partial_trace')
        # Purify by P, reshape over the physical first N leg; direct product
        m=proj.reshape(n,n,n*n).reshape(n,n**3)/math.sqrt(d)
        gap(fn(m@m.conj().T-s/n),0,'two_tier_purification')
        g=unitary(n); a1=g@a@g.conj().T; v1=a1.reshape(d,-1).T/np.sqrt(n); p1=v1@v1.conj().T
        delta=fn(p1-proj)/d
        sq=nn(g@root(s)@g.conj().T-root(s)); assert sq<=2*delta+1e-9; counts['square_root_grassmann_bound']+=1
        # Normalize induced projection transformation directly from physical unitary
        u=np.kron(g,g.conj()); gap(fn(p1-u@proj@u.conj().T),0,'complexified_adjoint_projection')
        loss=sum(nn(x-y) for x,y in zip(a,b))/d
        tail=np.trace(s@(np.eye(n)-q)).real/n
        assert loss<=16*tail+1e-8; counts['clipped_energy_bound']+=1
        sb=np.sum(b@b,axis=0)/d
        assert np.linalg.eigvalsh(sb).max()<=10+1e-8; counts['matrix_variance_bound']+=1
        vb=b.reshape(d,-1).T/np.sqrt(n); cov=vb@vb.conj().T/d
        assert np.linalg.eigvalsh(cov).max()<=1/d+1e-8; counts['diffuse_covariance_bound']+=1
        gap(np.trace(cov).real,sum(nn(x) for x in b)/d,'covariance_trace')
        assert np.sum(np.abs(np.linalg.eigvalsh(ht(cov-proj/d)))) <= 2*math.sqrt(loss)+1e-8
        counts['covariance_nuclear_coupling']+=1
        assert tail<=4*nn(root(s)-np.eye(n))+1e-8; counts['casimir_tail_bound']+=1
# Adverse: a spiked traceless rank-two observable has normalized HS norm 1, but
# matrix variance op grows like N. Clipping is not automatic with diffuse scalar normalization alone.
for n in (16,32,64,128):
    a=np.zeros((1,n,n),complex); a[0,0,0]=math.sqrt(n/2); a[0,1,1]=-math.sqrt(n/2)
    s,q,b=clip(a)
    gap(nn(a[0]),1,'adverse_spike_unit_energy')
    assert np.linalg.eigvalsh(s).max()>4 and nn(b[0])<1e-20
    counts['adverse_nonflat_spike']+=1
# Exact rational Gaussian fourth moment and higher independent-product controls.
def gauss_even(k):
    if k%2:return 0
    return math.prod(range(1,k,2))
for m in range(1,9):
    for rep in range(80):
        c=[int(x) for x in rng.integers(0,8,size=m)]
        mean=sum(c); second=sum(c[i]*c[j]*(3 if i==j else 1) for i in range(m) for j in range(m))
        assert second==mean*mean+2*sum(x*x for x in c)<=3*mean*mean
        counts['exact_gaussian_squared_norm_fourth']+=1
for k in range(1,25):
    assert gauss_even(2*k)==(2*k-1)*gauss_even(2*k-2)
    counts['exact_scalar_IBP']+=1
# Exact polynomial, two noncommuting Pauli directions: H=x sigma_x + y sigma_z.
# Tr_N H^(2k)=(x²+y²)^k; sigma_x²+sigma_z²=2I. Recurrence RHS is not an identity here.
prev=1
for k in range(1,20):
    moment=sum(math.comb(k,j)*gauss_even(2*j)*gauss_even(2*(k-j)) for j in range(k+1))
    assert moment==2**k*math.factorial(k) and moment<=(2*k-1)*2*prev
    prev=moment; counts['exact_noncommuting_gaussian_moment']+=1
# Every ordered eigenvalue pair and exponent tested with rational arithmetic for weighted AM-GM.
for a in range(6):
  for b in range(6):
    for m in range(2,17,2):
      for l in range(m+1):
        assert m*a**l*b**(m-l)<=l*a**m+(m-l)*b**m
        counts['exact_weighted_AMGM']+=1
# Exact deterministic Lie covariance on mixed ordinary/conjugate 4 slots,
# including repeated leaves and arbitrary trees. A Hermitian derivative for dual
# Ubar uses -Abar. Build via Kronecker products, not appeal to abstract identity.
def lie(a,b):return 1j*(a@b-b@a)
def j4(a):
    n=len(a); out=np.zeros((n**4,n**4),complex)
    for h in range(4):
        factors=[np.eye(n)]*4; factors[h]=a if h<2 else -a.conj()
        term=factors[0]
        for x in factors[1:]:term=np.kron(term,x)
        out+=term
    return out
for n in (2,3):
  for rep in range(12):
    A,B,C=basis(n,3)
    R=unitary(n); D=R@A@R.conj().T
    for a,b in ((A,B),(A,D),(lie(A,B),C),(lie(A,D),A)):
        q=lie(a,b); ja,jb,jq=j4(a),j4(b),j4(q)
        gap(fn(jq-lie(ja,jb)),0,'true_mixed_slot_Lie_derivative')
        psi=rng.normal(size=n**4)+1j*rng.normal(size=n**4); psi/=np.linalg.norm(psi)
        assert np.linalg.norm(jq@psi)<=4*(np.linalg.norm(a,2)*np.linalg.norm(jb@psi)+np.linalg.norm(b,2)*np.linalg.norm(ja@psi))+1e-9
        counts['actual_repeated_Ward_bracket_bound']+=1
out={'status':'PASS','sources':sources,'counts':dict(counts),'max_errors':dict(errs)}
print(json.dumps(out,sort_keys=True)); (p/'verify_horizontal_casimir_gaussian_lie.json').write_text(json.dumps(out,sort_keys=True)+'\n')

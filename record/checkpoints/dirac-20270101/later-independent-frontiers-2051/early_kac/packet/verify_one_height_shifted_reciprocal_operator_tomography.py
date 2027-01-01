if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from fractions import Fraction as F
import hashlib, json, numpy as np
R=np.random.default_rng(41371)
p=Path(__file__).with_name('full_native_one_height_shifted_reciprocal_operator_weak_law_tomography.md')
sha='5ef9a208181764ca2b9029d7e277b2a961fea93cb62b6412ecdd1490d4b0c264';assert hashlib.sha256(p.read_bytes()).hexdigest()==sha

def ptr(A,n):return np.trace(A.reshape(n,n,n,n),axis1=1,axis2=3)
def randU(n):return np.linalg.qr(R.normal(size=(n,n))+1j*R.normal(size=(n,n)))[0]
def response(S,n,a):
    B=np.linalg.inv(np.eye(n*n)+a*a*n*n/2*S)
    return np.linalg.inv(np.eye(n)+a*ptr(B,n))

shift=products=rank=noncomm=0;worst=0.
for n in (2,3,4,6):
    for _ in range(7):
        theta=R.uniform(-np.pi,np.pi,size=n)
        if _%2:theta[-1]=theta[0]
        V=randU(n);U=(V*np.exp(1j*theta))@V.conj().T;W=np.kron(U,U.conj())
        us=R.uniform(.8,.9,size=4);powers=R.integers(0,5,size=3)
        for a in (.013,.12,.7,2.1):
            Mat=[];Mod=[];expected=[];ranks=[]
            for i,u in enumerate(us):
                Wsh=np.exp(2j*np.pi*u/n)*W;S=np.eye(n*n)-(Wsh+Wsh.conj().T)/2
                A=response(S,n,a);Mat.append(A)
                delta=theta[:,None]-theta[None,:]+2*np.pi*u/n
                t=a*np.sum(1/(1+(a*n)**2*np.sin(delta/2)**2),axis=1);v=1/(1+t);expected.append(v)
                err=np.max(abs(A-(V*v)@V.conj().T));assert err<1e-10;worst=max(worst,float(err));shift+=1
                k=int(R.integers(1,n*n));X=R.normal(size=(n*n,k))+1j*R.normal(size=(n*n,k));Mod.append(response(S+50*X@X.conj().T,n,a));ranks.append(k)
            result=Mat[0].copy();mod=Mod[0].copy();scalar=expected[0].copy()
            for A,B,v,j in zip(Mat[1:],Mod[1:],expected[1:],powers):
                result=result@np.linalg.matrix_power(A,int(j));mod=mod@np.linalg.matrix_power(B,int(j));scalar*=v**j
            val=np.trace(result)/n;diff=abs(val-np.mean(scalar));assert diff<1e-10;worst=max(worst,float(diff));products+=1
            err=abs(np.trace(mod-result)/n);assert err<=a*(ranks[0]+np.dot(ranks[1:],powers))/n+1e-10;rank+=1
            noncomm+=int(np.linalg.norm(Mod[0]@Mod[1]-Mod[1]@Mod[0])>1e-12)
assert noncomm>0

# Exact rational stationary Campbell inversion using periodic marked-free arrays,
# count multiplicities, whole interval boundaries handled by exact segmentation.
def count(points,L,left,right,v=F(0)):
    # points periodically shifted by +v, half-open observation interval
    total=0
    for p in points:
        q=p+v
        # Number of integers k with left<=q+kL<right.
        lo=(left-q)/L;hi=(right-q)/L
        ceil=lambda x:-((-x.numerator)//x.denominator)
        total+=ceil(hi)-ceil(lo)
    return total

def integrate(points,L,lo,hi,windows,f):
    # f(v) depends solely on counts in specified windows after translation +v.
    cuts={lo,hi}
    for p in points:
        for b in (b for w in windows for b in w):
            # Breakpoints v=b−p−kL in [lo,hi], finite exact range.
            k_min=int((b-p-hi)//L)-2;k_max=int((b-p-lo)//L)+2
            for k in range(k_min,k_max+1):
                v=b-p-k*L
                if lo<v<hi:cuts.add(v)
    cuts=sorted(cuts)
    return sum((b-a)*f((a+b)/2) for a,b in zip(cuts[:-1],cuts[1:]))
Ctests=periods=vacuum=0
for fixture in range(22):
    L=F(int(R.integers(3,10)));pts=[F(int(x),12) for x in R.integers(0,int(12*L),size=int(R.integers(1,10)))];pts.sort()
    if fixture%3==0:pts.append(pts[0])
    for rad in (F(1,3),F(2),L+F(1,7)):
        W=(-rad,rad);ws=[W,(-F(2,7),F(4,5)),(F(1,2),F(9,4))]
        def fl(p,v):return F(1+count(p,L,*ws[1],v),2+count(p,L,*ws[1],v)+count(p,L,*ws[2],v))
        lhs=integrate(pts,L,F(0),L,ws,lambda v:fl(pts,v) if count(pts,L,*W,v) else F(0))/L
        rhs=F(0)
        for p0 in pts:
            Z=[p-p0 for p in pts]
            rhs+=integrate(Z,L,-rad,rad,ws,lambda t:fl(Z,t)/count(Z,L,*W,t))/L
        assert lhs==rhs;Ctests+=1
        # independently recover nonvacuum mass; R>L ensures it equals 1.
        v1=integrate(pts,L,F(0),L,[W],lambda v:F(bool(count(pts,L,*W,v))))/L
        v2=F(0)
        for p0 in pts:
            Z=[p-p0 for p in pts];v2+=integrate(Z,L,-rad,rad,[W],lambda t:F(1,count(Z,L,*W,t)))/L
        assert v1==v2
        if rad>L:assert v1==1
        # Mixture with vacuum of mass 1/3: not normalized Palm probability.
        fempty=F(1,2);full=integrate(pts,L,F(0),L,ws[1:],lambda v:fl(pts,v))/L
        if rad>L:assert F(2,3)*rhs+F(1,3)*fempty==F(2,3)*full+F(1,3)*fempty;vacuum+=1
        periods+=1

# Fixed-height positive Poisson convolution injectivity illustrated independently
# by periodic Fourier recovery; narrow nearby offsets distinguish an exact
# anchor reflection blind pair. Finite tests, not analytic continuation proof.
Fourier=alias=0;maxf=0.
for L in (5,7,9,13):
    H=.37;J=4096;x=np.arange(J)*L/J;r=np.exp(-2*np.pi*H/L)
    for _ in range(13):
        pts=R.uniform(0,L,size=int(R.integers(1,12)));pts[-1]=pts[0]
        f=np.sum((1-r*r)/((1-r)**2+2*r*(1-np.cos(2*np.pi*(x[:,None]-pts[None,:])/L))),axis=1)/L
        c=np.fft.fft(f)/J
        for m in range(0,12):
            got=c[m]*L/r**m;expected=np.sum(np.exp(-2j*np.pi*m*pts/L));err=abs(got-expected);assert err<1e-8;maxf=max(maxf,float(err));Fourier+=1
    p=np.array([0.,.31,1.19]);q=(-p)%L
    d=lambda a,t:sum((1-r*r)/((1-r)**2+2*r*(1-np.cos(2*np.pi*(t-a)/L))))/L
    assert abs(d(p,0)-d(q,0))<1e-13
    assert max(abs(d(p,t)-d(q,t)) for t in (.011,.017,.024))>1e-3;alias+=1

out=dict(proof_sha256=sha,arbitrary_unitary_shift_resolvent_controls=shift,coherent_product_controls=products,noncommuting_rank_surgery_controls=rank,noncommuting_examples=noncomm,max_shift_product_error=worst,exact_periodic_campbell_weighted_window_controls=Ctests,exact_periodic_nonvacuum_controls=periods,exact_vacuum_mixture_controls=vacuum,periodic_poisson_fourier_controls=Fourier,periodic_poisson_max_error=maxf,narrow_offset_adverse_anchor_blind_pairs=alias,scope='author finite arbitrary-unitary and periodic comparator controls; full written analytic theorem and actual native asymptotics separate')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')

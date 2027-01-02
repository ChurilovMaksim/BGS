import numpy as np, json
from scipy.linalg import expm
rng=np.random.default_rng(180622)
max_der=0.0
max_identity=0.0
for _ in range(500):
    r=rng.uniform(.51,1.99); t=rng.uniform(.05,2*np.pi-.05)
    z=1-r*np.exp(1j*t); h=1e-6
    numeric=np.angle((1-(r+h)*np.exp(1j*t))/(1-(r-h)*np.exp(1j*t)))/(2*h)
    v=-np.sin(t)/abs(z)**2
    p=min(r,1/r)
    q=2*p*np.sin(t)/(1-2*p*np.cos(t)+p*p)
    max_der=max(max_der,abs(numeric-v)/max(1,abs(v)))
    max_identity=max(max_identity,abs(v+q/(2*r)))
assert max_der<1e-6 and max_identity<1e-9
def phase(z,lam):
    a=1-z[:,None]*lam[None,:]
    return np.prod(a.conj()/a,axis=1)
res=[]
for n in (16,32,64,128):
    # Shift conjugates erase diagonal B in an exact short block when
    # n is divisible by 4, while noncommuting beam factors are included.
    U=np.roll(np.eye(n,dtype=complex),1,axis=0)
    d=np.tile([1,0,0,0],n//4)
    C=np.diag(d); D=np.roll(C,1,axis=0); D=D@D.conj().T
    # Noncommuting rank-one block projectors with period 4.
    v=np.array([1,1j,0,0])/np.sqrt(2)
    Q=np.kron(np.eye(n//4),np.outer(v,v.conj()))
    strengths=[.17+.31j,-.17+.20j,.11j]
    B=sum(b*A/.25 for b,A in zip(strengths,[C,D,Q]))
    A=expm(-B/n)@U
    K=U
    for b,X in zip(strengths,[C,D,Q]): K=expm(-b*X/(n*.25))@K
    rtheta=np.linspace(.000271,2*np.pi+.000271,32768,endpoint=False)
    z=np.exp(1j*rtheta)
    lam=np.linalg.eigvals(K)
    base=np.linalg.eigvals(U)
    g=phase(z,lam)
    # This fixture has shift-commuting residual from Q; physical
    # QE not asserted. Only exact scalar and gauge comparisons.
    ref=np.exp(1j*sum(strengths).imag)*(-1)**n*np.linalg.det(U).conjugate()*z**(-n)
    gbase=phase(z,np.exp(-1j*sum(strengths).imag/n)*base)
    assert np.max(abs(ref-gbase))<1e-8
    # Exact time average for diagonal C,D only; balanced gain/loss product.
    Kd=expm(-strengths[1]*D/(n*.25))@expm(-strengths[0]*C/(n*.25))@U
    gd=phase(z,np.linalg.eigvals(Kd))
    refd=np.exp(1j*(strengths[0]+strengths[1]).imag)*(-1)**n*np.linalg.det(U).conjugate()*z**(-n)
    assert np.max(abs(gd-refd))<1e-6
    res.append(dict(n=n,ordered_product_error_op=float(np.linalg.norm(A-K,2)),diagonal_balanced_max=float(np.max(abs(gd-refd))),noncommuting_fixture_l1=float(np.mean(abs(g-ref)))))
# adversarial mixed radial signs, close total chord length despite all winding change
cross=[]
for n in (16,64,128):
    th=2*np.pi*(np.arange(n)+0.13)/n
    t=np.linspace(.000271,2*np.pi+.000271,65536,endpoint=False)
    z=np.exp(1j*t); lam=np.exp(1j*th)
    delta=0.1/n**2
    l1=np.mean(abs(phase(z,(1+delta)*lam)-phase(z,(1-delta)*lam)))
    cross.append(dict(n=n,total_chord=2*n*delta,L1=float(l1)))
    assert l1<0.2
print(json.dumps(dict(radial_derivative_checks=500,max_derivative_relative=max_der,max_formula_error=max_identity,balanced=res,mixed_radius=cross),indent=2))

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import hashlib,itertools,json,pathlib
import numpy as np
root=pathlib.Path(__file__).resolve().parents[2]
src=root/'stationarity/native_restarted_tangent_captures_curvature_and_weighted_bracket.md'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='a61d20f11c27432edc17227f149a6f00916d0b3001de0f4997452e8a10ae4f62'
rng=np.random.default_rng(20270101)
def random_u(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z)
    return q
def tr(m): return np.trace(m).real
def sq(m): return np.linalg.norm(m)**2
counts=dict(restart=0,ky_fan=0,coarea=0,weighted=0,chord=0,variance=0,adverse=0)
worst=0.
for n in range(2,7):
  for j in range(18):
    d=rng.random(n); d/=d.sum()
    if j%3==0: d[-n//2:]=0; d/=d.sum()
    u=random_u(n); X0=(u*d)@u.conj().T
    g=random_u(n); alpha=10**(-rng.uniform(.01,2.1))
    # A genuinely lazy symmetric random-unitary channel.
    A=(2*np.eye(n*n)+np.kron(g.conj(),g)+np.kron(g.T,g.conj().T))/4
    X=np.linalg.solve(np.eye(n*n)-(1-alpha)*A,alpha*X0.reshape(-1,order='F')).reshape(n,n,order='F')
    X=(X+X.conj().T)/2
    LX=(2*X+g@X@g.conj().T+g.conj().T@X@g)/4
    err=sq(X-alpha*X0-(1-alpha)*LX)**.5
    worst=max(worst,err)
    assert err<1e-10 and abs(tr(X)-1)<1e-10
    counts['restart']+=1
    lam,v=np.linalg.eigh(X); lam=lam[::-1];v=v[:,::-1]
    for k in range(n+1):
      P=v[:,:k]@v[:,:k].conj().T
      assert tr(P@LX)<=tr(P@X)+1e-10
      assert tr(P@X0)>=tr(P@X)-1e-10
      counts['ky_fan']+=1
    for b in [.01,.1,.4,.7,.95]:
      k=np.searchsorted(np.cumsum(lam),1-b)
      assert np.minimum(lam,lam[k]/4).sum()>=b/4-1e-10
      counts['coarea']+=1
for n in range(2,8):
  for j in range(30):
    lam=np.sort(rng.random(n))[::-1];lam/=lam.sum()
    if j%3==0: lam[-1]=0;lam/=lam.sum()
    V=random_u(n); X=(V*lam)@V.conj().T; R=(V*np.sqrt(lam))@V.conj().T
    b=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));b=(b+b.conj().T)/2
    a=.2/(1+np.linalg.norm(b,2))
    t,U=np.linalg.eigh(b); W=(U*np.exp(1j*a*t))@U.conj().T
    delta=sq(b@R-R@b)
    assert delta<=2*sq(W@R@W.conj().T-R)/a**2+1e-10
    counts['chord']+=1
    for s in np.linspace(0,max(lam),10):
      P=V[:,lam>s]@V[:,lam>s].conj().T
      Q=V[:,lam>4*s]@V[:,lam>4*s].conj().T
      assert sq((np.eye(n)-P)@b@Q@R)<=4*delta+1e-10
      counts['weighted']+=1
for n in range(2,7):
  for _ in range(30):
    # Not centered, not Hermitian test; matrix variance estimate uses no such property.
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A=(A+A.conj().T)/2;A/=max(1,np.linalg.norm(A,2))
    B=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    assert sq(A@B-B@A)<=4*sq(B)+1e-10
    counts['variance']+=1
# A scalar overall trace inequality does NOT imply an arbitrary projection dominance.
X0=np.diag([.8,.2]); 
L=lambda X:(X+X[::-1,::-1])/2
alpha=.1
X=alpha*X0+(1-alpha)*np.eye(2)/2
assert tr(np.diag([0,1])@X0)<tr(np.diag([0,1])@X)
assert tr(np.diag([1,0])@X0)>tr(np.diag([1,0])@X)
counts['adverse']+=1
print(json.dumps({'status':'PASS','counts':counts,'max_restart_residual':worst},sort_keys=True))

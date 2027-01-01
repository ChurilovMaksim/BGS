"""Independent bounded finite controls for coherent matrix Kac returns, noncommuting pole jumps, and Poisson trace balance. No stochastic/weak-limit theorem is proved here."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, math
import numpy as np
rng=np.random.default_rng(20270101)
def haar_frame(n,r):
    z=rng.normal(size=(n,r))+1j*rng.normal(size=(n,r))
    q,_=np.linalg.qr(z)
    return q[:,:r]
def herm(n,scale=1.):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return scale*(z+z.conj().T)/(2*np.sqrt(n))
def hs2(x): return float(np.sum(abs(x)**2))
def cayley(y):
    i=np.eye(y.shape[0]); return i-2*np.linalg.inv(i+1j*y)
# Actual fixed-port monitored b_m and two independent telescopes.
num_r=num_g=num_h=num_tomo=0;err_ret=err_trace=err_g=err_op=0.
for n in (5,9,13,17):
 for r in range(1,min(5,n)+1):
  for rep in range(4):
   # Multiplicities and genuine dark spaces in a random eigenbasis.
   groups=[n] if rep==0 else ([2]*(n//2)+([1] if n%2 else []) if rep==1 else ([min(3,n)]+[1]*(n-min(3,n)) if rep==2 else [1]*n))
   eig=np.repeat(np.exp(1j*rng.uniform(-np.pi,np.pi,len(groups))),groups)
   u=haar_frame(n,n);U=(u*eig)@u.conj().T; Us=U.conj().T; v=haar_frame(n,r);P=v@v.conj().T;W=(np.eye(n)-P)@Us
   bright=sum(min(r,k) for k in groups)
   actual_rank=sum(np.linalg.matrix_rank((u.conj().T@v)[sum(groups[:i]):sum(groups[:i+1])],tol=1e-10) for i in range(len(groups)))
   assert actual_rank==bright; num_r+=1
   # resolvent renewal, including matrix multiplication order
   for z in (.12+.17j,.59-.21j,.81+.05j):
    G=v.conj().T@np.linalg.solve(np.eye(n)-z*Us,v);H=2*G-np.eye(r)
    A=np.eye(r)-np.linalg.inv(G);B=z*v.conj().T@Us@np.linalg.solve(np.eye(n)-z*W,v)
    e=max(np.linalg.norm(A-B,ord=2),np.linalg.norm(A-(H-np.eye(r))@np.linalg.inv(H+np.eye(r)),ord=2)); assert e<2e-12;err_g=max(err_g,e);num_g+=1
   # finite telescopes for M=1..40, separate initial-port and full trace
   S=v.copy();T=np.eye(n,dtype=complex);initial=r;loss=0.;trace_loss=0.;sum_surv=0.
   for m in range(1,41):
    b=v.conj().T@Us@S;w=hs2(b);loss+=w;sum_surv+=hs2(S)
    S=W@S;T=W@T
    e=abs(hs2(S)-(initial-loss));ee=abs(n-hs2(T)-sum_surv)
    assert e<1e-10 and ee<1e-10;err_ret=max(err_ret,e);err_trace=max(err_trace,ee);num_h+=1
    assert n-hs2(T)<=bright+1e-9
   if rep==0: assert hs2(S)<1e-20 and abs(n-hs2(T)-r)<1e-10
   # Contraction and Cayley identities for noncommuting finite matrices.
   Y=herm(r);Yp=-((rng.normal(size=(r,r))+1j*rng.normal(size=(r,r)))@np.eye(r));Yp=-Yp@Yp.conj().T
   B=cayley(Y);R=np.linalg.inv(np.eye(r)+1j*Y);Bp=2*R@(1j*Yp)@R
   j=np.trace(B.conj().T@Bp)/1j;rhs=-2*np.trace(np.linalg.solve(np.eye(r)+Y@Y,Yp))
   eo=max(abs(j-rhs),abs(j.imag),np.linalg.norm(B.conj().T@B-np.eye(r)));assert eo<2e-10 and j.real>=-1e-12;err_op=max(err_op,float(eo));num_tomo+=1
# Noncommuting pole: bounded eigenvalues must match kernel-compression, arctan jump rank.
num_poles=0;max_phi=max_kernel=max_jump_slope=0.
for r in (2,3,4,5,7):
 for k in range(1,r+1):
  for rep in range(5):
   u=haar_frame(r,r);vals=rng.uniform(.7,1.8,k);A=(u[:,:k]*vals)@u[:,:k].conj().T;Y0=herm(r,.45);ker=u[:,k:];bounded=np.linalg.eigvalsh(ker.conj().T@Y0@ker) if k<r else np.array([])
   prev=None
   for eps in (1e-2,1e-3,1e-4,1e-5):
    left=np.linalg.eigvalsh(-A/eps+Y0);right=np.linalg.eigvalsh(A/eps+Y0)
    jump=float(np.sum(np.arctan(right))-np.sum(np.arctan(left))); e=abs(jump-np.pi*k)
    # Strictly bounded comparison; leading arctan tail and offdiagonal Schur errors are O(eps), not exact finite jump.
    assert e<=30*r*eps
    if prev is not None:assert e<=prev+1e-10
    prev=e;max_phi=max(max_phi,e);max_jump_slope=max(max_jump_slope,e/eps)
    if k<r:
     em=max(float(np.max(abs(left[k:]-bounded))),float(np.max(abs(right[:-k]-bounded))))
     assert em<=30*r*eps;max_kernel=max(max_kernel,em/eps)
    num_poles+=1
# Independent matrix inner Poisson identity with explicitly noncommuting rank-one factors.
num_poisson=0;max_poisson=0.
for r in (2,3,5):
 for degree in (2,4,7):
  projectors=[]
  for k in range(degree):
   v=haar_frame(r,1);projectors.append(v@v.conj().T)
  poles=rng.uniform(.1,.45,degree)*np.exp(1j*rng.uniform(-np.pi,np.pi,degree))
  def prod(z):
   out=np.broadcast_to(np.eye(r,dtype=complex),(len(z),r,r)).copy()
   for a,P in zip(poles,projectors):
    f=(z-a)/(1-np.conj(a)*z)
    out=out@(np.eye(r)+(f[:,None,None]-1)*P)
   return out
  theta=(np.arange(2048)+.31)*2*np.pi/2048;z=np.exp(1j*theta);B0=prod(z)
  I=np.eye(r);assert np.max(abs(np.einsum('tji,tjk->tik',B0.conj(),B0)-I))<2e-12
  for R in (.23,.61,.89):
   Br=prod(R*z);B2=prod(R*R*z)
   lhs=np.mean(np.sum(abs(Br)**2,axis=(1,2)));rhs=np.real(np.mean(np.sum(B0.conj()*B2,axis=(1,2))))
   e=abs(lhs-rhs);assert e<2e-12;max_poisson=max(max_poisson,float(e));num_poisson+=1
# Exact multiplicity tomography on finite integer configurations.
count_int=0
for _ in range(1000):
 mult=rng.integers(1,9,size=rng.integers(0,20)).tolist();ds=[sum(min(k,r)for k in mult)for r in range(10)]
 for r in range(1,9):
  assert ds[r]-ds[r-1]==sum(k>=r for k in mult)
  assert 2*ds[r]-ds[r-1]-ds[r+1]==sum(k==r for k in mult);count_int+=1
print(json.dumps(dict(scope='Independent finite coherent rank-r return and trace telescopes; noncommuting finite pole and Poisson controls; no analytic limits formalized',frame_cases=num_r,resolvent_cases=num_g,telescope_cases=num_h,derivative_cases=num_tomo,pole_cases=num_poles,poisson_cases=num_poisson,multiplicity_integer_cases=count_int,max_return_error=err_ret,max_trace_error=err_trace,max_resolvent_error=err_g,max_derivative_error=err_op,max_phi_jump_error=max_phi,max_phi_jump_error_over_eps=max_jump_slope,max_kernel_eigenvalue_error_over_eps=max_kernel,max_matrix_poisson_error=max_poisson),sort_keys=True))

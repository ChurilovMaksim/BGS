"""Independent genuine exponential FM001 N=41 proof via Arb/Acb 0.8.0. No bare eigensolver or author module imported."""
from flint import arb,acb,acb_mat,ctx
import json,itertools
ctx.prec=896;n=41;tau=arb(1)/10**80;ii=acb(0,1);N=arb(n)
A=acb_mat(n,n);M=acb_mat(n,n)
def cispi(x):return acb(x.cos_pi(),x.sin_pi())
def rr(x):return (1-(14*x).cos_pi())*(1+(2*x).cos_pi())
roots=[cispi(arb(k)/(4*n)) for k in range(8*n)];pref=roots[n]/(2*N.sqrt())
for j in range(n):
 t=arb(j)/n;r=rr(t)
 A[j,j]=(14*t).cos_pi()+r/10+r*(2*t).sin_pi()/100-arb(1)/10
 for s in (-1,1):
  A[j,(j+s)%n]=rr(t+arb(s)/(2*n)+arb(1)/2)*acb(-3,-4*s)/1000
 for k in range(n):
  M[j,k]=pref*sum(roots[-(3*j*j-2*j*(k+b*n)+3*(k+b*n)**2)%(8*n)] for b in range(4))
H=lambda P:P.conjugate().transpose();u=(A*(ii*n*tau)).exp()*M;omega=(ii*arb(37)/100).exp();h=(u*omega+H(u)*omega.conjugate())/2
def ck(t,k):
 if not t:raise AssertionError(k)
def bound(a,x):return all(abs(z)<arb(x) for z in a.entries())
eye=acb_mat([[int(j==k) for k in range(n)] for j in range(n)])
ck(bound(H(u)*u-eye,'1e-200'),'actual unitary enclosure');ck(bound(u*h-h*u,'1e-200'),'exact U commutes with H');ck(bound(H(A)-A,'1e-200'),'Hermitian physical sparse symbol')
# The actual nonlinear exponential differences from the bare matrix and the linearized surrogate are tested separately.
delta=max(float(abs(z).upper()) for z in (u-M).entries()); ck(delta>1e-82,'physical perturbation must be resolved')
ck(bound(u-(eye+A*(ii*n*tau))*M,'1e-153'),'separate analytic linearization control; not used by eigensolver')
E,R=u.eig(right=True,algorithm='rump',multiple=False,maxiter=5000)
diag=acb_mat(n,n)
for j,z in enumerate(E):diag[j,j]=z
res=u*R-R*diag;ck(all(z.contains(0) for z in res.entries()),'all certified actual physical vector residuals contain zero')
mu=[(omega*z).real for z in E];gap=min(abs(a-b).lower() for a,b in itertools.combinations(mu,2));complexgap=min(abs(a-b).lower() for a,b in itertools.combinations(E,2))
ck(gap>arb('3e-82') and complexgap>=gap,'all 41 projected real parts strictly separated in the actual nonlinear U')
hdiag=acb_mat(n,n)
for j,z in enumerate(mu):hdiag[j,j]=z
ck(all(z.contains(0) for z in (h*R-R*hdiag).entries()),'same 41 actual U rays are exactly the Hermitian projection rays')
rad=max(float(z.rad()) for z in E);vrad=max(float(z.rad()) for z in R.entries());ck(rad<1e-160 and vrad<1e-90,'width suffices for literal splitting')
# The close eigenspaces of M cannot be chosen by diagonalizing the bare operator. U is physically non-scalar on its previously degenerate clusters.
tiny=sum(abs(a-b)<arb('1e-72') for a,b in itertools.combinations(E,2));ck(tiny>0,'close genuine eigenphases actually distinguished')
print(json.dumps(dict(author_proof='24c25dfcaca81d15575e0c93178d6073b63ce16ba92de0f31fc347a6b737e8e9',native_dimension=n,precision_bits=ctx.prec,genuine_U_eigenrays=len(E),pairwise_nonoverlap=820,max_ball_eigenvalue_radius=rad,max_ball_eigenvector_coordinate_radius=vrad,certified_physical_H_gap_lower=float(gap),certified_physical_U_gap_lower=float(complexgap),sub_1e_72_pairs=int(tiny),resolved_native_vs_bare_entry_size=delta,full_vector_residuals_contain_zero=n*n,projected_vector_residuals_contain_zero=n*n),sort_keys=True,indent=2))

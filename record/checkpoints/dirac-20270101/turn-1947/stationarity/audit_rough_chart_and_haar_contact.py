if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import json
from math import pi
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import svdvals
ROUGH='fd63e9f8b4e62d01d56902232612a43e917287797cd9ecfbb096a6c83fd27bd0';HAAR='19780c0ca39d3dbeed2c43f580d259d078f3cd8046d7cc4ae0f866bba0bcc49c'
def f(t,e):return t*np.log(np.e/np.sqrt(t*t+e*e))
def ff(t,e):return .5*(t*t+e*e)*(np.log(np.e/np.sqrt(t*t+e*e))+.5)
def fp(t,e):return np.log(np.e/np.sqrt(t*t+e*e))-t*t/(t*t+e*e)
def q(u,s,e):return 1+.08*f(u,e)*f(s,e)+.06*f(u-.2,e)*f(s+.1,e)
def phase(u,s,e):return u*s+.08*ff(u,e)*ff(s,e)+.06*ff(u-.2,e)*ff(s+.1,e)
def qs(u,s,e):return .08*f(u,e)*fp(s,e)+.06*f(u-.2,e)*fp(s+.1,e)
def rnd_haar(n,r):return np.linalg.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n)))[0]

def main():
 p=Path(__file__).parent.parent;assert sha256((p/'early_kac/packet/signed_rough_chart_gram_bounded_commutator.md').read_bytes()).hexdigest()==ROUGH;assert sha256((p/'generic_signed/out/haar_physical_coincidence_scattering_compact_clock_obstruction.md').read_bytes()).hexdigest()==HAAR
 c=Counter();errors=Counter();r=np.random.default_rng(20270101)
 for K in (8,16,32,64,96):
  e=K**(-.8);s,w=roots_legendre(max(220,5*K));n=max(150,4*K);u,wu=roots_legendre(n);D=phase(u[:,None],s[None,:],e);A=np.sqrt(q(u[:,None],s[None,:],e));assert A.min()>.7
  T=np.sqrt(K)*np.exp(1j*K*D)*np.sqrt(wu[:,None]*w[None,:]);T2=T*A;op=max(svdvals(T)[0],svdvals(T2)[0]);errors['rough_test_operator_max']=max(errors['rough_test_operator_max'],op);assert op<5.;G=T2@T2.conj().T;comm=(u[:,None]-u[None,:])*G;nh=np.linalg.norm(comm);errors['rough_test_comm_HS_max']=max(errors['rough_test_comm_HS_max'],nh);assert nh<6.;c['coarse_rough_Gram']+=1
  # Independently integrate by parts for actual smooth mixed-density family: ratios and their derivative analytic.
  for _ in range(35):
   x,y=r.uniform(-1,1,2);d=x-y
   if abs(d)<1e-4:y+=.025;d=x-y
   def coeff(ss):
    bu=(ff(x,e)-ff(y,e))/d;bv=(ff(x-.2,e)-ff(y-.2,e))/d;b=1+.08*bu*f(ss,e)+.06*bv*f(ss+.1,e);bp=.08*bu*fp(ss,e)+.06*bv*fp(ss+.1,e);qa=q(x,ss,e);qb=q(y,ss,e);a=np.sqrt(qa*qb);ap=.5*a*(qs(x,ss,e)/qa+qs(y,ss,e)/qb);return a/b,ap/b-a*bp/b**2
   ev=np.exp(1j*K*(phase(x,s,e)-phase(y,s,e)));old=d*K*np.dot(w,ev*np.sqrt(q(x,s,e)*q(y,s,e)));rr,dr=coeff(s);end=np.array([-1.,1.]);bnd=(np.exp(1j*K*(phase(x,end,e)-phase(y,end,e)))*coeff(end)[0]);new=(bnd[1]-bnd[0]-np.dot(w,ev*dr))/1j;err=abs(new-old);errors['rough_analytic_IBP']=max(errors['rough_analytic_IBP'],err);assert err<7e-7;c['signed_IBP']+=1
  # Fixed cell Bessel chirp packing with adjacent and far Fourier indices.
  h=K**(-.5);cell=np.arange(-int(1/h),int(1/h)+1)*h;xx,ww=roots_legendre(500);cut=np.maximum(0,(1-xx*xx))**3;P=np.exp(1j*K*phase(h*xx[:,None],cell[None,:],e))*np.sqrt(ww[:,None])*cut[:,None];Gram=P.conj().T@P;bc=np.max(np.sum(abs(Gram),axis=1));assert bc<14;errors['coarse_packet_Bessel_row_max']=max(errors['coarse_packet_Bessel_row_max'],bc);c['coarse_chirp_packing']+=1
 # independent exact symbolic-style substitution for Haar row and conditional overlap formulas
 for n in range(2,151):
  S2=F(2,n+1);S3=F(6,(n+1)*(n+2));S22=F(4*(n+5),(n+1)*(n+2)*(n+3));var=S22-S2*S2;varTotal=n*var+n*(n-1)*F(2,n*(n-1))*var;Ediag=S22;Eoff=(1-S2-2*S3+2*S22)/(n*(n-1));T2=n*Ediag+n*(n-1)*Eoff-1
  assert n*S2-1==F(n-1,n+1);assert varTotal==F(4*(n-1),(n+1)**2*(n+3));assert T2==F(2*(n-1)*(n+4),(n+1)*(n+2)*(n+3));c['exact_Haar_row_moments']+=3
 for n in (3,5,7,9):
  for case in range(6):
   V=rnd_haar(n,r);lam=np.exp(2j*pi*r.uniform(0,1,n));U=V@np.diag(lam)@V.conj().T;W=np.kron(U,U.conj());idx=np.arange(n)*(n+1);rest=np.setdiff1d(np.arange(n*n),idx);J=np.ones((n,n))/n;B=abs(V)**2@(abs(V)**2).T;z=.7*np.exp(.3j);H=np.linalg.inv(np.eye(n*n)-z*W)[idx[:,None],idx];d=1/(1-z*lam[:,None]*lam.conj()[None,:]);d0=1/(1-z);H2=np.empty_like(H)
   for x in range(n):
    v=V[x];Kv=d*v[:,None]*v.conj()[None,:];assert abs(np.trace(Kv)-d0)<2e-13
    for y in range(n):H2[x,y]=V[y].conj()@Kv@V[y];c['exact_resolvent_row_rep']+=1
   assert max(abs((H-H2).ravel()))<5e-14 and max(abs((H@J-d0*J).ravel()))<5e-14;assert np.min(np.linalg.eigvalsh(B-J))>-1e-12;c['resolved_identity_block']+=1
   # exact complementary determinant / log ratio at same z and angular direction
   det1=np.linalg.det(H);det2=np.linalg.det(np.eye(len(rest))-z*W[rest[:,None],rest])/np.linalg.det(np.eye(n*n)-z*W);err=abs(det1-det2);errors['Haar_det_complement']=max(errors['Haar_det_complement'],err);assert err<3e-11;c['contact_log_det']+=1
   for a in (.013,.08,.28,.7):
    zr=np.exp(-a/n+1j*.75*a/n);H=np.linalg.inv(np.eye(n*n)-zr*W)[idx[:,None],idx];R0=(H+H.conj().T)/2;bound=(np.eye(n)+n/(2*a)*B)/2;assert min(np.linalg.eigvalsh(R0-bound))>=-1e-9;assert abs(np.linalg.det(H))+1e-10>=np.linalg.det(R0).real;c['stationary_Gram_floor']+=1
 print(json.dumps({'status':'PASS','rough_source':ROUGH,'Haar_source':HAAR,'counts':dict(c),'max_errors':dict(errors)},sort_keys=True))
if __name__=='__main__':main()

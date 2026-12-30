"""Independent finite-inner determinant Parseval, Poisson radial, mixed-density and signed inverse tests."""
import numpy as np,json
from collections import Counter
rng=np.random.default_rng(744203);cnt=Counter();errors=Counter();example=[]
M=16384; x=(np.arange(M)+.314)*2*np.pi/M; z=np.exp(1j*x)
gn,gw=np.polynomial.legendre.leggauss(20)
def rho(al,r,x):
 n=len(al); h=r/n; w=np.exp(-h)
 return np.sum(-np.expm1(-2*h)/(abs(1-w*np.exp(1j*(x[:,None]-al)))**2),axis=1)/n
def bla(z,al,r):
 a=np.ones(len(z),dtype=complex)
 for t in al:
  f=z*np.exp(-1j*t);a*=((r-f)/(1-r*f))
 return a
for n in [3,5,8,11]:
 for typ in ['regular','confluent','mixed']:
  al=2*np.pi*np.arange(n)/n if typ=='regular' else np.zeros(n) if typ=='confluent' else rng.uniform(-np.pi,np.pi,n)
  if typ=='mixed' and n>3:al[1]=al[0]
  prev={u:0 for u in [.72,1.,1.4]}
  for beta in [2.,5.,12.]:
   r=np.exp(-beta/(2*n)); coeff=np.fft.fft(bla(z,al,r))/M
   exactmass=np.sum(abs(coeff)**2);assert abs(exactmass-1)<1e-12
   for A in [.43,.91]:
    lhs=np.sum(abs(coeff)**2*np.exp(-A*np.arange(M)/n))
    radial=np.mean(abs(bla(np.exp(-A/(2*n))*z,al,r))**2)
    # Independent quadrature of the whole same-origin density history, not exp of independent means.
    integ=0.
    for yi,wi in zip(gn,gw):
      h=(beta+yi*A)/2
      integ+=wi*A/2*rho(al,h,x[::8])
    real=np.mean(np.exp(-integ));er=abs(lhs-real);errors['direct_symmetric_Laplace']=max(errors['direct_symmetric_Laplace'],er)
    assert abs(lhs-radial)<6e-13 and er<2e-10
    cnt['true_inner_Parseval_vs_common_origin_integral']+=1
    cen=np.exp(-A*rho(al,beta/2,x[::8])).mean();assert abs(lhs-cen)<=2*A*A/(np.pi*beta)+3e-12
    cnt['frozen_density_L1_height_bound']+=1;cnt['extraneous_constant_mode_negative']+=int(abs(real-np.exp(-A)*radial)>.001)
   for u in prev:
    cur=np.minimum(u,rho(al,u*beta/2,x)).mean();assert prev[u]<=cur+3e-10 and cur<=min(u,1)+5e-10;prev[u]=cur;cnt['dimension_free_clipped_monotonicity']+=1
  # Signed smaller-radius deconvolution on periodic Fourier modes, using a bounded tapered cutoff.
  r0=4.;f0=rho(al,r0,x);tht=np.fft.fftfreq(M)*M
  for u in [.4,.8,1.3]:
   target=rho(al,r0*u,x);L=3;gap=r0*abs(tht)/n
   cutoff=np.maximum(0.,np.minimum(1.,2-gap/L));H=np.exp((1-u)*np.minimum(gap,2*L))*cutoff
   res=np.fft.ifft(np.fft.fft(f0)*H).real;expected=np.fft.ifft(np.fft.fft(target)*cutoff).real
   er=np.max(abs(res-expected));errors['signed_deconvolution']=max(errors['signed_deconvolution'],er);assert er<8e-12
   cnt['smaller_radius_signed_filter']+=1;cnt['backward_kernel_is_not_Markov']+=int(np.min(np.fft.ifft(H).real)<-1e-6 and u<1)
# Genuine common-origin noncommutation: N coincident input points, late width vs escape at a fixed width.
for n in [100,10000,100000000]:
 r=4.;h=r/n;v=-np.expm1(-2*h)/abs(1-np.exp(-h+1j*x))**2
 h2=np.log(n)*3.; vv=-np.expm1(-2*h2)/abs(1-np.exp(-h2+1j*x))**2
 if n==100000000:assert np.minimum(v,1).mean()<.003
 assert np.minimum(vv,1).mean()>.99999;example.append([n,float(np.minimum(v,1).mean()),float(np.minimum(vv,1).mean())]);cnt['noncommuting_broadening_schedule']+=1
xx=np.linspace(1.25,1.75,20001);w=16*np.maximum(0,1-4*abs(xx-1.5))**2
for law in [[.8,1.2],[0,2],[0,.5,1.25],[1,1],[.5,1.5],[1.25,.75]]:
 aa=np.array(law);ro=aa.mean();response=np.trapezoid(w*np.minimum(xx[:,None],aa).mean(axis=1),xx)-4
 d=-4/3-8/3*(1-ro)-np.trapezoid(w*np.maximum(0,aa-xx[:,None]).mean(axis=1),xx)
 assert abs(response-d)<4e-8;cnt['entire_canonical_deficit']=cnt['entire_canonical_deficit']+1
 if np.max(aa)<=1.25 and abs(ro-1)<1e-14 and np.std(aa)>.01:cnt['canonical_saturation_nonconstant_I_negative']+=1
print(json.dumps({'status':'PASS','checks':dict(cnt),'errors':dict(errors),'noncommuting_example':example,
  'scope':'finite deterministic rational-inner coefficients vs same-origin true Cauchy shapes, signed inversion and bad joint limits; no microscopic unheated conclusion'},indent=2))

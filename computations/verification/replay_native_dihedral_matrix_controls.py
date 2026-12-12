#!/usr/bin/env python3
"""Independent classical pseudospectral rank-two control, original small finite dihedral enumeration, exact determinant coefficients. Uncertified float controls only."""
import numpy as np,json
from math import pi
from itertools import product
from replay_native_dihedral_resonance import physical,ck
def classical(n):
 q=np.arange(n)/n;f=np.fft.fftfreq(n,1/n);C=(-3-4j)/1000*(1+np.cos(14*pi*q))*(1-np.cos(2*pi*q))
 def D(v,j):return 3*j*v/4-np.fft.ifft(f*np.fft.fft(v))
 v1=D(C,1);v2=D(C*v1/2,2);v3=D(C*(v2+v1**2/2)/3,3);v4=D(C*(v3+v1*v2+v1**3/6)/4,4)
 M=8*(2*pi)**4*np.real(v4[:,None]*np.exp(2j*pi*(q[None,:]-3*q[:,None])))/n;u=np.linalg.eigvals(M);z=sorted(u,key=abs,reverse=True);a,b,e,_=physical();A=complex(*[float(x) for x in a])*(2*pi)**4;B=complex(*[float(x) for x in b])*(2*pi)**4;mu=B.real+1j*np.sqrt(B.imag**2-abs(A)**2);p=max(z[:2],key=lambda t:t.imag)
 ck(abs(p-mu)<5e-13 and abs(z[2])<5e-13,'twice-independent physical polynomial spectral kernel versus analytic two-dimensional row projection')
 ck(abs(np.trace(M@M)-float(e)*pi**8)<2e-17,'signed eighth-power coefficient via gridded native D4 kernel')
 return dict(N=n,nonzero_mu_plus=[float(f'{p.real:.13g}'),float(f'{p.imag:.13g}')],max_other_grid_eigenvalue=float(f'{abs(z[2]):.4g}'),absolute_primary_error=float(f'{abs(p-mu):.4g}'))
def U0(n,t):
 x=np.arange(n);i,j=np.meshgrid(x,x,indexing='ij');P=(3*i*i-2*i*j+3*j*j)%n;M=np.exp(2j*pi*((-pow(8,-1,n)*P)%n)/n)/np.sqrt(n);q=x/n;rr=lambda q:(1-np.cos(14*pi*q))*(1+np.cos(2*pi*q));V=np.cos(14*pi*q)+rr(q)*(.1+np.sin(2*pi*q)/100)-.1
 A=np.diag(V.astype(complex));a=(-3-4j)/1000*rr(q+(1+1/n)/2);A[x,(x+1)%n]+=a;A[(x+1)%n,x]+=a.conjugate()
 d,v=np.linalg.eigh(A);return (v*np.exp(1j*n*t*d))@v.conj().T@M
def orbit(U,m):
 n=len(U);P=abs(U)**2;Q=U*U.T.conjugate();q=P.max();d=0.;rv=0j;groups={};cnt=0
 for a in product(range(n),repeat=m):
  amp=complex(np.prod([U[a[j],a[(j+1)%m]] for j in range(m)]));b=a[::-1];ampR=complex(np.prod([U[b[j],b[(j+1)%m]] for j in range(m)]));cyc={a[j:]+a[:j] for j in range(m)};rev={b[j:]+b[:j] for j in range(m)};d+=len(cyc)*abs(amp)**2
  if cyc.isdisjoint(rev):rv+=len(rev)*amp*ampR.conjugate()
  key=min(cyc|rev);groups[key]=groups.get(key,0j)+amp;cnt+=1
 independently=sum(abs(v)**2 for v in groups.values());pt=np.trace(np.linalg.matrix_power(P,m));qt=np.trace(np.linalg.matrix_power(Q,m))
 ck(abs(independently-(d+rv))<2e-10,'actual dihedral-family duplicate removal versus independent full orbit squaring')
 ck(abs(d/m-pt)<m*n*q**(m/2)+1e-10 and abs(rv/m-qt)<2*m*n*q**(m//2)+1e-10,'native finite rotation and reflection error inequalities')
 return dict(N=n,m=m,rooted_words=cnt,dihedral_orbits=len(groups),absolute_independent_orbit_discrepancy=float(f'{abs(independently-(d+rv)):.3g}'))
def short(U):
 P=abs(U)**2;Q=U*U.T.conjugate();err=max(abs(np.trace(P)-np.trace(Q)),abs(np.trace(P@P)-np.trace(Q@Q)),np.max(abs(Q-Q.conjugate().T)))
 # Direct determinant versus its order-two complex Taylor coefficient at the origin, exact by permutation multilinearity/numerical complex interpolation.
 z,w=.7+.2j,-.4+.3j;A=z*P+w*Q;d=len(U)+1;xs=np.exp(2j*pi*np.arange(d)/d);values=[np.linalg.det(np.eye(len(U))+x*A) for x in xs];coeff=np.fft.fft(values)/d
 err=max(err,abs(coeff[1]-np.trace(A)),abs(coeff[2]-(np.trace(A)**2-np.trace(A@A))/2));ck(err<2e-12,'native finite mixed determinant coefficient/trace orientation')
 return err
def probe(U):
 n=len(U);Q=U*U.T.conjugate();d=np.trace(Q).real;c=np.sum(abs(Q)**2)-np.sum(abs(np.diag(Q))**2);Z=[]
 for h in product((1,1j,-1,-1j),repeat=n-1):
  x=np.array((1,)+h);z=np.vdot(x,Q@x);ck(abs(z.imag)<2e-13,'true Hermitian reverse meter physical sign');Z.append(z.real)
 ck(abs(np.mean(Z)-d)<2e-13 and abs(np.var(Z)-c)<2e-13,'full exact fourth-root probes reproduce offdiagonal variance')
 import scipy.linalg as la
 S,V=la.schur(U,output='complex');a=np.angle(np.diag(S))/(2*np.pi);rounded=V@np.diag(np.exp(2j*np.pi*np.rint(n*a)/n))@V.conjugate().T;dU=np.linalg.norm(rounded-U,2);ck(dU<=np.pi/n+1e-13 and np.linalg.norm(np.linalg.matrix_power(rounded,n)-np.eye(n))<1e-12,'spectral-rounding comparator displacement and exact-clock return')
 return dict(N=n,phase_only_samples=len(Z),finite_probe_mean=round(d,10),finite_probe_variance=round(float(c),10),rounding_operator_norm=round(float(dU),10))
def main():
 ors=[];worst=0;probes=[]
 for n,ms in [(3,[3,4,5,7,8]),(5,[3,4,5,6]),(7,[3,4])]:
  U=U0(n,.051);ors+= [orbit(U,m) for m in ms]
  worst=max(worst,short(U),short(U0(n,1e-80)));probes.append(probe(U))
 return dict(scope='exact quoted analytic inequalities are separately proven; numerical controls are native D4 Taylor-kernel FFT/eigensolve, finite true U at stress .051 for multiplicities and small literal for determinant, not huge-N fixed-pin quantum resonance detection',classical_grids=[classical(n) for n in (97,129,161)],true_finite_dihedral=ors,phase_probe_and_rounding=probes,total_rooted_words=sum(r['rooted_words'] for r in ors),max_forward_reverse_determinant_algebra_error=float(f'{worst:.3g}'))
if __name__=='__main__':print(json.dumps(main(),indent=2))

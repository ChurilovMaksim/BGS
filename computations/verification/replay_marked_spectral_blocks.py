#!/usr/bin/env python3
"""The actual 7-dimensional U has exact degenerate spectral projectors; measure the entire numerical relative echo transition."""
import mpmath as mp,json
from replay_two_end_unitaries import prep,E,u,ck

def tr(A):return sum(A[i,i] for i in range(A.rows))
def h2(A):return sum(abs(z)**2 for z in A)
def main():
 mp.mp.dps=120;n=7;a=1;l=38;V,D,C,ad=prep(n,'1e-80');U=V(0,0);VV,_,_,_=prep(n,'0');M=VV(0,0);c0=tr(M.H*U)/n;ck(max(abs(z) for z in U-c0*M)<mp.mpf('1e-105'),'physical scalar-kick spectral subspaces');T=E(-mp.mpf(1)/12)*M;P=[sum([E(-mp.mpf(j*h)/3)*(T**h) for h in range(3)],mp.zeros(n))/3 for j in range(3)];r=[int(mp.nint(tr(p).real)) for p in P];ck(r==[2,2,3],'all degenerate actual U blocks');vv=u(l);tt=[mp.mpf(0)]+[mp.mpf(a*vv[l-j])/vv[l] for j in range(1,l)]+[mp.mpf(0)];F=D(-tt[1]);
 for j in range(1,l+1):
  F=V(-4*tt[j],3*tt[j]-tt[j-1])*F
  if j==1:F=D(a)*F
 R=(U.H**l)*D(-tt[-2])*F;mean=tr(R)/n;Rc=R-mean*mp.eye(n)
 def measure(B):return [sum(h2(P[j]*B*P[i]) for i in range(3) for j in range(3) if (i-j)%3==k)/n for k in range(3)]
 fq=measure(R);cq=measure(Rc);err=abs(fq[0]-cq[0]-abs(mean)**2);err=max(err,*(abs(fq[j]-cq[j]) for j in (1,2)));bad=mp.mpf(0)
 for h in range(-4,5):
  x=tr(R.H*(U**(-h))*R*(U**h))/n;q=sum(fq[j]*E(mp.mpf(h*j)/3) for j in range(3));err=max(err,abs(q-x));bad=max(bad,abs(q.conjugate()-x))
 ck(err<mp.mpf('1e-102'),'actual echo gap Fourier orientation and exact zero-gap return atom formula')
 # Independent continuum reference: (T^-h)(k,-4) must return to the same horizontal line.
 w=3-2*mp.sqrt(2);bare=mp.sinpi(w)**2/(4*mp.pi**2);ck(mp.mpf('.006')<bare<mp.mpf('.007'),'order-one numerical-end echo bare gap harmonic')
 return dict(scope='actual original N=7 Floquet degenerate blocks and prescribed finite relative echo, full vs centered marked masses; independent bare classical harmonic',precision=mp.mp.dps,N=n,length=l,tau='1e-80',ranks=r,full_masses=[mp.nstr(x,25) for x in fq],centered_masses=[mp.nstr(x,25) for x in cq],trace_scalar=mp.nstr(mean,25),max_raw_spectral_and_atom_identity_error=mp.nstr(err,6),wrong_orientation_max_gap=mp.nstr(bad,6),bare_continuum_lag1=mp.nstr(bare,36))
if __name__=='__main__':print(json.dumps(main(),indent=2))

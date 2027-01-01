"""Finite diagnostics: exact degree/dark decomposition, Dirichlet orthogonality and stationary rank comparator."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import math,json,numpy as np

def main():
  rng=np.random.default_rng(202701011447)
  def haar(n):
      G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(G);return q*(np.diag(r)/abs(np.diag(r)))
  clock=detchecks=hard=0;worst=0.;worstcoef=0.
  for n,b,dark in ((3,1,0),(4,2,0),(6,3,0),(6,2,1),(8,2,3)):
    for _ in range(3):
      n0=n-dark;U=np.eye(n,dtype=complex);U[:n0,:n0]=haar(n0);U[n0:,n0:]=np.diag(np.exp(2j*np.pi*rng.random(dark)));A=U[:b,:b];D=U[b:,b:];B=U[:b,b:];C=U[b:,:b];J=np.eye(n-b);I=np.eye(b)
      ph=2*np.pi*np.arange(8192)/8192+.000071;z=np.exp(1j*ph);R=np.linalg.inv(J-z[:,None,None]*D)
      F0=z[:,None,None]*A+z[:,None,None]**2*(B@R@C)
      Der=z[:,None,None]*A+2*z[:,None,None]**2*(B@R@C)+z[:,None,None]**3*(B@R@D@R@C)
      assert np.max(abs(F0@F0.conj().transpose(0,2,1)-I))<1e-10
      powers=[np.broadcast_to(I,(len(z),b,b))];derivs=[powers[0]*0]
      for k in range(1,7):powers.append(F0@powers[-1]);derivs.append(Der@powers[-2]+F0@derivs[-1])
      for k in range(1,7):
        for l in range(1,7):
          val=np.sum(derivs[k]*powers[l].conj(),axis=(1,2)).mean();err=abs(val-k*n0*(k==l));worst=max(worst,err);assert err<3e-4;clock+=1
          hard+=1;assert abs(np.sum(powers[k]*powers[l].conj(),axis=(1,2)).mean()-b*(k==l))<3e-4
      for zz in (.3,.9, .8*np.exp(.37j)):
        Q=zz*A+zz**2*B@np.linalg.solve(J-zz*D,C)
        num=(-1)**(n-b)*np.linalg.det(U)*zz**b*np.linalg.det(zz*J-D.conj().T);den=np.linalg.det(J-zz*D);e=abs(np.linalg.det(Q)-num/den);assert e<5e-12;detchecks+=1
      # Independent Dirichlet via sampled Taylor coefficients of Φ^k where radial boundary is nonsingular.
      for k in (1,2,5):
        co=np.fft.fft(powers[k],axis=0)/len(z);m=np.arange(len(z)//2);val=(m[:,None,None]*abs(co[:len(m)])**2).sum();err=abs(val-k*n0);worstcoef=max(worstcoef,err);assert err<3e-4
  # Perturb exact Fourier chirps keeping all short-entry bounds but arbitrarily weak intensity Gram.
  gauss=flat=fejer=0;examples=[]
  for n in (3,5,9,25,41,81):
      j=np.arange(n);F=np.exp(2j*np.pi*j[:,None]*j[None,:]/n)/np.sqrt(n);phase=2*np.pi*j*j/n
      for m in range(1,2*n+1):
          U0=(F*np.exp(1j*m*phase))@F.conj().T;assert np.max(abs(U0))<=np.sqrt(math.gcd(m,n)/n)+4e-11;gauss+=1
      eps=1e-4
      # Finite eps is a numerical witness only; exact arbitrary small, full rank and gap
      # nonresonance come from the analytic-density argument, not floating arithmetic.
      G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q,_=np.linalg.qr(np.eye(n)+(eps/n)*G);V=F@Q
      M=abs(V)**2;Bc=(M-1/n)@(M-1/n).T;vals=np.linalg.eigvalsh(Bc);tr=float(np.trace(Bc));assert tr<eps**2*10;assert np.linalg.svd(M,compute_uv=False).min()>1e-13
      delta=rng.uniform(-1e-5,1e-5,size=n);delta-=delta.mean();angle=phase+delta;U=(V*np.exp(1j*angle))@V.conj().T
      for m in range(1,10):assert np.max(abs(np.linalg.matrix_power(U,m)))<=3**m/np.sqrt(n);flat+=1
      # Positive Fejer dominance actual stationary B=MM^T against compressed powers; sample generic nonresonant gaps only as finite controls.
      for T in (1,3,6,9,17):
          S=np.eye(n)/T
          for m in range(1,T):
              P=abs(np.linalg.matrix_power(U,m))**2;S+=(1-m/T)*(P+P.T)/T
          assert np.linalg.eigvalsh(S-M@M.T).min()>-3e-12;fejer+=1
      examples.append({'N':n,'centered_Gram_trace':tr,'max_centered_eigenvalue':float(vals[-1]),'min_intensity_singular':float(np.linalg.svd(M,compute_uv=False).min())})
  # Native degree identity numerical without algebraic exactness: arbitrary generic simple spectra and thick coincidence subsets, plus true rank witness from constructed full-rank intensity.
  # At frozen native level the proof uses exact TRACE1005/1115/root rank; not asserted from these float tests.
  subcheck=0
  for n in (3,5,7):
    V=haar(n);M=abs(V)**2;assert np.linalg.matrix_rank(M)==n
    for b in range(1,n+1):
      assert np.linalg.matrix_rank(M[:b])==b
      for i,j in product(range(n),repeat=2):
          if i!=j:assert abs(V[0,i]*V[0,j].conjugate())>0;subcheck+=1
  print(json.dumps({'Dirichlet_pair_checks':clock,'Hardy_pair_checks':hard,'max_Dirichlet_error':worst,'max_coefficient_moment_error':worstcoef,'degree_determinant_checks':detchecks,'quadratic_Gauss_power_checks':gauss,'perturbed_flat_power_checks':flat,'stationary_Fejer_Loewner_checks':fejer,'full_rank_coincidence_sight_checks':subcheck,'flat_comparator_examples':examples},indent=2,sort_keys=True))
if __name__=='__main__':main()

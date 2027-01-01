"""Exploratory finite Haar canonical contact benchmark; not a certified asymptotic.
Recover signed log coefficients using real angular log determinant and exact radius calibration.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math,json,numpy as np

def main():
  rng=np.random.default_rng(20270101);summary=[]
  for n,samples in ((3,180),(5,180),(9,120),(17,80),(25,40),(41,24)):
    a=1.5;r=math.exp(-a/n);M=math.ceil(30*n/a);L=1
    while L<4*M:L*=2
    idx=np.arange(max(1,math.ceil(1.25*n)),math.floor(1.75*n)+1);weights=16*np.maximum(0,1-4*abs(idx/n-1.5))**2
    zvals=[];directerr=[]
    for _ in range(samples):
      G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U,T=np.linalg.qr(G);U*=np.diag(T)/abs(np.diag(T));A=np.zeros((L,n,n),complex);A[0]=np.eye(n);V=np.eye(n,dtype=complex);tr=[]
      for m in range(1,M+1):
          V=U@V;A[m]=r**m*abs(V)**2
          if m<=idx[-1]:tr.append(abs(np.trace(V))**2)
      H=np.fft.ifft(A,axis=0)*L
      # Factor the exact known identity direction is optional: logdet of the full H is stable here.
      phases,re=np.linalg.slogdet(H);gm=2*np.fft.fft(re).real/L
      recovered=gm[idx]/r**idx*idx;contact=float(weights@recovered/n**2);full=float(weights@np.array(tr)[idx-1]/n**2);zvals.append((contact,full))
      if n<=5 and len(zvals)<=10:
           W=np.kron(U,U.conj());ids=np.flatnonzero([i//n!=i%n for i in range(n*n)]);C=W[np.ix_(ids,ids)];lam=np.linalg.eigvals(C)
           chk=np.asarray([tr[m-1]-np.sum(lam**m).real for m in idx]);err=float(np.max(abs(chk-recovered)));directerr.append(err);assert err<3e-8
    v=np.array(zvals);mean=v.mean(axis=0);se=v.std(axis=0,ddof=1)/math.sqrt(samples)
    summary.append({'N':n,'samples':samples,'signed_contact_mean':float(mean[0]),'signed_contact_SE':float(se[0]),'full_mean':float(mean[1]),'full_SE':float(se[1]),'exact_full_reference':float(weights@np.minimum(idx,n)/n**2),'max_direct_compression_coefficient_error':max(directerr) if directerr else None,'radial_cut_power_bound':r**(M+1)/(1-r)})
    print(json.dumps(summary[-1]),flush=True)
if __name__=='__main__':main()

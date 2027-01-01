"""Finite prime-field counterparts of the periodic quadratic comparator; diagonal bound."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math,json,numpy as np
from collections import Counter

def main():
 rng=np.random.default_rng(202701011813);counts=Counter();worst=0.
 for p,H in ((11,5),(31,5),(43,7),(71,7),(101,5)):
    alpha=next(a for a in range(2,p) if pow(a,H,p)==1 and all(pow(a,j,p)!=1 for j in range(1,H)))
    x=np.arange(p);F=np.exp(2j*np.pi*x[:,None]*x/p)/np.sqrt(p);K=np.diag(np.exp(2j*np.pi*(x*x%p)/p));V=F@K;diags=[]
    for m in range(H):
        I=np.zeros((p,p),complex);I[(pow(alpha,m,p)*x)%p,x]=1;U=V@I@V.conj().T
        if m:assert np.max(abs(abs(U)-p**-.5))<1e-10;counts['flat_entries']+=p*p
        diags.append(np.diag(U))
    D=np.array([np.outer(z,z.conj()).reshape(-1) for z in diags]);E=D.mean(axis=0).real
    assert E.min()>=1/H-1/p-1e-10;counts['stationary_diagonal_lower']+=p*p
    for a in (.1,.9,4.):
        vals=1/(1+(a*p)**2*np.sin(np.pi*np.arange(H)/H)**2);coef=np.fft.fft(vals)/H;B=(coef@D).real
        assert np.min(B-E)>-1e-10;counts['positive_diagonal_lower']+=p*p
        for _ in range(9):
            d=rng.uniform(0,1,size=p*p);z=float(d@B);bound=(1/H-1/p)*d.sum();assert z>=bound-1e-9;counts['soft_aperture_traces']+=1
    worst=max(worst,float(np.max(abs(D.mean(axis=0).imag))))
 print(json.dumps({'status':'PASS','counts':dict(counts),'max_stationary_diag_imag':worst},sort_keys=True))
if __name__=='__main__':main()

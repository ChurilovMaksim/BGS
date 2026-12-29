if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite numeric fixtures for the analytic Wiener inequality, not native orbit simulation."""
import json
from pathlib import Path
import numpy as np


def main():
    rows=[]
    for S in (1, 4, 16, 64, 256, 1024, 4096):
        # Large FFT avoids alias from omitted positive-frequency coefficients.
        K=1 << int(np.ceil(np.log2(8*S+256*np.sqrt(S)+256)))
        t=2*np.pi*np.arange(K)/K
        z=np.exp(1j*t)
        p=np.exp(S*(z*z-1))
        for ratio in (-2.,-1.,-.125,0.,.125,.75,1.,2.):
            u=ratio*np.sqrt(S)
            h=np.exp(1j*u*z)-np.cos(u)-1j*z*np.sin(u)
            hp=-u*z*np.exp(1j*u*z)+z*np.sin(u)
            f=p*h
            D=2*S*(z*z-1)*f-1j*p*hp
            coeff=np.fft.fft(f)/K
            j=np.arange(K)
            # Tiny negative-frequency leakage is a numerical-resolution check.
            assert np.sum(np.abs(coeff[K//2:])) < 2e-8
            l1=float(np.sum(np.abs(coeff[:K//2])))
            l2=float(np.linalg.norm(f)/np.sqrt(K))
            dl2=float(np.linalg.norm(D)/np.sqrt(K))
            scale=1+abs(u)
            q1=l1*np.sqrt(S)/scale
            q2=l2*S**.75/scale
            q3=dl2*S**.25/scale
            q4=float(np.max(np.abs(coeff[:K//2])))*S/scale
            assert q4 < 20
            assert float(np.max(np.abs(coeff[:K//2]))) <= float(np.mean(np.abs(f)))+1e-10
            assert np.isfinite(q1+q2+q3)
            assert q1<20 and q2<20 and q3<30
            # Verify Parseval and the centered derivative with the FFT coefficients.
            pred=float(np.linalg.norm((j[:K//2]-2*S)*coeff[:K//2]))
            assert abs(dl2-pred) < 1e-7*max(1.,dl2)
            wt=1+(j[:K//2]-2*S)**2/S
            rhs=np.sqrt(np.sum(1/wt)*np.sum(wt*np.abs(coeff[:K//2])**2))
            assert l1 <= rhs + 1e-8
            # Direct Poisson profile of parity sectors via FFT coefficient evaluation.
            actual=np.fft.fft(p*np.exp(1j*u*z))/K
            approx=np.fft.fft(p*(np.cos(u)+1j*z*np.sin(u)))/K
            assert abs(np.sum(np.abs(actual-approx))-l1) < 3e-8
            rows.append({'S':S,'u_over_sqrtS':ratio,'fft_length':K,'scaled_l1':q1,'scaled_l2':q2,'scaled_centered_derivative_l2':q3,'scaled_max_coefficient':q4})
    result={'case_count':len(rows),'max_scaled_l1':max(r['scaled_l1'] for r in rows),'max_scaled_l2':max(r['scaled_l2'] for r in rows),'max_scaled_centered_derivative_l2':max(r['scaled_centered_derivative_l2'] for r in rows),'max_scaled_max_coefficient':max(r['scaled_max_coefficient'] for r in rows),'scope':'finite FFT controls for analytic lemma only','cases':rows}
    print(json.dumps({k:v for k,v in result.items() if k!='cases'},indent=2))


if __name__=='__main__':
    main()

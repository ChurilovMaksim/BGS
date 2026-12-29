if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite coherent-frame, exact strip and Schur controls; not a long-time native orbit simulation."""
import json
from pathlib import Path
import numpy as np


def gaussian(N):
    j=np.arange(N,dtype=float)
    a=sum(np.exp(-np.pi*(j+ell*N)**2/N) for ell in range(-3,4))
    return a/np.linalg.norm(a)


def main():
    strip=[]
    for N in (41,1681,68921):
        g=gaussian(N)
        diag=g*g
        assert abs(float(diag.sum())-1)<1e-12
        qop=float(diag.max())
        assert qop*np.sqrt(N)<2
        # Exact diagonal of the full momentum row of AW coherent translates.
        tn=abs(1-diag[0])+float(diag[1:].sum())
        assert abs(tn-2*(1-diag[0]))<1e-12
        strip.append({'N':N,'AW_op_times_sqrtN':qop*np.sqrt(N),'Weyl_AW_trace_distance':tn})
    N=41
    g=gaussian(N)
    j=np.arange(N)
    frame=np.zeros((N,N),complex)
    row=np.zeros_like(frame)
    for a in range(N):
        for b in range(N):
            v=np.roll(g,-a)*np.exp(2j*np.pi*b*j/N)
            effect=np.outer(v,v.conj())/N
            frame+=effect
            if a==0: row+=effect
    assert np.linalg.norm(frame-np.eye(N),ord=2)<1e-12
    assert np.linalg.norm(row-np.diag(g*g),ord=2)<1e-12
    # Curvilinear thin-strip lattice fixtures; Gaussian overlap shell bound.
    curved=[]
    for N in (41,1681):
        stable=np.arange(N)/N-.5
        for slope in (.1,.37,.71):
            curve=slope*stable+.08*stable*stable
            xs=[]
            for j,s in enumerate(stable):
                center=curve[j]
                qmid=int(round((center+.5)*N))
                for i in range(qmid-2,qmid+3):
                    if 0<=i<N and abs(i/N-.5-center)<=1.2/N and abs(s)<.25:
                        xs.append((i/N-.5,s))
            pts=np.array(xs)
            assert len(pts)<4*N
            test=pts[::max(1,len(pts)//30)]
            mx=0.
            for z in test:
                row=float(np.exp(-.4*N*np.sum((pts-z)**2,axis=1)).sum())
                mx=max(mx,row/np.sqrt(N))
            assert mx<10
            curved.append({'N':N,'slope':slope,'center_count':len(pts),'max_scaled_Gaussian_row':mx})
    # Deterministic finite singular-value contraction and positive comparison.
    rng=np.random.default_rng(20261229)
    singular_cases=0
    for N in (8,16,24):
        for _ in range(10):
            x=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
            q,_=np.linalg.qr(x)
            eig=np.linspace(0,1,N)
            C=(q*eig)@q.conj().T
            E=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
            E*=.02/np.linalg.norm(E,ord=2)
            K=C+E
            s=np.linalg.svd(K,compute_uv=False)
            assert np.all(s<=eig[::-1]+.0200000001)
            L=(q*np.linspace(0,1,N))@q.conj().T
            assert np.all(np.linalg.svd(L@K,compute_uv=False)<=s+1e-10)
            singular_cases+=1
    out={'strip_fixtures':strip,'exact_frame_N41':True,'curved_strip_fixtures':curved,'singular_value_cases':singular_cases,'scope':'finite coherent frame, critical-axis strip and synthetic singular-value arithmetic only'}
    Path(__file__).with_name('chronological_quantum_aperture_trace_norm_finite.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='curved_strip_fixtures'},indent=2))


if __name__=='__main__':
    main()

"""Finite exact-overlap and positive diagonal-return/Abel controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
import numpy as np


def require(cond,msg):
    if not cond:
        raise RuntimeError(msg)


rng=np.random.default_rng(20261228)
checks=dict(mass=0,fourier_return=0,positive_max=0,abel_series=0,kernel_bound=0, full_trace_cauchy=0)
worst=dict(mass_error=0.,fourier_error=0.,center_excess=0.,abel_error=0.,
           kernel_ratio_min=10.,kernel_ratio_max=0.)
for n in (3,5,7,9,13):
    for degenerate in (False,True):
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        S,_=np.linalg.qr(X)
        theta=rng.uniform(-np.pi,np.pi,n)
        if degenerate:
            theta[1]=theta[0]
        ev=np.exp(1j*theta)
        U=(S*ev)@S.conj().T
        p=np.abs(S)**2
        C=p.T@p
        gap=theta[:,None]-theta[None,:]
        err=abs(C.sum()-n)
        worst["mass_error"]=max(worst["mass_error"],float(err))
        require(err<1e-10,"Gram measure total mass")
        checks["mass"]+=1
        for d in (-n,-1,0,1,2,n,2*n):
            f=np.sum(C*np.exp(1j*d*gap))
            ret=np.sum(np.abs(np.diag(np.linalg.matrix_power(U,d)))**2)
            err=abs(f-ret)
            worst["fourier_error"]=max(worst["fourier_error"],float(err))
            require(err<2e-10 and f.real>=-1e-12,"positive Fourier diagonal return")
            checks["fourier_return"]+=1
            lhs=abs(np.trace(np.linalg.matrix_power(U,d)))**2
            require(lhs<=n*ret+2e-10,"full trace versus diagonal return")
            checks["full_trace_cauchy"]+=1
        for a in (0.25,1.0,2.0):
            r=np.exp(-a/n)
            def poisson(t):
                return (1-r*r)/np.abs(1-r*np.exp(1j*t))**2
            val=float(np.sum(C*poisson(gap))/n)
            # Absolute tail ≤2N*r^(M+1)/(1-r) before normalization.
            M=int(np.ceil(np.log(1e-14*(1-r)/2)/np.log(r)))
            series=1.
            for d in range(1,M+1):
                coeff=np.sum(np.abs(p@(ev**d))**2)
                series+=2*r**d*coeff/n
            err=abs(series-val)
            worst["abel_error"]=max(worst["abel_error"],err)
            require(err<2e-10,"Abel positive return series")
            checks["abel_series"]+=1
            for ang in np.linspace(-np.pi,np.pi,21):
                translated=float(np.sum(C*poisson(gap-ang))/n)
                worst["center_excess"]=max(worst["center_excess"],translated-val)
                require(translated<=val+2e-10,"central Poisson maximum")
                checks["positive_max"]+=1
                ratio=poisson(ang)*(1+n*n*ang*ang)/n
                worst["kernel_ratio_min"]=min(worst["kernel_ratio_min"],float(ratio))
                worst["kernel_ratio_max"]=max(worst["kernel_ratio_max"],float(ratio))
                require(0.1<ratio<15,"fixed-radial kernel scale")
                checks["kernel_bound"]+=1
print(json.dumps({"checks": checks,"worst":worst,"status":"PASS"},sort_keys=True))

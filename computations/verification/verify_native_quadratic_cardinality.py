#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import itertools,json
import numpy as np
import mpmath as mp

def product_jet(vs,qs):
    # theta^k coefficient measured after factoring i^k; exact rational.
    p={(0,0):Q(1)}
    for v,q in zip(vs,qs):
        factor={(0,0):Q(1),(1,1):v,(2,0):q/2,(2,1):(v*v-q)/2}
        out={}
        for (k,z),a in p.items():
            for (l,y),b in factor.items():
                if k+l<=2:
                    out[k+l,z+y]=out.get((k+l,z+y),Q(0))+a*b
        p=out
    return {j:-2*p.get((2,j),0) for j in range(len(vs)+2)}

def exact_jet_controls():
    tests=0
    for vs in itertools.product(range(-3,4),repeat=4):
        vv=list(map(Q,vs))
        qq=[Q((i+2)*(abs(v)+1),3) for i,v in enumerate(vs)]
        p=product_jet(vv,qq)
        assert p[0]==-sum(qq)
        assert p[1]==sum(qq)-sum(v*v for v in vv)
        assert p[2]==sum(v*v for v in vv)-sum(vv)**2
        assert p[2]==-2*sum(vv[i]*vv[j] for i in range(len(vv)) for j in range(i))
        assert all(p[j]==0 for j in range(3,len(vv)+2))
        assert sum(p.values())==-sum(vv)**2
        tests+=6
    return tests

def product_fourier(a,b):
    out={}
    for m,c in a.items():
        for n,d in b.items():
            out[m+n]=out.get(m+n,Q(0))+c*d
    return out

def exact_origin_controls():
    tests=0
    for d,e in itertools.product(range(1,11),repeat=2):
        a={r*d:Q(abs(r),7) for r in (-3,-2,-1,1,2,3)}
        b={r*e:Q(r*r+1,11) for r in (-3,-2,-1,1,2,3)}
        q_a=sum(c*a[-m] for m,c in a.items())
        q_b=sum(c*b[-m] for m,c in b.items())
        assert product_fourier(a,a)[0]==q_a
        assert product_fourier(b,b)[0]==q_b
        assert product_fourier(a,b).get(0,Q(0))==sum(c*b.get(-m,Q(0)) for m,c in a.items())
        # Exact one-cardinality origin contribution vanishes.
        assert (q_a+q_b)-product_fourier(a,a)[0]-product_fourier(b,b)[0]==0
        tests+=4
    return tests

def sampled_marker_case(N):
    mp.mp.dps=65
    theta=mp.mpf(N)**-3
    orbit=[(1,mp.mpf('1.2'),mp.mpf('.4')),(2,mp.mpf('-.7'),mp.mpf('.21')),(3,mp.mpf('.33'),mp.mpf('-.51'))]
    x=mp.mpf('.17')
    vals=[]; neutral=[]
    factors=[]
    for d,b,c in orbit:
        v=lambda phi: b*mp.cos(phi+2*mp.pi*d*x)+c*mp.cos(2*phi+4*mp.pi*d*x)
        v0=v(0)
        q=(b*b+c*c)/2
        vals.append(v0);neutral.append(q)
        beta=mp.quad(lambda phi:mp.exp(1j*theta*v(phi)),[0,mp.pi,2*mp.pi])/(2*mp.pi)
        factors.append([beta,mp.exp(1j*theta*v0)-beta])
    p=[mp.mpc(1)]
    for fac in factors:
        out=[mp.mpc(0)]*(len(p)+1)
        for k,b in enumerate(p):
            out[k]+=b*fac[0]
            out[k+1]+=b*fac[1]
        p=out
    targets=[-sum(neutral),sum(neutral)-sum(v*v for v in vals),sum(v*v for v in vals)-sum(vals)**2,0]
    errs=[abs(2*(mp.re(p[j])-(1 if j==0 else 0))/theta**2-targets[j]) for j in range(len(p))]
    assert max(errs)<100*theta**2
    return float(max(errs)/theta**2)

def orthogonality_case(N,seed):
    rng=np.random.default_rng(seed)
    t=rng.random(N)
    m=np.arange(1,3*N+1)
    w=16*np.maximum(0.,1-4*np.abs(m/N-1.5))**2
    a=N**-3
    h=2*np.exp(-a*m/N)-np.exp(-2*a*m/N)
    p=np.exp(2j*np.pi*m[:,None]*t[None,:]).sum(1)
    # Finite truncated model moments only; enough for exact band orthogonality.
    grid=np.arange(16*N)*.5*N/(16*N)
    cos=np.cos(2*np.pi*m[:,None]*grid[None,:]/N)
    var=(h*h*np.abs(p)**2/(np.pi*np.pi*m*m))@(1-cos)
    kpp=(-(2*np.pi*m/N)**2*w/N)@cos
    target=np.sum(w*h*h*np.abs(p)**2)/N**2
    # Composite midpoint cosine quadrature, exact for these finite frequencies.
    g=(np.arange(16*N)+.5)*.5*N/(16*N)
    c=np.cos(2*np.pi*m[:,None]*g[None,:]/N)
    var=(h*h*np.abs(p)**2/(np.pi*np.pi*m*m))@(1-c)
    kpp=(-(2*np.pi*m/N)**2*w/N)@c
    act=np.sum(kpp*var)*.5*N/(16*N)
    err=abs(act-target)
    assert err<1e-10
    return float(err)

def main():
    a=exact_jet_controls()
    b=exact_origin_controls()
    c=[sampled_marker_case(n) for n in (3,7,17,41)]
    d=[orthogonality_case(n,i) for n in (7,11,17,41) for i in range(6)]
    assert Q(3,2)*16*Q(1,2)/3==4
    print(json.dumps(dict(status='PASS',scope='exact finite second-jet and origin frequency identities; finite finite-mark/clock orthogonality fixtures, not a native asymptotic or W6 action cancellation',
      exact_jet_controls=a,exact_origin_controls=b,high_precision_finite_mark_cases=len(c),max_scaled_even_taylor_error=max(c),
      orthogonality_cases=len(d),max_band_orthogonality_error=max(d))))
if __name__=='__main__':main()

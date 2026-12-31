"""Finite independent checks of full-pressure edge and integrated concave score/shift laws."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math,cmath,json
from random import Random
import numpy as np
import mpmath as mp
rng=Random(513821)

def q(T,a,b,v):
    # Stable exact finite ratio, using sin^2 and the difference of the
    # squared hyperbolic terms before taking log1p.
    return np.log1p(math.sinh(a/T)*math.sinh(b/T)/(math.sinh((b-a)/(2*T))**2+np.sin(np.pi*v)**2))

def endpoint():
    coeff=arcs=tiling=0;worst=0.
    for K in range(2,54):
        h=math.pi/(K+1);d=np.sin(h*np.arange(1,K+1))*math.sqrt(2/(K+1))
        # Recover Laurent coefficients as ordinary polynomial products
        C=np.convolve(d,d[::-1]);c=np.zeros(2*K+1);idx=slice(1,2*K)
        c[idx]-=math.cos(h)*C;c[:-2]+=C/2;c[2:]+=C/2
        assert abs(c[K])<2e-15
        for j in range(K):
            assert abs(c[2*K-j]-d[0]*d[j]/2)<2e-15;coeff+=1
        # Mix high-order clocks including the K-th saturated frequency;
        # direct angular quadrature against a discrete weighted measure.
        for rep in range(5):
            phi0=rng.random()*2*np.pi;phi1=rng.random()*2*np.pi;cent=rng.random()*2*np.pi
            t=np.r_[2*np.pi*np.arange(K)/K+phi0,2*np.pi*np.arange(K+2)/(K+2)+phi1]-cent
            m=np.r_[np.full(K,.35/K),np.full(K+2,.65/(K+2))]
            t=np.angle(np.exp(1j*t));S=np.abs(np.exp(1j*t[:,None]*np.arange(K))@d)**2
            B=(d.sum())**2;R=np.sum(m*S*(np.cos(t)-math.cos(h)))
            v=np.r_[d[0]*d[::-1]] # positive m coefficient twice
            moments=np.exp(1j*t[:,None]*np.arange(1,K+1)).T@m
            r=float(np.real(v@moments));worst=max(worst,abs(r-R));assert abs(r-R)<2e-13
            for scale in (1,1.08,1.42,2.,3.):
                a=min(math.pi,scale*h);lower=max(0.,np.sum(m*S*(np.cos(t)-math.cos(a))))/(B*(1-math.cos(a)))
                assert float(m[np.abs(t)<a].sum())+2e-11>=lower;arcs+=1
    for N in range(1001,25001,4):
        for G in (int(math.log(N)*1.3)+1,int(math.log(N)*2.1)+1):
            t=N%G;s=N//G-t
            assert s>=0 and 0<=t<G and s*G+t*(G+1)==N and t*(G+1)<G*(G+1)
            tiling+=1
    return dict(convolution_edge_coefficients=coeff,uniform_arc_population_controls=arcs,odd_dimension_integer_tilings=tiling,max_direct_rayleigh_error=worst)

def series_div(a,b,n):
    out=[]
    for j in range(n):
        out.append((a[j]-sum(b[i]*out[j-i] for i in range(1,j+1)))/b[0])
    return out

def schur():
    mp.mp.dps=55
    prefix=radius=concave=norms=trim=0;maxdef=0.
    for K in (7,11,17,24):
        k=K-2
        # Atomic angular probability with small genuine nonzero prefix,
        # not a model whose low moments are set to zero artificially.
        for rep in range(4):
            eta=mp.mpf('.0005')*(rep+1);pts=[(2*mp.pi*j/K,(1-eta)/K) for j in range(K)]
            pts+=[(mp.mpf('.173')*(rep+1),eta)]
            moment=[sum(w*mp.exp(-1j*m*t) for t,w in pts) for m in range(1,k)]
            eps=sum(abs(z) for z in moment);h=[mp.mpc(0),*moment];c=[1,*moment]
            p=series_div(h,c,k);B0=sum(map(abs,p));A=mp.mpf(0)
            assert B0<=eps/(1-eps)+mp.mpf('1e-48')
            while p:
                alpha=p[0];B=sum(map(abs,p));A+=mp.atanh(abs(alpha))
                den=[1-abs(alpha)**2,*[-alpha.conjugate()*v for v in p[1:]]]
                d=series_div([0,*p[1:]],den,len(p));p=d[1:];Bnext=sum(map(abs,p))
                assert Bnext<=(B-abs(alpha))/(1-abs(alpha)*B)+mp.mpf('1e-44');prefix+=1
            assert A<=mp.atanh(B0)+mp.mpf('1e-44')
            for r in map(mp.mpf,('.6','.91','.997')):
                b=mp.tanh(mp.atanh(r**k)+A)
                for j in range(0,37):
                    angle=2*mp.pi*(mp.mpf(j)+mp.mpf('.2'))/37;z=r*mp.exp(1j*angle)
                    F=sum(w*(1+z*mp.exp(-1j*t))/(1-z*mp.exp(-1j*t)) for t,w in pts)
                    f=(F-1)/(F+1)
                    assert abs(f)<b+mp.mpf('1e-46');radius+=1
                v=(np.arange(16000)+.371)/16000;zz=float(r)*np.exp(2j*np.pi*v);F=np.zeros(len(v),complex)
                for t,w in pts:
                    u=zz*cmath.exp(-1j*float(t));F+=float(w)*(1+u)/(1-u)
                bb=float(b);ref=(1-bb*bb)/np.abs(1-bb*np.exp(2j*np.pi*v))**2
                for g in (lambda x:np.minimum(.7,x),lambda x:-np.expm1(-.53*x),lambda x:np.sqrt(x/(1+x))):
                    obs=float(g(F.real).mean()-g(ref).mean());maxdef=max(maxdef,-obs);assert obs>-2e-6;concave+=1
    # Exact finite factorization of products and integrated radial
    # normalizer: test real N/G, not an integer-only grid reduction.
    a,b=.27,1.94
    for N,G in ((97,11),(151,12),(719,27),(1223,19)):
        u1,u2=b-a,b+a;T=N/G
        for v in (.0,.0013,.17,.4,.5,.71,.995):
            raw=float(q(N,a,b,np.array([v-j/G for j in range(G)])).sum());direct=float(q(T,a,b,G*v))
            assert abs(raw-direct)<2e-11*(1+direct);norms+=1
            z=2*math.pi*v;target=math.log((math.cosh(u2/N)-math.cos(z))/(math.cosh(u1/N)-math.cos(z)))
            integral=mp.quad(lambda u: mp.sinh(u/N)/(N*(mp.cosh(u/N)-mp.cos(z))),[u1,u2])
            assert abs(float(integral)-target)<2e-10*(1+abs(target));norms+=1
    M=10**8
    for u in (b-a,b,b+a):
        r=mp.exp(-mp.mpf(u)/M);B=(1-r)/(1+r)
        for v in (.14,.33,.5,.74):
            p=B/(B*B*mp.cos(mp.pi*v)**2+mp.sin(mp.pi*v)**2)
            assert abs(float(M*p)-u/(2*math.sin(math.pi*v)**2))<1e-12;norms+=1
    for q0 in (.02,.12,.43,.75,.91):
        exact=2*a*b/math.pi*math.tan(math.pi*q0/2)
        obs=float(mp.quad(lambda x: a*b/mp.sin(mp.pi*x)**2,[.5-q0/2,.5+q0/2]))
        assert abs(obs-exact)<1e-11;trim+=1
    return dict(Schur_prefix_budget_controls=prefix,complex_disc_radius_bounds=radius,concave_subordination_controls=concave,fold_and_radial_normalizer_controls=norms,trimmed_quantile_integrals=trim,max_subordination_violation=maxdef)

if __name__=='__main__':print(json.dumps({'edge':endpoint(),'integrated_schur':schur()},sort_keys=True,indent=2))

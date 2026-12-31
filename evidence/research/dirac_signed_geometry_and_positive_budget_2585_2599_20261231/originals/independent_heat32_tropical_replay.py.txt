"""Independent exact constants / tropical geometry; no imports of author tests."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import comb
import json


def expb(x,K=90):
    z=F(1);s=z
    for k in range(1,K+1):
        z=z*x/k;s+=z
    assert x>=0 and x/(K+2)<1
    return s,s+z*x/(K+1)/(1-x/(K+2))


def tests():
    n=41**32;D=F(41,5); T=5*n//41; a=F(1151,1000); gam=F(9,10); tau=F(1,10**80)
    assert T==5*41**31 and n==4065214023175683899921868126254722311886802750234881
    assert n**3*tau**2<F(672,10**8);assert T<2**173 and (F(7,10)*173)>120 # next line verifies log T directly
    assert expb(F(120),350)[0]>T
    eps=[F(1,25)/D,F(1,3)]; rail=[]
    for e,cap in zip(eps,[F(123,1000),F(82,1000)]):
        R=(n**3*tau**2*a**2/(2*gam**2))*((1/e+2*121/(1-e))/3)**2
        assert R<cap and a*n*tau<F(1,2) and (a*n*tau)**3*T/(3*e)<1-gam;rail.append(float(R))
    PIlo,PIhi=F(333,106),F(355,113)
    assert 11*PIhi**2/(2*D)<F(663,100); assert F(251,100)**2>2*PIhi and F(5,2)**2<2*PIlo
    delta=F(1,25);R=F(27,10);b=F(36,100);E=26
    def plower(w):return (w-delta)**8/expb(F(13)*w*w/(1-w/R))[1]
    ps=F(9,10)/expb(F(27,10)**2/2)[1]/F(251,100)
    assert ps>F(1,120) and min(plower(w) for w in [F(18,100),F(63,100)])>F(14,100)**8/2
    assert ps*min(plower(w) for w in [F(18,100),F(63,100)])>F(32,100)*(2*delta)**8+F(1,10**40)
    assert 8/expb(20*R*R,400)[0]<F(1,10**40)
    assert F(32,100)**8/expb(F(4))[1]/5>(2*delta)**8+F(1,10**40)
    assert 8/(F(4,10)-delta)+F(9,10)*E/(1-F(9,10)/R)<59
    p=(F(40,41)-F(123,1000)-F(82,1000)-F(663,100)/25-2*D/261)*F(20,41)
    assert p>F(215,1000) and 4*PIlo**2*F(99,100)*p**2>F(134,100)**2
    env=0; ratio=0;disks=0; phases=0
    for N in list(range(1,32,2)):
        for s in range(-4*N,4*N+1):
            v=F(s,N);g=max(F(x,N)*(1-F(x,N))+F(x,N)*v for x in range(N+1))
            f=F(0) if v<=-1 else v if v>=1 else (1+v)**2/4
            assert 0<=f-g<=F(1,4*N*N);env+=1
        if N<3 or N>15:continue
        for q in [F(1,3),F(3,2),F(2)]:
            def choose(i):return comb(N-2,i) if 0<=i<=N-2 else 0
            aa=[(choose(i)+q*choose(i-1)+choose(i-2))*(-1)**i for i in range(N+1)]
            assert all(aa) and abs(aa[0])==abs(aa[-1])==1
            t=3*N+20; R=F(2)**(2*t); e=F(2)**(-t); radii=[]
            for j in range(1,N+1):
                b0=-aa[j-1]/aa[j]*R**(-(N-2*j+1));radii.append(abs(b0)); tot=0
                for k,ak in enumerate(aa):
                    ell=k-j+1
                    # Check all signs/scales in actual translated degree ratios.
                    rel=ak/aa[j-1]*R**(k*(N-k)-(j-1)*(N-j+1))*b0**ell
                    form=ak/aa[j-1]*(-aa[j-1]/aa[j])**ell*R**(-ell*(ell-1))
                    assert rel==form;ratio+=1
                    if ell==0:assert rel==1;phases+=1
                    elif ell==1:assert rel==-1;phases+=1
                    else:tot+=abs(rel)*((1+e)**ell if ell>0 else (1-e)**ell)
                assert tot<e;disks+=1
            m=(N-1)//2;assert all(a*(1+e)<b*(1-e) for a,b in zip(radii,radii[1:]));assert radii[m]==1
            assert all(x*(1+e)<1 for x in radii[:m]) and all(x*(1-e)>1 for x in radii[m+1:])
    return {'level32_rail_upper_bounds':rail,'certified_native_fraction_rounded':round(float(p),12),'convex_grid_envelopes':env,
            'exact_rouche_coefficient_ratios':ratio,'strict_rouche_disk_witnesses':disks,'middle_binomial_phase_checks':phases,
            'scope':'level32 constants and independent illustrative rational polynomials; the effective floor is analytic'}


if __name__=='__main__':print(json.dumps(tests(),indent=2,sort_keys=True))

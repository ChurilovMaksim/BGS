"""Finite Euler-charge, all-lap neutral projection, spectral sign, and two-saddle controls.

The finite scalar / two-eigenvalue monodromies and explicit spectra below are
synthetic.  They do not numerically establish the native infinite-period law.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from cmath import exp as cexp, log as clog
from itertools import product
from math import atan, cos, cosh, exp, expm1, floor, lgamma, log, pi, prod, sin, sinh, sqrt
from random import Random
import json


def neutral_grid(b, size=128, shift=0.0):
    return sum(cexp(1j*sum((v*cexp(1j*r*(2*pi*k/size+shift))).real
                            for r,v in enumerate(b,1))) for k in range(size))/size


def neutral_laurent(b):
    # Independent constant-term extraction of exp(i Re sum b_r t^r).
    base={s*r:1j*(v if s==1 else v.conjugate())/2
          for r,v in enumerate(b,1) for s in (-1,1)}
    term={0:1+0j}
    answer=term[0]
    for h in range(1,33):
        new={}
        for i,v in term.items():
            for j,w in base.items():
                k=i+j
                new[k]=new.get(k,0)+v*w/h
        term=new
        answer+=term.get(0,0)
    return answer


def polmullinear(poly,j,charged):
    out=[0j]*(len(poly)+1)
    for k,c in enumerate(poly): out[k]+=j*c; out[k+1]+=charged*c
    return out


def all_laps_markers(rng):
    cases=complex_neutral=incorrect_no_repeat=incorrect_repeated_charge=0
    markers=cardinalities=0
    for _ in range(45):
        rows=[]
        for ix in range(rng.randrange(2,7)):
            lam=[rng.uniform(.09,.39)*cexp(1j*rng.uniform(0,2*pi)) for _ in range(2)]
            d=rng.randrange(1,7); x=rng.random()
            b=[.67*cexp(-2j*pi*r*d*x)*sum(v**r for v in lam)/(1+.09*r*d)
               for r in range(1,5)]  # exact synthetic Tr(T^r), not Tr(T)^r
            j=neutral_grid(b)
            assert abs(j-neutral_laurent(b))<3e-13
            assert abs(j-neutral_grid(b,96,.3763))<3e-13
            e=cexp(1j*sum(b).real)
            if abs(j.imag)>2e-6: complex_neutral+=1
            if abs(j-neutral_grid(b[:1]))>2e-7: incorrect_no_repeat+=1
            if abs(j-neutral_grid([sum(b)]))>2e-7: incorrect_repeated_charge+=1
            rows.append((j,e-j));cases+=1
        cs=[1+0j]
        for j,c in rows: cs=polmullinear(cs,j,c)
        # Direct subset selection records one label per primitive and not per lap.
        direct=[0j]*(len(rows)+1)
        for mask in product((0,1),repeat=len(rows)):
            direct[sum(mask)]+=prod(row[k] for row,k in zip(rows,mask))
        assert max(abs(a-b) for a,b in zip(cs,direct))<3e-13
        for z in (0,-1,1,.4,-.23+.891j,1.3-.67j):
            assert abs(sum(v*z**k for k,v in enumerate(cs))-prod(j+z*c for j,c in rows))<5e-12
            markers+=1
        ep=prod(j+c for j,c in rows); em=prod(j-c for j,c in rows)
        assert abs(sum(cs[::2])-(ep+em)/2)<3e-12
        assert abs(sum(cs[1::2])-(ep-em)/2)<3e-12
        cardinalities+=len(rows)+1
    assert min(complex_neutral,incorrect_no_repeat,incorrect_repeated_charge)>cases//3
    return dict(all_lap_neutral_projectors=cases,finite_marker_evaluations=markers,
                independent_subset_cardinalities=cardinalities,nonreal_neutral=complex_neutral,
                omitted_repeat_counterexamples=incorrect_no_repeat,
                unit_charge_for_every_lap_counterexamples=incorrect_repeated_charge)


def quadratic_marker_checks(rng):
    count=bad=0;worst=0.
    for scale in (.16,.075,.03125,.013):
        for _ in range(48):
            phase=cexp(1j*2*pi*rng.random()); amp=scale*rng.uniform(.25,.95)
            z=rng.uniform(-1.1,1.1)+1j*rng.uniform(-1.1,1.1)
            # Phase pairs in quadrature cancel the genuine unconjugated doubles.
            b=[amp*phase,1j*amp*phase]
            Q=sum(abs(v)**2/2 for v in b)
            V=sum(v.real*v.real for v in b)
            assert abs(V-Q)<8e-17
            phi=sum(v.real for v in b);S=Q/2
            old=0j
            for v in b:
                j=neutral_grid([v],48);e=cexp(1j*v.real)
                old+=clog(j+z*(e-j))
            err=abs(old-(1j*z*phi+(z*z-1)*S))
            ratio=err/(2*amp**3)
            assert ratio<4
            worst=max(worst,ratio);count+=1
            # At z=-1 and without doubled-charge cancellation, the residual can be
            # quadratic, not cubic: one purely real first-lap phasor suffices.
            j=neutral_grid([amp],48)
            wrong=abs((2*j-cexp(1j*amp))*cexp(1j*amp)-1)
            assert .48<wrong/(amp*amp)<.52
            bad+=1
    return dict(doubled_cancellation_log_controls=count,without_doubled_charge_counterexamples=bad,
                largest_log_remainder_over_cube=round(worst,8))


def modelcoef(j,S,P):
    # Direct Taylor convolution, not angular quadrature or a saddle approximation.
    term=1+0j;ans=0j
    for l in range(57):
        if j>=l and (j-l)%2==0:
            k=(j-l)//2
            ans+=term*exp(-S+k*log(S)-lgamma(k+1))
        term*=1j*P/(l+1)
    return ans


def local_saddle_checks():
    vals=[];count=0;odd_imag=0
    for S in (20,80,320,1280,2000):
        worst=0.
        for P in (-pi/2,-pi/3,0.,pi/3,pi/2,.27):
            for t in (-1.5,-.5,0,.4,1.4):
                j0=round(2*S+2*sqrt(S)*t)
                for j in (j0,j0+1):
                    tj=(j-2*S)/(2*sqrt(S))
                    ref=exp(-tj*tj/2)*(cos(P) if j%2==0 else 1j*sin(P))
                    got=sqrt(2*pi*S)*modelcoef(j,S,P)
                    worst=max(worst,abs(got-ref));count+=1
                    if j%2 and P!=0.0:
                        assert (got.imag>0)==(P>0)
                        odd_imag+=1
                    assert abs(got.imag if j%2==0 else got.real)<1e-14
        assert worst<1.6/sqrt(S)
        vals.append(round(worst,8))
    assert vals[-1]<.25*vals[0]
    # Exact signs/relative factor at the two saddles for integer and half counts.
    for j in range(40):
        for C in range(-4,7):
            for L in (0,.125,.5,.75,1,1.5):
                phi=pi*(C-L);p=(-1)**C
                v=(cexp(1j*phi)+(-1)**j*cexp(-1j*phi))/2
                t=p*(cos(pi*L) if j%2==0 else -1j*sin(pi*L))
                assert abs(v-t)<8e-15
    return dict(saddle_central_coefficients=count,direct_odd_signs=odd_imag,
                doubled_clock_errors=vals,integer_parity_sign_checks=40*11*6)


def soft_positive_and_sharp(rng):
    kernels=means=Fourier=gram=0
    # Algebraically factorized positive two-radius kernel agrees at safe scales
    # with direct, signed 2P_s-P_2s.
    for s in (.035,.08,.19,.53,.9):
        for k in range(81):
            t=pi*(k+.12)/82;c=cos(t);ch=cosh(s)
            exact=2*sinh(s)/(ch-c)-sinh(2*s)/(cosh(2*s)-c)
            fac=2*sinh(s)*(ch-1)*(ch+1+c)/((ch-c)*(cosh(2*s)-c))
            assert abs(fac-exact)<3e-11 and fac>0;kernels+=1
        K=2048
        arr=[(2*sinh(s)/(cosh(s)-cos(2*pi*k/K))-
              sinh(2*s)/(cosh(2*s)-cos(2*pi*k/K))) for k in range(K)]
        for m in range(25):
            actual=sum(arr[k]*cos(2*pi*m*k/K) for k in range(K))/K
            assert abs(actual-(2*exp(-s*m)-exp(-2*s*m)))<4e-12; Fourier+=1
    for N in (5,9,17,41):
        for L in (.125,.375,.5,1.65):
            for mode in range(4):
                pts=[j if mode==0 else (0 if mode==1 else j//3 if mode==2 else rng.random()*N)
                     for j in range(N)]
                cuts=sorted(set([0.,float(N)]+[v%N for v in pts]+[(v-L)%N for v in pts]))
                mu=par=0.
                for lo,hi in zip(cuts,cuts[1:]):
                    x=(lo+hi)/2;c=sum(0<=(u-x)%N<L for u in pts)
                    mu+=(hi-lo)*c/N;par+=(hi-lo)*((-1)**c)/N
                assert abs(mu-L)<9e-14 and par+1e-13>=1-2*L;means+=1
    # Closed endpoint log symbols remain stable after log(a)<-1000; no underflow
    # should silently convert a true sharp regulator to a constant finite cutoff.
    for N in (41,1681,68921):
        for L in (.13,.37,1.2):
            for la in (-10,-36,-120,-float(N*N)):
                def endpoint_diag(k):
                    x=la+log(k)-log(N)
                    return -x if x < -32 else -log(-expm1(-exp(x)))
                def endpoint_off(k):
                    x=la+log(k)-log(N);a=0 if x < -745 else exp(x)
                    r=exp(-a)
                    return -.5*log(expm1(-a)**2+4*r*sin(pi*L/N)**2)
                D=sum(w*endpoint_diag(k) for k,w in [(2,4),(3,-4),(4,1)])
                E=sum(w*endpoint_off(k) for k,w in [(2,4),(3,-4),(4,1)])
                twiceS=D-E
                assert abs(twiceS+la)<4.0;gram+=1
    return dict(positive_two_radius_kernels=kernels,two_radius_Fourier_coefficients=Fourier,
                exact_shifted_spectral_means=means,endpoint_Grams_through_exp_minus_N_squared=gram)


def main():
    rng=Random(6202262)
    return dict(scope="finite synthetic controls; no native BGS or full asymptotics certified",
                **all_laps_markers(rng),**quadratic_marker_checks(rng),
                **local_saddle_checks(),**soft_positive_and_sharp(rng))


if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True,indent=2))

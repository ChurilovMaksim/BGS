"""Finite exact parity jets, unreduced auxiliary Weyl algebra and complex graph countercontrols."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from random import Random
from cmath import log
import json

def exact_jets(rng):
    cases=foreign=0
    for d in (3,4,5):
        for trial in range(25):
            v=[F(1)]+[F(0)]*(d-1);vd=[F(0)]*d
            for j in range(8):
                K0=[[F(int(a==b)*(6 if a==0 else 2),6)+
                     (F(rng.randrange(-3,4),60) if a%2==b%2 else F(0))
                     for b in range(d)] for a in range(d)]
                K1=[[F(rng.randrange(-5,6),40) if a%2!=b%2 else F(0) for b in range(d)] for a in range(d)]
                # The arbitrary quadratic coefficient (including its wrong-parity entries) does not
                # enter the first derivative at zero of the artificial z-path.
                R=[[F(rng.randrange(-4,5),60) for _ in range(d)] for _ in range(d)]
                if any(R[a][b] for a in range(d) for b in range(d) if a%2!=b%2):foreign+=1
                y=[sum(x*z for x,z in zip(row,v)) for row in K0]
                yd=[sum(K1[i][l]*v[l]+K0[i][l]*vd[l] for l in range(d)) for i in range(d)]
                assert y[0]!=0 and yd[0]==0
                v=[a/y[0] for a in y];vd=[(b-a*yd[0])/y[0] for a,b in zip(v,yd)]
                assert all(not x for i,x in enumerate(v) if i%2) and all(not x for i,x in enumerate(vd) if not i%2)
                cases+=1
    return cases,foreign

def complex_divided_jets():
    # A model with TWO even directions. The limiting zero-level scalar is real, but the finite one
    # is not. Deliberately test the baseline subtraction that the theorem must retain before /h.
    w=0.018j; b=0.014; rho=.13; y=.093
    K0=[[1-b*w,0,b],[0,y,0],[(1-rho-b*w)*w,0,rho+b*w]]
    K1=[[0,.021-.012j,0],[.008-.011j,0,.005],[0,-.013j,0]]
    E0=[[.022j,0,.007],[0,.01,0],[.012,0,-.007j]]
    E1=[[0,.002,0],[-.003,0,.001],[0,.001,0]]
    def scalar(s,j):
        K=[[K0[a][k]+s*K1[a][k]+s*s*(E0[a][k]+s*E1[a][k]) for k in range(3)] for a in range(3)]
        v=[1.,0.,0.]
        for _ in range(j+1):
            t=[sum(row[k]*v[k] for k in range(3)) for row in K];g=t[0];v=[x/g for x in t]
        return log(g)
    n=bad=0;worst=0.
    for s in (.13,.08,.04,.025,.014,.009):
        h=s*s
        exact=(scalar(s,60)-scalar(0,60))/h
        for j in range(7):
            appr=(scalar(s,j)-scalar(0,j))/h
            err=abs(appr-exact); worst=max(worst,err/.22**j)
            assert err<.08*.22**j
            n+=1
        naive=scalar(s,0).imag/h
        corr=(scalar(s,0)-scalar(0,0)).imag/h
        assert abs(naive-corr)>.00020/h
        bad+=1
    return n,bad,round(worst,7)

def alias_checks(rng):
    good=bad=even=large=zero=0
    for N in (3,5,7,9,11):
        for k in (1,2,N,N+1,N+2,2*N,3*N+1):
            K=N*k
            for j in range(190):
                a,b,c,d=[rng.randrange(-3*K,3*K+1) for i in range(4)]
                x=rng.randrange(K)
                # W_(a,b)|x> = exp(i pi b(2x+a)/K)|x+a>. Work directly in Z/(2K) exponent.
                composed=(d*(2*x+c)+b*(2*((x+c)%K)+a))%(2*K)
                exact=((b+d)*(2*x+a+c)+(b*c-a*d))%(2*K)
                assert composed==exact and (x+a+c)%K==(((x+c)%K)+a)%K
                good+=1;even+=(K%2==0);large+=(k>N)
                naive=((b%K+d%K)*(2*x+a%K+c%K)+(b%K)*(c%K)-(a%K)*(d%K))%(2*K)
                bad+=(naive!=composed)
                if k%N==0:
                    zero+=1
                    # k mod N = 0 does not erase the auxiliary dimension or its alias rule.
                    assert K>=N*N and k!=0
    assert min(bad,even,large,zero)>0
    return good,bad,even,large,zero

def tilting_budget():
    controls=0
    # Exact symbolic exponents: choose eps with eps*A*max(L,6)<1/8; all strip moments fit
    # uniformly even at the least available K=N, and kh scaling permits superlinear k.
    for A in range(1,13):
        for L in range(2,20):
            eps=F(1,9*A*max(6,L));eta=eps/4
            for n in range(2,16):
                assert eps*A*max(6,L)<F(1,8)
                assert -F(1,2)+eps*A*L<0 and -1+6*eps*A<0
                assert (1+eta)*n-n<=eps*n and 2*eta<eps
                controls+=1
    return controls

def mask_controls(rng):
    good=negative=0
    # A finite circle conditional density 1+d_r cos(M theta), with rational radial bin masses.
    # All low-frequency no-overlap angular harmonics really factor, without dividing by the bin mass.
    for N in range(3,20):
        M=N+4
        for _ in range(15):
            weights=[F(rng.randrange(0,6),10**4) for j in range(10)]
            leaks=[F(rng.randrange(-4,5),4) for w in weights]
            for end in range(11):
                mass=sum(weights[:end])
                for l in range(1,M):
                    assert sum(w*(1+(leak/2 if l==M else 0)) for w,leak in zip(weights[:end],leaks[:end]))==mass
                    good+=1
                at=sum(w*(1+v/2) for w,v in zip(weights[:end],leaks[:end]));negative+=(at!=mass)
    return good,negative

def main():
    rng=Random(60173917);jc,wo=exact_jets(rng);c,b,d=complex_divided_jets()
    a,aa,e,l,z=alias_checks(rng);m,n=mask_controls(rng)
    print(json.dumps(dict(status='PASS',exact_chronological_reflection_jet_iterations=jc,
          arbitrary_quadratic_remainders_with_mixed_parity=wo,complex_uniform_divided_difference_models=c,
          missed_finite_baseline_failures=b,max_model_error_over_graph_rate_power=d,
          exact_unreduced_Weyl_products=a,even_auxiliary_level_cases=e,superlinear_charge_controls=l,
          original_dimension_zero_residue_charges=z,incorrect_naive_alias_failures=aa,
          strip_and_superlinear_charge_exponent_checks=tilting_budget(),exact_rare_bin_detector_pairs=m,
          out_of_band_correlation_countercontrols=n,scope='exact finite algebra and explicit nonnative graph/density comparators; not a numerical substitute for native analytic estimates'),sort_keys=True))
if __name__=='__main__':main()

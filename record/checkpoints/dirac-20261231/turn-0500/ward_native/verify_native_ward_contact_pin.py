"""Finite contacts, exact gap secants and sine reference small-width checks."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import itertools
import json
import math
import random

def main():
    stats={k:0 for k in ('exact_gap_derivatives','exact_window_contact_integrals','exact_bin_UI_envelopes',
                          'exact_single_edit_gap_bound','sine_convex_secants','Palm_3point_Schur_bounds')}
    rng=random.Random(310535)
    for n in range(5,15):
        for run in range(6):
            Y=sorted(F(rng.randrange(5*n),5) for _ in range(n))
            gs=[v-u for u,v in zip(Y,Y[1:]+[Y[0]+n])]
            leads=lambda xs,r:sum(v<=r for v in xs)
            void=lambda r:sum(max(0,g-r) for g in gs)/n
            for r in [F(1,5),F(2,5),F(3,5),F(1),F(8,5)]:
                t=F(1,1000)
                assert (void(r+t)-void(r))/t==F(leads(gs,r),n)-1
                stats['exact_gap_derivatives']+=1
                # Exact integral over locations via all boundary breakpoints:
                # translational count changes only at y and y-window.
                starts=sorted({F(0),F(n)}|{y%n for y in Y}|{(y-r)%n for y in Y})
                fac=F(0)
                for a,b in zip(starts,starts[1:]):
                    x=(a+b)/2
                    c=sum((y-x)%n<r for y in Y)
                    fac+=(b-a)*c*(c-1)
                tri=sum(max(F(0),r-min((u-v)%n,(v-u)%n)) for i,u in enumerate(Y) for j,v in enumerate(Y) if i!=j)
                assert fac==tri
                stats['exact_window_contact_integrals']+=1
                m=math.ceil(1/r)+1
                for off in [F(1,3),F(11,7)]:
                    rel=[(y-off)%n for y in Y];xs=[x for x in rel if x<1]
                    yy=sum(i!=j and min((x-y)%n,(y-x)%n)<r for i,x in enumerate(rel) if x<1 for j,y in enumerate(rel))
                    assert len(xs)**2<=m*(len(xs)+yy)
                    stats['exact_bin_UI_envelopes']+=1
                j=rng.randrange(n);new=list(Y);new.pop(j)
                after=[v-u for u,v in zip(new,new[1:]+[new[0]+n])]
                assert abs(leads(gs,r)-leads(after,r))<=2
                stats['exact_single_edit_gap_bound']+=1
    def K(t):return 1 if t==0 else math.sin(math.pi*t)/(math.pi*t)
    def f(t,d):return d*d*(1-K(d*t)**2)
    for tpos in [.002,.15,.4,1.3,1.9]:
        for d in [.1,.45,1.7,2.1,3.8]:
            for h in [.003,.06]:
                sec=(f(tpos,d+h)-2*f(tpos,d)+f(tpos,d-h))/(h*h)
                assert sec>=-1e-10
                stats['sine_convex_secants']+=1
    for u,v in itertools.product([.03,.12,.27,.39,.61],repeat=2):
        a,b,c=K(u),K(v),K(u-v)
        three=1+2*a*b*c-a*a-b*b-c*c
        assert -3e-15<=three<=(1-a*a)*(1-b*b)+3e-15
        stats['Palm_3point_Schur_bounds']+=1
    x=.003
    # Positive first Palm count paid quadratically in density, integrated over width.
    n=4096
    mass=x/n*sum(1-K(x*(i+.5)/n)**2 for i in range(n))
    assert abs(mass/x**3-math.pi**2/9)<1e-5
    stats['Palm_contact_ratio']=round(mass/x**3,8)
    print(json.dumps(stats,sort_keys=True))
if __name__=='__main__':main()

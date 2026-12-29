#!/usr/bin/env python3
"""Independent finite shell/emission algebra and true compatible midpoint/injectivity.
No imported project code, empirical chaos assumptions, or claim about the infinite native limit.
"""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from collections import Counter
from fractions import Fraction as F
import itertools,json

counts=Counter()
def check(key, condition):
    if not condition: raise ArithmeticError(key)
    counts[key]+=1
def box(t):
    return itertools.product(range(-t,t+1),repeat=2)
def rad(u): return max(abs(u[0]),abs(u[1]))
def add(x,k):return x[0]+k[0],x[1]+k[1]
def sub(x,k):return x[0]-k[0],x[1]-k[1]
def shell_mixture():
    # Clipping the infinite taper at radius H puts an essential endpoint weight on Q_H.
    for q in (F(1,3),F(2,3),F(5,7)):
        for H in range(1,9):
            V=list(box(H));Z=sum(q**rad(x) for x in V)
            tail=8*q**(H+1)*(H+1-H*q)/(1-q)**2
            check('exact_infinite_square_shell_tail',Z+tail==1+8*q/(1-q)**2)
            for e in range(1,5):
                f={x:F((3*x[0]**2+7*x[1]+11*x[0]*x[1])%23,23)**e for x in V}
                direct=sum(q**rad(x)*f[x] for x in V)
                pref=[sum(f[x] for x in box(j)) for j in range(H+1)]
                shell=(1-q)*sum(q**j*pref[j] for j in range(H))+q**H*pref[H]
                check('positive_box_mixture_arbitrary_spatial_marks',direct==shell)
                bad=(1-q)*sum(q**j*pref[j] for j in range(H+1))
                check('dropping_endpoint_square_rejected',bad<direct)
            for S in (1,2,min(3,H)):
                hi={x for x in V if (3*x[0]+4*x[1]+x[0]*x[1])%7 in (0,1)}
                ks=list(box(S)); targets={add(x,k) for x in hi for k in ks}
                f={y:F((11*y[0]-7*y[1])%17,19)**4 for y in targets}
                lhs=sum(q**rad(x)*sum(f[add(x,k)] for k in ks) for x in hi)
                rev=sum(f[y]*sum(q**rad(sub(y,k)) for k in ks if sub(y,k) in hi) for y in targets)
                upper=sum(f[y]*q**rad(y)*sum(sub(y,k) in hi for k in ks) for y in targets)/q**S
                check('weighted_double_count_with_edge_emissions',lhs==rev<=upper)
                check('shift_comparability_attains_Banach_factor',q**0/q**S==max(q**rad(sub(y,k))/q**rad(y) for y in targets for k in ks if sub(y,k) in hi))
            # Nontrivial positive fields: adjacent ratios and threshold-tail tilts increase with exponent.
            vals={x:F(1+((5*x[0]+11*x[1])%15),17) for x in V}
            moments=[sum(q**rad(x)*vals[x]**e for x in V) for e in range(8)]
            tails=[sum(q**rad(x)*vals[x]**e for x in V if vals[x]>=F(7,17)) for e in range(8)]
            for e in range(1,7):
                check('increasing_ratios_via_exact_cross_products',moments[e+1]*moments[e-1]>=moments[e]**2)
                check('same_threshold_tilt_increases',tails[e]*moments[e-1]>=tails[e-1]*moments[e])
def mult(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def act(a,x): return (a[0][0]*x[0]+a[0][1]*x[1],a[1][0]*x[0]+a[1][1]*x[1])
def sub_i(a): return ((a[0][0]-1,a[0][1]),(a[1][0],a[1][1]-1))
def adj(a):return ((a[1][1],-a[0][1]),(-a[1][0],a[0][0]))
def det(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def compatible_midpoints():
    # B = inverse transpose of the actual matrix (3,-4;-2,3). No rounding of algebraic rails.
    B=((3,2),(4,3));bn=[((1,0),(0,1))]
    for _ in range(16):bn.append(mult(bn[-1],B))
    for m in range(6,17):
        C=sub_i(bn[m]);J=adj(C);d=det(C);p=abs(d);mid=bn[m//2]
        for R in (1,2,3):
            labels=list(box(R));seen=set()
            for l in labels:
                u=tuple(F(-t,d) for t in act(J,l))
                check('actual_even_odd_unreduced_grid_inverse',act(C,u)==(-l[0],-l[1]))
                xi=act(mid,u); key=tuple(t%1 for t in xi)
                check('real_cyclic_root_is_same_periodic_orbit',all(t.denominator==1 for t in sub(act(bn[m],key),key)))
                check('midpoint_character_leaves_fibre_exactly_once',act(C,xi)==tuple(-v for v in act(mid,l)))
                seen.add(key)
            check('finite_actual_subset_label_injection',len(seen)==len(labels))
    C=sub_i(B);d=det(C);J=adj(C)
    bad={tuple((F(-v,d)%1) for v in act(J,x)) for x in box(3)}
    check('without_long_clock_injection_rejected',len(bad)==abs(d)<49)
if __name__=='__main__':
    shell_mixture();compatible_midpoints()
    print(json.dumps({'source_sha256':'f6ebb98c3ced010c416a26c05b1a4e67351681dded08d28cd6fba6179833bd09','scope':'Exact finite shell and reverse-count algebra with adversarial endpoint/alias controls plus actual native integral midpoint labels for 11 even/odd clocks. Not a numerical proof of a high-moment asymptotic.','checks':dict(sorted(counts.items()))},sort_keys=True))

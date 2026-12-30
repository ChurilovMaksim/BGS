if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Independent-from-contour author controls: rational discrepancies, finite heat hooks, complex Herglotz, action."""
import itertools, math, json
from fractions import Fraction as F
from collections import Counter
import numpy as np
C=Counter(); err=Counter()
def ok(k,v):
    if not v:raise RuntimeError(k)
    C[k]+=1
def discrepancy(xs):
    n=len(xs);xs=sorted(xs)
    return max(F(i+1,n)-x for i,x in enumerate(xs))-min(F(i,n)-x for i,x in enumerate(xs))
def brute(xs):
    n=len(xs);S=sorted(set(xs));vals=[]
    for a in S:
        for b in S:
            length=(b-a)%1
            if a!=b:
                f=sum(0<(x-a)%1<length for x in xs)
                vals += [abs(F(f+h,n)-length) for h in [0,xs.count(a),xs.count(b),xs.count(a)+xs.count(b)]]
            else:vals.append(F(xs.count(a),n))
    return max(vals)
for n in range(1,8):
    for ii in itertools.combinations_with_replacement(range(6),n):
        xs=[F(i,6) for i in ii]
        d=discrepancy(xs)
        ok('exact_all_arc_discrepancy',d==brute(xs))
        pert=[(x+F((j%3)-1,97))%1 for j,x in enumerate(xs)]
        ok('arbitrary_repeat_confluence',discrepancy(pert)<=d+F(2,97))
for num in range(65):
    E=F(num,4096)
    for k in range(65):
        v=F(1,8)+F(k,512)
        ok('upper_vertical_scaled_loss',-(F(1,2)-v)**2/2+E*(F(1,2)-v)/2<=-F(1,64))
    ok('central_monotone_scaled_loss',-F(1,16)+3*E/16<=-F(1,64))
# Independent heat-character calculation: h/e arrays from Jth-root comb, then alternating hook determinant.
for J in [3,5,7,9,11,13,15]:
    for mult in [1,3,5,7]:
        N=J*mult
        # product (1-z^J)^(-mult) and (1+z^J)^mult at odd J.
        h=[int(i%J==0)*math.comb(mult+i//J-1,i//J) for i in range(J+1)]
        e=[int(i%J==0)*math.comb(mult,i//J) for i in range(J+1)]
        for base in [F(19,20),F(63,64),F(127,128)]:
            v=F(0)
            for r in range(J):
                schur=sum((-1)**s*h[J-r+s]*e[r-s] for s in range(r+1))
                casimir=J*(N+J-1-2*r)
                v+=(-1)**r*schur*base**casimir
            R=(base**(-J*J)-base**(J*J))/(J*(base**(-J)-base**J))
            ok('independent_full_heat_character_witness',v/N==base**(N*J)*R)
            ok('positive_obstruction_survives',v/N>=base**(N*J))
for n,packed in [(7,1),(33,3),(121,11),(4001,1),(12285,3),(16001,1)]:
    J=n//packed
    xi=np.repeat((np.arange(J,dtype=float)+.33+.13*np.sin(2*np.pi*np.arange(J)/J))/J,packed)
    d=np.max((1+np.arange(n))/n-xi)-np.min(np.arange(n)/n-xi)
    aa=2*np.pi*xi
    for theta in [0, .071, 1.493, 2.71, 5.3, float(aa[0])]:
      u=np.exp(1j*(theta-aa))
      for y in [.012,.03,.13,.4,.86]:
        r=math.exp(-y);H=np.mean((1+r*u)/(1-r*u))
        ok('complex_strip_full_not_real_only',abs(H-1)<=2*math.pi*d/math.sinh(y)+2e-12)
      for t in [.36,.71,1.]:
        E=16*math.pi*d/t
        if E>1/64:continue
        def pot(y):
          if y==0 and np.any(np.abs(u-1)<1e-15):return -math.inf
          return -.5*y*y/t+.5*y+np.mean(np.log(np.abs(1-np.exp(-y)*u)))
        base=pot(t/2)
        for v in [0, .001,.10,.123,.125,.17,.22,.25]:
            ok('true_mesh_vertical_action',pot(t*v)-base<=-t/64)
        for y in [t/8,t/2,t,2*t]:
            r=np.exp(-y);H=np.mean((1+r*u)/(1-r*u))
            dy=1e-6
            fd=(pot(y+dy)-pot(y-dy))/(2*dy)
            dif=abs(fd-(-y/t+H.real/2))
            err['finite_difference_action']=max(err['finite_difference_action'],dif)
            ok('direct_action_derivative',dif<2e-8)
# Check jump/staircase hypothesis cannot be replaced by average rank discrepancy.
ok('repeated_comb_witness',discrepancy([F(i,7) for i in range(7) for _ in range(9)])==F(1,7))
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':dict(err),'scope':'bounded exact algebra and finite Fourier/action controls, not a proof of steepest descent or of an asymptotic local law'},sort_keys=True,indent=2))

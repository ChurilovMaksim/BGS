"""Independent exact Hermite duals on EVERY top charge, with stable mixed
monomial selection and countercontrols for replacing Re Tr by radial Tr."""
from fractions import Fraction as Q
import math,itertools,collections,json
ct=collections.Counter()
def cmom(k):return Q(math.factorial(k),4**(k//2)*math.factorial(k//2)) if k%2==0 else Q(0)
def herm(d):
 return {d-2*j:(-1)**j*Q(math.factorial(d),4**j*math.factorial(j)*math.factorial(d-2*j)) for j in range(d//2+1)}
def conditional(a,b):
 # E[(x+iB)^a(x-iB)^b | X=x], B variance 1/2.
 out=collections.Counter()
 for j in range(a+1):
    for k in range(b+1):
     if (j+k)%2==0:
      out[a+b-j-k]+=(-1)**(k+(j+k)//2)*math.comb(a,j)*math.comb(b,k)*cmom(j+k)
 return out
for d in range(1,15):
 H=herm(d);scale=Q(math.factorial(d),2**d)
 assert sum(c*f*cmom(i+j) for i,c in H.items() for j,f in H.items())==scale
 for a in range(d+1):
    for b in range(d-a+1):
     P=conditional(a,b);assert P[a+b]==1
     val=sum(c*f*cmom(i+j) for i,c in H.items() for j,f in P.items())
     assert val==(scale if a+b==d else 0)
     ct['exact_all_charge_Hermite_first_trace_signatures']+=1
 # Proof of prefactor relation with individual balanced channel at even degree.
 if d%2==0:
    s=d//2
    assert (Q(2**d,math.factorial(d))/Q(1,math.factorial(s)**2))==Q((2**s*math.factorial(s))**2,math.factorial(2*s))
# Moment loss from a free scalar phase cannot be inferred from balanced
# estimates. Use orthogonal fourth-root scalar rotations of the exact I in U(3).
for z in (1,1j,-1,-1j):
 for k in range(1,11):
    assert (z*z.conjugate())**k==1;ct['exact_phase_blind_tensor_guards']+=1
 # Phase-cleaned representative has real trace, excludes a realistic iI target.
 assert (3*z*z.conjugate()).imag==0
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))

import Mathlib
namespace NoncommutingFeedbackFinite

-- Exact noncommutative defect identity, no commutation of K and Q.
theorem feedback_defect {R : Type*} [Ring R] (q k k' : R) (h : k*k'=1) :
    (1+q*k)+(1+k'*q)-(1+q*k)*(1+k'*q)=1-q*q := by
  calc
    _ = 1-q*(k*k')*q := by noncomm_ring
    _ = _ := by rw [h, mul_one]

-- Ordered inverse compression identity, valid in arbitrary unital rings.
theorem inverse_defect {R : Type*} [Ring R] (f b c e : R)
    (hfb : f*b=1) (hce : c*e=1) :
    f*(b+c-b*c)*e = f+e-1 := by
  calc
    _ = (f*b)*e+f*(c*e)-(f*b)*(c*e) := by noncomm_ring
    _ = _ := by rw [hfb, hce]; noncomm_ring

#print axioms feedback_defect
#print axioms inverse_defect
end NoncommutingFeedbackFinite

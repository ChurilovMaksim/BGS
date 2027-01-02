import Std
namespace OpenMapFeedbackFiniteStd

theorem closed_scalar (q : Rat) (h : 1+q ≠ 0) :
    q+(1-q^2)/(1+q)=1 := by
  grind

theorem cot_denominator (z j t alpha d : Rat)
    (ha : alpha*(z-j)=2*j) (hd : d=1+alpha*(1-t)/2) :
    d*(z-j)=z-j*t := by
  grind

theorem cot_numerator (z j t alpha d : Rat)
    (ha : alpha*(z-j)=2*j) (hd : d=1+alpha*(1-t)/2) :
    (d+alpha*t)*(z-j)=z+j*t := by
  grind

def defectSum (q : Rat) : Nat → Rat
  | 0 => 0
  | n+1 => defectSum q n + q^n*(1-q)

theorem telescoping_defect (q : Rat) (n : Nat) :
    defectSum q n=1-q^n := by
  induction n with
  | zero => simp [defectSum,Rat.sub_self]
  | succ n ih => simp [defectSum,Rat.pow_succ]; grind

#print axioms closed_scalar
#print axioms cot_denominator
#print axioms cot_numerator
#print axioms telescoping_defect
end OpenMapFeedbackFiniteStd

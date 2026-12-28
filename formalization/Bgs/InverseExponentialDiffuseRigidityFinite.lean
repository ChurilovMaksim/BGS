import Lean

/-! Exact finite algebraic kernels for TRACE-2069. They cover the atom
normalization, large-entropy truncation budget, and reference variance
moments. Probability bounds, Portmanteau, weak limits and the GMC
identification are analytical, not formalized here. -/
namespace Bgs.InverseExponentialDiffuseRigidityFinite

/-- Two normalizations q=p/E and m=q/S leave p=m*E*S. -/
theorem atomNormalization (p E S q m : Rat)
    (hq : q*E=p) (hm : m*S=q) :
    m*S*E=p := by rw [hm,hq]

/-- At the bounded-entropy atom event, the positive normalized atom
mass times the chosen upper thresholds bounds the original mass.
The core rational-order monotonicity facts implement the same
finite arithmetic as in the real argument. -/
theorem atomThresholdProduct (p E S q m L K : Rat)
    (hq : q*E=p) (hm : m*S=q)
    (hm0 : 0 ≤ m) (hE0 : 0 ≤ E) (hL0 : 0 ≤ L)
    (hSL : S ≤ L) (hEK : E ≤ K) :
    p ≤ m*L*K := by
  have hSE := Rat.mul_le_mul_of_nonneg_right
    (Rat.mul_le_mul_of_nonneg_left hSL hm0) hE0
  have hEK' := Rat.mul_le_mul_of_nonneg_left hEK
    (Rat.mul_nonneg hm0 hL0)
  calc
    p = m*S*E := by rw [hm,hq]
    _ ≤ m*L*E := hSE
    _ ≤ m*L*K := hEK'

def AllBudget (H : Rat) : List (Rat × Rat) → Prop
  | [] => True
  | x::xs => x.1*x.2=H ∧ AllBudget H xs
def sumP : List (Rat × Rat) → Rat
  | [] => 0
  | x::xs => x.1+sumP xs
def sumVar : List (Rat × Rat) → Rat
  | [] => 0
  | x::xs => x.1*x.1*x.2+sumVar xs

theorem adaptiveVariance (H : Rat) (xs : List (Rat × Rat))
    (h : AllBudget H xs) :
    sumVar xs = H*sumP xs := by
  induction xs with
  | nil => simp [sumVar,sumP]
  | cons x xs ih =>
    have hh := h
    change x.1*x.2=H ∧ AllBudget H xs at hh
    rcases hh with ⟨hx,hxs⟩
    have hc:=ih hxs
    rw [sumVar,sumP,hc]
    grind

/-- Difference of squared means used to turn two bounded moment
tests into the variance test. -/
theorem varianceMomentDifference (a b u v : Rat) :
    (u-a*a)-(v-b*b) = (u-v)-(a-b)*(a+b) := by grind

/-- The uniform squared-modulus reference has variance 1/12. -/
theorem criticalReferenceVariance :
    (1:Rat)/3-((1:Rat)/2)*((1:Rat)/2)=(1:Rat)/12 := by native_decide

end Bgs.InverseExponentialDiffuseRigidityFinite

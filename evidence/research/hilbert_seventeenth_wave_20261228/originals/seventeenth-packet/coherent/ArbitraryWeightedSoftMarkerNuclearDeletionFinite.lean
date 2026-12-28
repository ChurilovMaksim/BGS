import Std

/-! Narrow algebraic kernels for arbitrary weighted/fine-mask soft
marker deletion. Native mixed gaps, Schatten/Parseval analysis and the
asymptotic canonical estimate are not formalized here. -/
namespace Bgs.ArbitraryWeightedSoftMarkerNuclearDeletionFinite

def cong (a b N : Int) : Prop := ∃ k:Int, a-b=k*N

/-- Integer congruence is preserved by multiplication with arbitrary
modular row-combination coefficients, not only units. -/
theorem scaleCongruence (a b N c : Int) (h : cong a b N) : cong (c*a) (c*b) N := by
  rcases h with ⟨k,hk⟩
  refine ⟨c*k,?_⟩
  rw [← Int.mul_sub, hk, Int.mul_assoc]

/-- Congruences add, so modular row combinations preserve their implied
affine values even over composite N. -/
theorem addCongruence (a b d e N : Int) (h₁ : cong a b N) (h₂ : cong d e N) :
    cong (a+d) (b+e) N := by
  rcases h₁ with ⟨k,hk⟩
  rcases h₂ with ⟨l,hl⟩
  refine ⟨k+l,?_⟩
  rw [Int.add_mul, ← hk, ← hl]
  omega

/-- One atom with constant weight contributes zero whenever its unsigned
sum is zero: integer shadow of the weighted invariant compatibility. -/
theorem constWeightSum (c : Int) (xs : List Int) :
    (xs.map (fun x=>c*x)).sum=c*xs.sum := by
  induction xs with
  | nil => simp
  | cons a as ih => simp [ih,Int.mul_add]

theorem constWeightZero (c : Int) (xs : List Int) (h : xs.sum=0) :
    (xs.map (fun x=>c*x)).sum=0 := by rw [constWeightSum,h,Int.mul_zero]

/-- Two-term Cauchy arithmetic, elementary shadow of the ℓ² to ℓ¹
coefficient budget via a squared difference. -/
theorem twoCauchy (a b : Int) : (a+b)*(a+b)≤2*(a*a+b*b) := by
  have h : 0≤(a-b)*(a-b) := by
    by_cases hp : 0≤a-b
    · exact Int.mul_nonneg hp hp
    · have hn : a-b≤0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos hn hn
  rw [Int.sub_mul,Int.mul_sub,Int.mul_sub] at h
  rw [Int.add_mul,Int.mul_add,Int.mul_add,Int.two_mul]
  omega

/-- The soft squared-loss attenuation 1-ρ² is at least 1-ρ,
with the nonnegative additional factor supplied (integer shadow). -/
theorem attenuationBudget (a b e : Nat) (h : b=a+e) : a≤b := by omega

/-- A defect-count scan with extra selected masks contributes zero outside
that mask; retained paths have either success cost 0 or defect cost 1. -/
theorem softIndicator (selected success : Bool) :
    (if selected then some (if success then (0:Nat) else 1) else none) =
      (if selected && success then some 0 else if selected then some 1 else none) := by
  cases selected <;> cases success <;> decide

/-- A fixed weighted low-layer subtotal consumes at most K times its
per-clock budget before canonical normalization. -/
theorem clockBudget (K N B : Nat) (h : K≤N) : K*B≤N*B := Nat.mul_le_mul_right _ h

end Bgs.ArbitraryWeightedSoftMarkerNuclearDeletionFinite
#print axioms Bgs.ArbitraryWeightedSoftMarkerNuclearDeletionFinite.scaleCongruence
#print axioms Bgs.ArbitraryWeightedSoftMarkerNuclearDeletionFinite.addCongruence
#print axioms Bgs.ArbitraryWeightedSoftMarkerNuclearDeletionFinite.constWeightSum
#print axioms Bgs.ArbitraryWeightedSoftMarkerNuclearDeletionFinite.constWeightZero
#print axioms Bgs.ArbitraryWeightedSoftMarkerNuclearDeletionFinite.twoCauchy
#print axioms Bgs.ArbitraryWeightedSoftMarkerNuclearDeletionFinite.attenuationBudget
#print axioms Bgs.ArbitraryWeightedSoftMarkerNuclearDeletionFinite.softIndicator
#print axioms Bgs.ArbitraryWeightedSoftMarkerNuclearDeletionFinite.clockBudget

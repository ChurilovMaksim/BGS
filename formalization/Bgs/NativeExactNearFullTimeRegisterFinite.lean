import Lean

/-! Finite layer occupancy, rank budget, and unchanged power inheritance.
No Parseval limit or spectral-interlacing theorem is asserted to be formalized. -/
namespace Bgs.ExactNearFullTimeRegister

def orbit {X : Type} (V : X → X) (x : X) : Nat → X
  | 0 => x
  | n+1 => V (orbit V x n)

/-- On a restricted logical subspace, a comparator agreeing on every previous time
slice gives genuine powers exactly, with no accumulation of numerical error. -/
theorem trueOrbit {X : Type} (V W : X → X) (x : X) (H : Nat)
  (step : ∀ t, t<H→ V (orbit W x t)=W (orbit W x t)) :
  ∀ t, t≤H → orbit V x t=orbit W x t := by
  intro t ht
  induction t with
  | zero => rfl
  | succ t ih =>
    simp only [orbit]
    rw [ih (by omega), step t (by omega)]

/-- The layer integer floor in (5) never allocates more dimensions than the physical cap. -/
theorem cappedCost (N T P H s : Nat) (hs : s≤N/T) : P*H*s≤P*H*(N/T) := by
  exact Nat.mul_le_mul_left _ hs

/-- The common kernel loses at most H dimensions in every comparator layer. -/
theorem sumLayerCost (rs : List Nat) (H : Nat) :
    rs.sum≤(rs.map (fun r => r-H)).sum+H*rs.length := by
  induction rs with
  | nil => simp
  | cons r rs ih =>
    simp only [List.sum_cons,List.map_cons,List.length_cons]
    rw [Nat.mul_succ]; omega

/-- An orbit of P fine bins consists of P disjoint bin labels. -/
theorem noRepeatedSector (a b c Q : Nat) (hq : 0<Q) (he : a+b*Q=a+c*Q) : b=c := by
  have hh : b*Q=c*Q := by omega
  exact Nat.eq_of_mul_eq_mul_right hq hh

/-- A multiplicative target cannot rely on unrestricted register dimension. -/
theorem physicalFraction (P H n r M N : Nat) (h₁ : M≤P*r+P*H*n) (h₂ : P*r≤N) :
  N-P*r≤(N-M)+P*H*n := by omega

end Bgs.ExactNearFullTimeRegister
#print axioms Bgs.ExactNearFullTimeRegister.trueOrbit
#print axioms Bgs.ExactNearFullTimeRegister.cappedCost
#print axioms Bgs.ExactNearFullTimeRegister.sumLayerCost
#print axioms Bgs.ExactNearFullTimeRegister.noRepeatedSector
#print axioms Bgs.ExactNearFullTimeRegister.physicalFraction

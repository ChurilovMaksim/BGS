import Lean

/-! Finite mass accounting for the gap split and squared cluster envelopes.
This does not formalize Fourier inversion, tightness, concentration compactness,
or a native spectral limit. -/
namespace Bgs.GapProfileExtractionFinite

def shortfall (unit : Nat) (gaps : List Nat) : Nat :=
  (gaps.map (fun d => unit-d)).sum

def excess (unit : Nat) (gaps : List Nat) : Nat :=
  (gaps.map (fun d => d-unit)).sum

theorem conservation (unit : Nat) (gaps : List Nat) :
    shortfall unit gaps + gaps.sum = excess unit gaps + gaps.length * unit := by
  induction gaps with
  | nil => simp [shortfall, excess]
  | cons d gs ih =>
    simp only [shortfall, excess, List.map_cons, List.sum_cons,
      List.length_cons, Nat.succ_mul] at *
    omega

theorem circularBalance (unit : Nat) (gaps : List Nat)
    (hc : gaps.sum = gaps.length*unit) : shortfall unit gaps = excess unit gaps := by
  have h := conservation unit gaps
  omega

def massSquared (xs : List Nat) : Nat := (xs.map (fun x => x*x)).sum

theorem squaredMassBound (xs : List Nat) : massSquared xs ≤ xs.sum*xs.sum := by
  induction xs with
  | nil => simp [massSquared]
  | cons x xs ih =>
    simp only [massSquared, List.map_cons, List.sum_cons] at *
    simp only [Nat.add_mul, Nat.mul_add]
    omega

theorem twoCentersDeficit (left right : Nat) :
    (left+right)*(left+right) - massSquared [left,right] = 2*left*right := by
  rw [Nat.mul_assoc 2 left right]
  simp [massSquared, Nat.add_mul, Nat.mul_add, Nat.mul_comm right left]
  omega

end Bgs.GapProfileExtractionFinite
#print axioms Bgs.GapProfileExtractionFinite.conservation
#print axioms Bgs.GapProfileExtractionFinite.circularBalance
#print axioms Bgs.GapProfileExtractionFinite.squaredMassBound
#print axioms Bgs.GapProfileExtractionFinite.twoCentersDeficit

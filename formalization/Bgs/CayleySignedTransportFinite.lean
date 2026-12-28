import Lean

/-! Scoped finite inertia/cumulative-count bookkeeping used by the true 41-adic
transport theorem. The Hermitian spectral-shift and analytic integral are not Lean claims. -/
namespace Bgs.CayleySignedTransportFinite

/-- For two counting curves, one monotonically accumulating G through a short
strip and the other having at most d upward jumps, the signed primitive is trapped
by its two endpoints and the bare multiplicity. -/
theorem stripBracketing (Uₗ U Uᵣ Mₗ M Mᵣ d : Int)
    (hu₁ : Uₗ≤U) (hu₂ : U≤Uᵣ) (hm₁ : Mₗ≤M) (hm₂ : M≤Mᵣ) (hd : Mᵣ-Mₗ≤d) :
  Uₗ-Mₗ-d ≤ U-M ∧ U-M ≤ Uᵣ-Mᵣ+d := by omega

/-- Count of normalized squared singular values above threshold; the inequality is
exact for 0/1 data and absolute-value cancellation does not require attaining it. -/
def numLarge (v : Rat) : List Rat → Nat
 | [] => 0
 | x::xs => (if x≥v then 1 else 0)+numLarge v xs

def sumR : List Rat → Rat
 | [] => 0
 | x::xs => x+sumR xs

theorem rankSquareBudget (xs : List Rat) (v : Rat) (h : ∀ x ∈ xs, 0≤x) :
  (numLarge v xs : Rat)*v ≤ sumR xs := by
  induction xs with
  | nil => simp [numLarge,sumR]
  | cons x xs ih =>
    have hx := h x (by simp)
    have hh := ih (fun y hy=> h y (by simp [hy]))
    by_cases hcut : x≥v
    · simp [numLarge,sumR,hcut]; grind
    · simp [numLarge,sumR,hcut]; grind

/-- Cleared arithmetic in the integrated reciprocal/Hilbert split. -/
theorem reciprocalSquareSplit (x invX invComp B : Rat)
    (hx : x*invX=1) (hc : (1-x)*invComp=1) :
  (invX+B*invComp)^2 = invX^2+2*B*(invX+invComp)+B^2*invComp^2 := by grind

/-- Native endpoint s²N=N³·10⁻¹⁶⁰ at the two certified extreme levels. -/
theorem endpointScales : (41:Nat)^96*10^8 < 672*10^160 ∧
  (41:Nat)^93*10^13 < 975*10^160 := by decide

end Bgs.CayleySignedTransportFinite

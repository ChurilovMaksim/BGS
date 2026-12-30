import Lean

/-! Finite algebraic kernels for the adaptive logarithmic count bound, two
endpoint budget, barycentric cluster surgery, and canonical pair truncation.
No integral, weak process convergence, CUE construction or native spectral
asymptotic is formalized here. -/
namespace Bgs.NativeDiscriminantPairTransferFinite

/-- The subtraction of the mean in the tiled Jensen bound. -/
theorem tiledVarianceExpand (L n mu b : Rat) :
  n*b+(L-n*mu)*(L-n*mu)-L*L = n*(b-2*L*mu)+(n*mu)^2 := by grind

/-- u is the reciprocal of the positive threshold multiplier. -/
theorem adaptiveHeavy (L n mu b u : Rat)
    (hn : 0≤n) (h : L*mu ≤ u*b) :
    n*(b-2*L*mu) ≥ n*(1-2*u)*b := by
  have h1 : (1-2*u)*b ≤ b-2*L*mu := by grind
  have h2 := Rat.mul_le_mul_of_nonneg_left h1 hn
  grind

/-- The positive coefficient permits replacing the integer number of tiles. -/
theorem adaptiveFloor (n ratio b u : Rat)
    (h : ratio-1 ≤ n) (hb : 0≤b) (hu : 0≤1-2*u) :
    (ratio-1)*(1-2*u)*b ≤ n*(1-2*u)*b := by
  have h1 := Rat.mul_nonneg hu hb
  have h2 := Rat.mul_le_mul_of_nonneg_right h h1
  grind

/-- The two endpoint costs are assessed against one and the same budget. -/
theorem sharedBudget (total middle small large : Rat)
    (h : small+middle+large≤total) : small+large≤total-middle := by grind

/-- A global bound on a sum of squares plus one fixed mean. -/
theorem boundedLightCount (c K : Rat) (h0 : 0≤c) (hK : c≤K) :
    c*c ≤ K*c := Rat.mul_le_mul_of_nonneg_right hK h0

/-- Correct factor of two for a compressed pair with both ordered directions. -/
theorem orderedDefect (b N p : Rat) (h : 2*p=b*N) : p+p=b*N := by grind

/-- Barycentric preservation cancels affine Taylor terms exactly. -/
def affineSum (r c : Int) (xs : List Int) : Int := (xs.map (fun x => r*x+c)).sum

theorem affineSum_expand (r c : Int) (xs : List Int) :
    affineSum r c xs = r*xs.sum+c*xs.length := by
  induction xs with
  | nil => simp [affineSum]
  | cons x xs ih =>
    simp [affineSum] at ih ⊢
    grind

theorem affineCancellation (r c : Int) (xs ys : List Int)
    (hs : xs.sum=ys.sum) (hl : xs.length=ys.length) :
    affineSum r c xs = affineSum r c ys := by
  rw [affineSum_expand, affineSum_expand, hs, hl]

/-- Full heavy-endpoint pair is paid by the larger occupancy, not its square root. -/
theorem heavyPair (a b K : Nat) :
    (if K<a ∨ K<b then a*b else 0) ≤
    (if K<a then a*a else 0)+(if K<b then b*b else 0) := by
  by_cases hab : a≤b
  · by_cases hb : K<b
    · have hp := Nat.mul_le_mul_right b hab
      simp [hb]
      split <;> omega
    · have ha : ¬ K<a := by omega
      simp [ha,hb]
  · have hba : b≤a := by omega
    by_cases ha : K<a
    · have hp := Nat.mul_le_mul_left a hba
      simp [ha]
      split <;> omega
    · have hb : ¬ K<b := by omega
      simp [ha,hb]

theorem pairCauchy (a b : Rat) : 2*a*b ≤ a*a+b*b := by
  by_cases h : a≤b
  · have hz := Rat.mul_nonneg (show 0≤b-a by grind) (show 0≤b-a by grind)
    grind
  · have hz := Rat.mul_nonneg (show 0≤a-b by grind) (show 0≤a-b by grind)
    grind

/-- The sampled squared tent's derivative variation: 128+256+128. -/
theorem variationBudget : (128:Nat)+256+128=512 := by decide

/-- Under the established original decomposition, 8/3 entails -4/3. -/
theorem signedCanonical (v j : Rat) (h : 3*v=8) (hd : v=4+j) : 3*j= -4 := by grind

#print axioms tiledVarianceExpand
#print axioms adaptiveHeavy
#print axioms adaptiveFloor
#print axioms sharedBudget
#print axioms boundedLightCount
#print axioms orderedDefect
#print axioms affineSum_expand
#print axioms affineCancellation
#print axioms heavyPair
#print axioms pairCauchy
#print axioms variationBudget
#print axioms signedCanonical
end Bgs.NativeDiscriminantPairTransferFinite

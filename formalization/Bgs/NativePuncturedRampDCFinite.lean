import Lean

/-! Exact scalar/discrete kernels for the DC dichotomy and the resolved
Fejér obstruction. Analytic vague convergence, tangent domination, the actual
short-design input and any assertion of BGS are outside this module. -/
namespace Bgs.NativePuncturedRampDCFinite

/-- Count shift k>=0 of an m-point equally spaced needle, without wrapping. -/
def patchOrder (m k : Nat) : Nat :=
  ((List.range m).filter (fun i => decide (i + k < m))).length

theorem patchOrder_formula (m k : Nat) : patchOrder m k = m-k := by
  -- The qualifying indices are exactly i<m-k.
  have he : (List.range m).filter (fun i => decide (i+k<m)) =
      (List.range m).filter (fun i => decide (i<m-k)) := by
    apply List.filter_congr
    intro i hi
    have hh : i+k<m ↔ i<m-k := by omega
    simp [hh]
  unfold patchOrder
  rw [he]
  have pre (a n : Nat) :
      ((List.range n).filter (fun i => decide (i<a))).length = min a n := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [List.range_succ, List.filter_append, List.length_append, ih]
      by_cases h : n < a <;> simp [h] <;> omega
  rw [pre]
  omega

/-- Added linear variance has the Brownian covariance under stationary increments. -/
theorem brownian_polarization (s t : Nat) :
    s+t-((s-t)+(t-s)) = 2*min s t := by omega

/-- The extra constant spatial density is half the extra mass of [-1,1]. -/
theorem dc_coefficient (b bstar c : Rat) (h : b=bstar+2*c) :
    (b-bstar)/2=c := by grind

/-- Separating the zero clock and the low band before Cauchy. -/
theorem annulus_amplitude (peak zero low mid : Rat)
    (h : peak ≤ zero+low+mid) : peak-zero-low ≤ mid := by grind

/-- Positive parts may be squared only after enforcing nonnegativity. -/
theorem annulus_square (p q : Rat) (h : p ≤ q) (hq : 0 ≤ q) :
    (if 0 ≤ p then p*p else 0) ≤ q*q := by
  by_cases hp : 0 ≤ p
  · rw [if_pos hp]
    have h1 := Rat.mul_le_mul_of_nonneg_right h hp
    have h2 := Rat.mul_le_mul_of_nonneg_left h hq
    grind
  · rw [if_neg hp]
    exact Rat.mul_nonneg hq hq

/-- Calibrated factor 4: here r denotes the *squared* occupancy ratio. -/
theorem resolved_factor_four (r e : Rat) (h : r=128*e) :
    e*r/32 = 4*e^2 := by grind

/-- The omitted center hole genuinely lowers the reference energy. -/
theorem punctured_baseline (e a : Rat) (ha : 0<a) :
    e*e-a*a < e*e := by
  have hh := Rat.mul_pos ha ha
  grind

/-- Finite pairing, Cauchy on both sides: nonnegative real low-frequency signal. -/
theorem averaged_energy_floor (mass A : Rat) (hc : 0 ≤ mass)
    (h : mass ≤ A) : mass*mass ≤ A*A := by
  have Apos : 0 ≤ A := Rat.le_trans hc h
  have h1 := Rat.mul_le_mul_of_nonneg_right h hc
  have h2 := Rat.mul_le_mul_of_nonneg_left h Apos
  grind

#print axioms patchOrder_formula
#print axioms brownian_polarization
#print axioms dc_coefficient
#print axioms annulus_amplitude
#print axioms annulus_square
#print axioms resolved_factor_four
#print axioms punctured_baseline
#print axioms averaged_energy_floor
end Bgs.NativePuncturedRampDCFinite

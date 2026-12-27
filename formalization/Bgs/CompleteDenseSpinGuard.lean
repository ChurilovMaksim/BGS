import Mathlib.Algebra.BigOperators.Group.List.Defs
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! Finite algebra of the complete opposite-charge exclusion. The recursion explicitly
enumerates empty, positive and negative occupancy once at each geometric vertex.
No orbit count, limit, Gibbs law or claimed BGS limit is formalized here. -/

namespace Bgs.CompleteDenseSpinGuard

variable {R : Type*} [CommRing R]

/-- `pos`,`neg` record which signs have appeared before visiting the remaining sites. -/
def noMixed : List (R × R) → Bool → Bool → R
  | [], p, n => if p && n then 0 else 1
  | (x,y) :: tl, p, n =>
      noMixed tl p n + x * noMixed tl true n + y * noMixed tl p true

/-- All assignments using only one specified sign, the empty assignment included. -/
def oneSign (f : R × R → R) : List (R × R) → R
  | [] => 1
  | v :: tl => (1 + f v) * oneSign f tl

theorem already_both (L : List (R × R)) : noMixed L true true = 0 := by
  induction L with
  | nil => rfl
  | cons v L ih => rcases v with ⟨x,y⟩; simp [noMixed, ih]

theorem already_positive (L : List (R × R)) :
    noMixed L true false = oneSign Prod.fst L := by
  induction L with
  | nil => rfl
  | cons v L ih =>
    rcases v with ⟨x,y⟩
    simp [noMixed, oneSign, already_both, ih]
    ring

theorem already_negative (L : List (R × R)) :
    noMixed L false true = oneSign Prod.snd L := by
  induction L with
  | nil => rfl
  | cons v L ih =>
    rcases v with ⟨x,y⟩
    simp [noMixed, oneSign, already_both, ih]
    ring

/-- Complete dense no-opposite-charge sum in any commutative ring; no double empty term. -/
theorem full_dense_exclusion (L : List (R × R)) :
    noMixed L false false = oneSign Prod.fst L + oneSign Prod.snd L - 1 := by
  induction L with
  | nil => simp [noMixed, oneSign]
  | cons v L ih =>
    rcases v with ⟨x,y⟩
    simp [noMixed, oneSign, ih, already_positive, already_negative]
    ring

/-- Real and imaginary parts of the exact one-clock reflection factor:
  (H + conj H - 1) / |H|² = 1 - |1 - 1/H|². -/
theorem dense_deficit_ratio (a b : ℝ) (hne : a^2+b^2 ≠ 0) :
    (2*a-1)/(a^2+b^2) = 1-((1-a/(a^2+b^2))^2 + (b/(a^2+b^2))^2) := by
  field_simp
  ring

/-- The diagonal correction uses the actual squared absolute one-site activity. -/
theorem individual_compensation (a b : ℝ) (hs : 1+2*a ≠ 0) :
    ((1+a)^2+b^2)/(1+2*a) = 1+(a^2+b^2)/(1+2*a) := by
  calc
    ((1+a)^2+b^2)/(1+2*a) = ((1+2*a)+(a^2+b^2))/(1+2*a) := by congr 1; ring
    _ = _ := by rw [add_div, div_self hs]

/-- Orthogonality of the linear-imaginary mean and quadratic-real traceless terms. -/
theorem divided_quadratic_profile (t p q : ℝ) (ht : t ≠ 0) :
    ((t*p)^2+(t^2*q)^2)/t^2 = p^2+t^2*q^2  := by
  field_simp

/-- If k is the dimension of the traceless slice, the four-times power is
two from the mean variable, k from the slice, and (k+1)k from the squared Vandermonde. -/
theorem four_times_thermal_exponent (k : ℕ) :
    2+k+(k+1)*k=(k+1)^2+1 := by ring

/-- Exact two-fugacity extrapolation for a nonnegative higher remainder in its
difference-quotient form; this needs no hypothesis on higher signed trace terms. -/
theorem two_fugacity_bounds (e d₁ d₂ u v : ℝ) (huv : u < v)
    (he : e ≤ d₁) (hrem : (v-u)*(d₁-e) ≤ u*(d₂-d₁)) :
    (v*d₁-u*d₂)/(v-u) ≤ e ∧ e ≤ d₁ := by
  refine ⟨(div_le_iff₀ (sub_pos.mpr huv)).2 ?_, he⟩
  nlinarith only [hrem]

#print axioms full_dense_exclusion
#print axioms dense_deficit_ratio
#print axioms individual_compensation
#print axioms divided_quadratic_profile
#print axioms four_times_thermal_exponent
#print axioms two_fugacity_bounds

end Bgs.CompleteDenseSpinGuard

import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bgs.FactorialEchoTransfer

/-- After optimizing the local transport radius, square without an uncontrolled
mixed maximal-density/transport-energy term. -/
theorem local_density_square {a m y : ℝ} (ha : 0 ≤ a)
    (h : a ≤ 5*m+6*y) : a^2 ≤ 50*m^2+72*y^2 := by
  calc
    a^2 ≤ (5*m+6*y)^2 := pow_le_pow_left₀ ha h 2
    _ ≤ _ := by nlinarith [sq_nonneg (5*m-6*y)]

/-- A rank-size echo leak creates squared second-factorial mass at the sharp
N E^4 scale. -/
theorem rare_rank_square {b c N e : ℝ} (hb : 0 ≤ b) (hN : 0 < N)
    (h : b ≤ c*N*e^2) : b^2/N ≤ c^2*N*e^4 := by
  apply (div_le_iff₀ hN).2
  calc
    b^2 ≤ (c*N*e^2)^2 := pow_le_pow_left₀ hb h 2
    _ = _ := by ring

/-- The two key transport costs follow from averaging the clipped cost;
already divided by the number of bins. -/
theorem clipped_near_far {S b A C : ℝ} (hS : 0 ≤ S) (hb : 0 ≤ b)
    (h : S+b*A^2 ≤ C) : S ≤ C ∧ b*A^2 ≤ C := by
  exact ⟨le_trans (le_add_of_nonneg_right (mul_nonneg hb (sq_nonneg A))) h,
    le_trans (le_add_of_nonneg_left hS) h⟩

/-- Cauchy--Schwarz controls the larger-displacement particle charge in
the squared cyclic target bin occupancy. -/
theorem source_charge {J : Type*} (D : Finset J) (e m : J → ℝ) :
    (∑ j ∈ D, (1+e j) * m j)^2 ≤
       (∑ j ∈ D, (1+e j)^2) * ∑ j ∈ D, (m j)^2 :=
  Finset.sum_mul_sq_le_sq_mul_sq _ _ _

#print axioms source_charge
#print axioms local_density_square
#print axioms rare_rank_square
#print axioms clipped_near_far
end Bgs.FactorialEchoTransfer

import Mathlib.Algebra.Group.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Group
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

-- Exact cyclic trace input: commutator times its second factor is conjugate.
theorem comm_times_second {G : Type*} [Group G] (U V : G) :
  (U*V*U⁻¹*V⁻¹)*V=U*V*U⁻¹ := by group

theorem both_negated_conjugation {G : Type*} [Group G] (U V : G) :
 U⁻¹*V⁻¹*U*V=(U*V)⁻¹*(U*V*U⁻¹*V⁻¹)*(U*V) := by group

-- Scalar mean/log control preserves the noncentral lower bound.
theorem noncentral_scalar_lower (h m d c K : ℝ)
 (hc : 0 ≤ c) (hK : 0 ≤ K) (hm : c*m ≤ d) (hh : h ≤ K*(d+m)) :
 c*h ≤ K*(c*d+d) := by
  have h1 := mul_le_mul_of_nonneg_left hh hc
  have h2 := mul_le_mul_of_nonneg_left hm hK
  nlinarith

-- Exact small-arc sum margin for the two paired logarithms.
theorem paired_small_arc_margin (a b r : ℝ) (ha : |a| < r) (hb : |b| < r) :
 |a+b| < 2*r := by
  calc
   |a+b| ≤ |a|+|b| := abs_add_le a b
   _ < 2*r := by linarith

-- The integer transfer increment adds determinants without accumulated error.
theorem determinant_increment (a b c d u v : ℤ) :
 (a+b)*v-(c+d)*u=(a*v-c*u)+(b*v-d*u) := by ring

theorem supercritical_normalization_margin (a : ℝ) (ha : 1/2<a) : 1/2-a<0 := by linarith

#print axioms comm_times_second
#print axioms both_negated_conjugation
#print axioms noncentral_scalar_lower
#print axioms paired_small_arc_margin
#print axioms determinant_increment
#print axioms supercritical_normalization_margin

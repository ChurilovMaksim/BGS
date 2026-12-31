import Mathlib.Algebra.Group.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Group
import Mathlib.Tactic.Linarith

-- Exact commutator recursion used before the principal logarithm.
theorem scaled_comm_recursion {G : Type*} [Group G] (U V P : G) :
  P*U*V*(P*U)⁻¹*V⁻¹ = (P*(U*V*U⁻¹*V⁻¹)*P⁻¹)*(P*V*P⁻¹*V⁻¹) := by group

theorem negated_commutator {G : Type*} [Group G] (U V : G) :
  U*V⁻¹*U⁻¹*V = V⁻¹*(V*U*V⁻¹*U⁻¹)*V := by group

-- Independent left/right charts cancel in a ratio.
theorem independent_chart_ratio {G : Type*} [Group G] (K J A B : G) :
 (K*A*J)⁻¹*(K*B*J)=J⁻¹*(A⁻¹*B)*J := by group

-- Exact scalar/traceless decomposition in the two-vector whitening step.
theorem two_vector_whitening_margin (a b x y : ℝ)
  (ha : a^2+x^2=1) (hb : b^2+y^2=1) :
  (x^2+y^2)/2 ≤ 2-2*a*b-x*y := by nlinarith [sq_nonneg (a-b), sq_nonneg (x-y)]

-- Exponents for the near-inverse-dimension power error and scaled-index mismatch.
theorem scaled_bott_power_margin (b : ℝ) (hb : 99/100 < b) : 0 < b-4/5 := by linarith

theorem scaled_bott_graph_margin (a : ℝ) (ha : a=2/5) : (-1/2:ℝ) < 2*a-1 := by linarith

#print axioms scaled_comm_recursion
#print axioms negated_commutator
#print axioms independent_chart_ratio
#print axioms two_vector_whitening_margin
#print axioms scaled_bott_power_margin
#print axioms scaled_bott_graph_margin

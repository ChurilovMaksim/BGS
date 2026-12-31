import Mathlib.Algebra.Group.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Group
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NoncommRing

-- The exact same-leaf insertion order in the loop concatenation.
theorem relative_insert_order {G : Type*} [Group G] (S A H : G) :
  S * A * S⁻¹ * (S * H) = S * A * H := by group

theorem common_boost_leaf_conjugation {G : Type*} [Group G] (P R S A : G) :
  (P*S*R⁻¹)*(R*A*R⁻¹)*(P*S*R⁻¹)⁻¹ = P*(S*A*S⁻¹)*P⁻¹ := by group

-- Exact derivative product expression after differentiating P* D P.
theorem moving_log_derivative {R : Type*} [Ring R] (Pi P D J dD : R) : (-Pi*J)*D*P + Pi*dD*P + Pi*D*(J*P)
                 = Pi*(dD+D*J-J*D)*P := by noncomm_ring

-- Three-step finite kernel of the exact integer digit telescope.
theorem bounded_digit_telescope {R : Type*} [Ring R] (B x y z : R) :
  (x-B*y)+B*(y-B*z)+B*B*z=x := by noncomm_ring

-- Finite optimization of the frozen homogeneous propagation exponent.
theorem near_inverse_dimension_exponent (H L : ℝ) (hH : 0 < H)
    (hL : H ≤ L) (hclose : L < 1001*H/1000) :
    99/100 < H/(2*L-H) := by
  have hp : 0 < 2*L-H := by linarith
  apply (lt_div_iff₀ hp).2
  linarith

-- The affine phase pairing through an integral transpose boost.
theorem transpose_phase_pairing (a b c d x y u v : ℤ) :
    (a*x+b*y)*u+(c*x+d*y)*v=x*(a*u+c*v)+y*(b*u+d*v) := by ring

-- Trace-zero D gives a symmetric symplectic bilinear q(c,k), so the
-- Weyl cocycle compensation is quadratic rather than an uncancelled flux.
theorem symmetric_quadratic_compensator (a b c x y u v : ℤ) :
    (a*x+b*y)*v-(c*x-a*y)*u=(a*u+b*v)*y-(c*u-a*v)*x := by ring

#print axioms relative_insert_order
#print axioms common_boost_leaf_conjugation
#print axioms moving_log_derivative
#print axioms bounded_digit_telescope
#print axioms near_inverse_dimension_exponent
#print axioms transpose_phase_pairing
#print axioms symmetric_quadratic_compensator

import Std
namespace SubdensityCasimir
open Lean.Grind
section Algebras
variable {R : Type} [Ring R]
def comm (A B : R) := A*B-B*A
theorem covariance_mass_difference (T X Y : R) :
    T*X*T-T*Y*T=T*(X-Y)*T := by grind
theorem bracket_frame_defect (P A : R) :
    P*A*A*P-P*A*P*A*P=P*A*(1-P)*A*P := by grind
theorem reversible_transfer_step (p a b : Nat) (f : Nat → Nat → Nat)
    (h : ∀ i j, f (i+1) j=f i (j+1)) :
    f p (a+b)=f 0 (p+(a+b)) := by
  induction p generalizing a with
  | zero => simp
  | succ p ih =>
    rw [h]
    have h₀ : a+b+1=(a+1)+b := by omega
    rw [h₀,ih]
    congr 1 <;> omega
theorem positive_order_move (s w t u : R) :
    s*(w-t)*u=s*w*u-s*t*u := by grind
theorem same_noise_cost (A B C : R) :
    comm A B-comm A C=comm A (B-C) := by unfold comm; grind
end Algebras
theorem scalar_dual_square (a t w : Int) :
    t*t-4*a*(t*w-a*w*w)=(t-2*a*w)^2 := by grind
theorem additive_window_cost (i j J L : Nat) (hi : J≤i ∧ i<J+L)
    (hj : J≤j ∧ j<J+L) : i+j<2*(J+L) := by omega
theorem dyadic_depth_exponent (j : Nat) :
    2^(j+1)=2^j+2^j := by rw [Nat.pow_succ]; omega
theorem complete_square_low_mass (w a t : Int) (h : (t-2*a*w)^2≥0) :
    4*a*(t*w-a*w*w)≤t*t := by
  have hh := scalar_dual_square a t w
  omega
theorem weighted_rank_charge (p a r : Nat) (h : p≤a+r) (e : Nat) :
    e*p≤e*(a+r) := Nat.mul_le_mul_left e h
theorem paired_positive_mass (a b w : Nat) (h : a+b=w) :
    w≤2*a ∨ w≤2*b := by omega
theorem fractional_power_no_loss (a b x : Int) :
    x*(a+b)=x*a+x*b := by grind
theorem nonzero_small_subdensity (a n : Nat) (h : 0<a) :
    0<a*(n+1) := Nat.mul_pos h (by omega)
theorem two_square_transfers (a b : Int) :
    2*(a*a+b*b)-(a+b)^2=(a-b)^2 := by grind
theorem clipped_rank_corollary (a b c t : Nat) (h : a≤b) (j : b≤c+t) :
    a≤c+t := by omega
theorem physical_word_window (i j : Nat) (h : i≤j) :
    i+i≤j+j := by omega
#print axioms covariance_mass_difference
#print axioms bracket_frame_defect
#print axioms reversible_transfer_step
#print axioms positive_order_move
#print axioms same_noise_cost
#print axioms scalar_dual_square
#print axioms additive_window_cost
#print axioms dyadic_depth_exponent
#print axioms complete_square_low_mass
#print axioms weighted_rank_charge
#print axioms paired_positive_mass
#print axioms fractional_power_no_loss
#print axioms nonzero_small_subdensity
#print axioms two_square_transfers
#print axioms clipped_rank_corollary
#print axioms physical_word_window
end SubdensityCasimir

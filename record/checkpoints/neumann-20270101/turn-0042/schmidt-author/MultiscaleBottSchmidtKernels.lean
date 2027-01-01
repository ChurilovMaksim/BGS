import Std
namespace MultiscaleBottSchmidt
open Lean.Grind
section Algebra
variable {R : Type} [Ring R]
theorem two_compressed_factors (P A B : R) (h : P*P=P) :
    P*A*B*P-P*A*P*(P*B*P)=P*A*(1-P)*B*P := by
  calc
    _=P*A*B*P-P*A*(P*P)*B*P := by grind
    _=_ := by rw [h]; grind
theorem offdiag_product (P A B : R) :
    P*A*B*(1-P)=P*A*P*B*(1-P)+P*A*(1-P)*B*(1-P) := by grind
theorem recursive_compressed_power (P T K : R) (h : P*P=P) :
    P*K*T*P-(P*K*P)*(P*T*P)=P*K*(1-P)*T*P := by
  exact two_compressed_factors P K T h
theorem two_norm_polar_bound (s : Int) :
    (1-s*s)-(1-s)=s*(1-s) := by grind
theorem trace_round_cancellation (U V a b : R) :
    U*V-a*b=(U-a)*V+a*(V-b) := by grind
theorem log_first_compression (P C : R) (h : P*P=P) :
    P*(C-1)*P=P*C*P-P := by calc
  _=P*C*P-P*P := by grind
  _=_ := by rw [h]
theorem arbitrary_scalar_gauge_scalar (a b k : Int) :
    a*k+b*k=(a+b)*k := by grind
theorem reverse_both_flux (j k : Int) :
    (-j)*(-k)-(-(j*k))=2*(j*k) := by grind
theorem two_small_fiber_boundary (r n : Int) :
    (r+n)^2-r^2-n^2=2*r*n := by grind
theorem layer_cake_algebra (v w : Int) :
    v^2-w^2=(v-w)*(v+w) := by grind
end Algebra
theorem dyadic_mass_separation (n r : Nat) (h : 16*r≤n) : 2*r<n+1 ∧ 4*r≤n := by omega
theorem paired_code_threshold : (49*2<99) ∧ (48<49) ∧ (48<50) := by decide
theorem high_index_separated (z d k N : Nat) (hz : 1≤z) (h : 4*(d*k)≤N) :
    2*(d*k)≤z*N-2*(d*k) := by
  have hn : N≤z*N := by simpa using Nat.mul_le_mul_right N hz
  omega
theorem normalized_exit_linear (a b : Nat) (h : a≤b) : (b-a)+a=b := by omega
theorem projection_mixture_linear (p a b : Int) :
    p*a+(1-p)*b=b+p*(a-b) := by grind
theorem exact_chosen_scale_floor (k r : Nat) (h : k≤r) (g : r<2*k) : k≤r ∧ r<k+k := by omega
theorem signed_orbit_difference_is_not_sum : ((1:Int)+2)≠1-2 := by decide
theorem common_one_word_source_measure (a b c : Int) : a*(b+c)=a*b+a*c := by grind
#print axioms two_compressed_factors
#print axioms offdiag_product
#print axioms recursive_compressed_power
#print axioms two_norm_polar_bound
#print axioms trace_round_cancellation
#print axioms log_first_compression
#print axioms arbitrary_scalar_gauge_scalar
#print axioms reverse_both_flux
#print axioms two_small_fiber_boundary
#print axioms layer_cake_algebra
#print axioms dyadic_mass_separation
#print axioms paired_code_threshold
#print axioms high_index_separated
#print axioms normalized_exit_linear
#print axioms projection_mixture_linear
#print axioms exact_chosen_scale_floor
#print axioms signed_orbit_difference_is_not_sum
#print axioms common_one_word_source_measure
end MultiscaleBottSchmidt

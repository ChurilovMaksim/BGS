import Std
namespace TableFreeMarkov
open Lean.Grind
section Noncommutative
variable {R : Type} [Ring R]
def comm (A B : R) := A*B-B*A
theorem dirichlet_product_derivation (A C D : R) :
    comm A (C*D)=comm A C*D+C*comm A D := by unfold comm; grind
theorem first_order_cancellation (x u y : R) :
    (1+2*x+y)-2*(1+x-u)+1=2*u+y := by grind
theorem dual_corrected_laplacian (kL kR e : R) :
    (1-e)+(1-e)=(kL+kR-(e+e))-((kL-1)+(kR-1)) := by grind
theorem markov_overlap_cut (P Q : R) (h : P*P=P) :
    1-P*Q*P=(1-P)+P*(1-Q)*P := by
  calc
    _ = (1-P)+(P*P-P*Q*P) := by rw [h]; grind
    _ = _ := by grind
theorem adjacent_trace_word (P Q : R) (hP : P*P=P) (hQ : Q*Q=Q) :
    (P*Q-Q*P)*(Q*P-P*Q)=P*Q*P+Q*P*Q-P*Q*P*Q-Q*P*Q*P := by
  calc
    _ = P*(Q*Q)*P+Q*(P*P)*Q-P*Q*P*Q-Q*P*Q*P := by grind
    _ = _ := by rw [hP,hQ]
theorem marginal_cross (a b : R) :
    a*b = 1+(a-1)+(b-1)+(a-1)*(b-1) := by grind
theorem cubic_double_root_one (x : R) :
    1-(3*x*x-2*x*x*x)=(1-x)*(1-x)*(1+2*x) := by grind
theorem cubic_double_root_zero (x : R) :
    3*x*x-2*x*x*x=x*x*(3-2*x) := by grind
end Noncommutative

/-- Rational-threshold Hermite control after clearing denominators in each branch.
The two remainders are products whose nonnegativity follows from the indicated half-cut. -/
theorem hermite_denominator_high (p q : Int) :
    8*p*p-q*q-2*p*q=(2*p-q)*(4*p+q) := by grind
theorem hermite_denominator_low (p q : Int) :
    8*(q-p)^2-q*(3*q-2*p)=(q-2*p)*(5*q-4*p) := by grind
theorem half_rank_low_charge (a b : Nat) (h : 2*a≤b) : b≤2*(b-a) := by omega
theorem half_rank_high_charge (a b : Nat) (h : b≤2*a) : b≤2*a := h
theorem localization_loss (base missed : Nat) (h : missed≤base) :
    base=(base-missed)+missed := by omega
theorem polynomial_restart_exponents (θ η : Nat) (hθ : 0<θ) (h : 8*θ≤η) :
    2*θ<η ∧ 3*θ<η := by omega
theorem near_full_concentration_two_fibres (p a b loss : Nat)
    (hh : p-a+b≤loss) : p-a≤loss := by omega
theorem marginal_half_trap : 51+49=100 ∧ 1+49=50 ∧ 2*1<51 := by decide
theorem additive_time_budget (u v a b : Nat) (h : u≤a) (h' : v≤b) :
    u+v≤a+b := Nat.add_le_add h h'

#print axioms dirichlet_product_derivation
#print axioms first_order_cancellation
#print axioms dual_corrected_laplacian
#print axioms markov_overlap_cut
#print axioms adjacent_trace_word
#print axioms marginal_cross
#print axioms cubic_double_root_one
#print axioms cubic_double_root_zero
#print axioms hermite_denominator_high
#print axioms hermite_denominator_low
#print axioms half_rank_low_charge
#print axioms half_rank_high_charge
#print axioms localization_loss
#print axioms polynomial_restart_exponents
#print axioms near_full_concentration_two_fibres
#print axioms marginal_half_trap
#print axioms additive_time_budget
end TableFreeMarkov

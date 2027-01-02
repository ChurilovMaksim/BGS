import Std
/-! Exact algebraic and finite counting kernels for the cold fixed angular sensor.
    No formalization of semiclassical echo, category, CUE measure or limiting laws. -/
namespace ColdAngularSensorFinite

theorem literal_gain (D : Int) (h : 722 < D) :
    (D-19)*(D+38)>D*(D+18) := by
  have e : (D-19)*(D+38)-D*(D+18)=D-722 := by grind
  omega

theorem even_floor_buffer (k l : Nat) (hl : k+3 ≤ l) : k ≤ 2*(l/2) := by omega

theorem phase_compensation_real (a b u v : Int) :
    (a*u+b*v)*u-(b*u-a*v)*v = a*(u*u+v*v) := by grind

theorem phase_compensation_imag (a b u v : Int) :
    (a*u+b*v)*v+(b*u-a*v)*u = b*(u*u+v*v) := by grind

theorem wrong_compensation_at_i : (1:Int)*0-0*1 ≠ 1 := by decide

theorem haar_two_shift_count (n m : Nat) : n-(n-m) = min m n := by omega

theorem nonzero_frequency_introduced (k M bound : Nat) (hk : k ≥ 1) (hm : M > bound) :
    k*M > bound := by
  have t := Nat.mul_le_mul_right M hk
  simpa using Nat.lt_of_lt_of_le hm (by simpa using t : M ≤ k*M)

theorem real_pair_at_zero_origin (a b u v : Int) :
    (a*u-b*v)+(a*u-(-b)*(-v)) = 2*(a*u-b*v) := by grind

def residualSum : List Int → Int
  | [] => 0
  | e :: l => e + residualSum l

theorem aggregate_telescope (l : List Int) (C : Int)
    (h : ∀ a ∈ l, a ≤ C) : residualSum l ≤ (l.length : Int)*C := by
  induction l with
  | nil => simp [residualSum]
  | cons a l ih =>
    have ha := h a (by simp)
    have hl := ih (fun z hz => h z (by simp [hz]))
    simp only [residualSum, List.length_cons, Int.natCast_succ]
    grind

theorem rare_tail_balances_mean (n : Int) : (n-1)*1 + (-(n-1))=0 := by omega

theorem rank_budget_compose (r s u v : Int) (hu : u ≤ 2*r) (hv : v ≤ 2*s) :
    u+v ≤ 2*(r+s) := by omega

theorem symmetric_zero_mode_cancels (n f out : Int) :
    (out+n*f)-n*f=out := by omega

#print axioms literal_gain
#print axioms even_floor_buffer
#print axioms phase_compensation_real
#print axioms phase_compensation_imag
#print axioms wrong_compensation_at_i
#print axioms haar_two_shift_count
#print axioms nonzero_frequency_introduced
#print axioms real_pair_at_zero_origin
#print axioms aggregate_telescope
#print axioms rare_tail_balances_mean
#print axioms rank_budget_compose
#print axioms symmetric_zero_mode_cancels
end ColdAngularSensorFinite

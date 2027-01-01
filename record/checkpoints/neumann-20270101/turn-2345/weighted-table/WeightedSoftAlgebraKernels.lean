import Std
namespace WeightedSoftAlgebra
open Lean.Grind
section Noncommutative
variable {R : Type} [Ring R]
/-- Exact support cancellation in the covariance weighted transfer L=SuZ. -/
theorem weighted_transfer (u S Z P : R) (h : Z*S=P) (h' : S*P=S) :
    (u-S*u*Z)*S=(u*S-S*u)*P := by
  calc
    _ = u*S-S*u*(Z*S) := by grind
    _ = u*(S*P)-S*u*P := by rw [h,h']
    _ = _ := by grind
theorem weighted_row_covariance (S u R' us P : R) (h : R'*R'=P) :
    (S*u*R')*(R'*us*S)=S*u*P*us*S := by
  calc
    _ = S*u*(R'*R')*us*S := by grind
    _ = _ := by rw [h]
theorem trace_distance_factorization (a b : R) :
    a*a-b*b=a*(a-b)+(a-b)*b := by grind
theorem haar_two_factor_lift (x y ys : R) (h : y*ys=1) :
    (x*y)*ys = x := by
  calc
    _ = x*(y*ys) := by grind
    _ = _ := by rw [h]; grind
theorem cp_two_factor_error (x y a b : R) :
    x*y-a*b=(x-a)*y+a*(y-b) := by grind
theorem central_comm_removes_block (p x a : R) (h : p*a=a*p) :
    p*x-x*p=p*(x-a)-(x-a)*p := by
  calc
    _ = p*x-x*p-(p*a-a*p) := by rw [h]; grind
    _ = _ := by grind
theorem two_expectations_residual (e f : R) : 1-e*f=(1-e)+e*(1-f) := by grind
theorem positive_compression_defect (w ws p : R) (hp : p*p=p) :
    ws*p*w - (ws*p*w)*(ws*p*w) =ws*p*(1-w*ws)*p*w := by
  calc
    _ = ws*(p*p)*w - (ws*p*w)*(ws*p*w) := by rw [hp]
    _ = _ := by grind
end Noncommutative

theorem central_round_cut (t n : Nat) (h : 2*t≤n) : t*n≤2*(t*(n-t)) := by
  have hn : n≤2*(n-t) := by omega
  have he := Nat.mul_le_mul_left t hn
  simpa only [Nat.mul_left_comm, Nat.mul_assoc] using he
theorem central_giant_gap (a b D : Nat) (ha : 3*D<4*a) (hb : 4*b<D) :
    D<2*(a-b) := by omega
theorem disappeared_tail_included (w a b : Nat) (h : a+b≤w) : a≤w ∧ b≤w := by omega
theorem virtual_final_double_exception (L D G a b : Nat)
    (h' : D≤L) (hg : G≤D)
    (ha : L-D≤a) (hb : D-G≤b) : L-G≤a+b := by omega
theorem faithful_weight_lower (D d q : Nat) (h : D≤d*d*q) (h' : d*d≤D) :
    d*d≤D ∧ D≤d*d*q := ⟨h',h⟩
theorem absent_multiplicity (d : Nat) : d*0=0 := by simp
theorem duplicate_scalar_blocks_not_equivalent : (1:Int) ≠ -1 := by decide
#print axioms weighted_transfer
#print axioms weighted_row_covariance
#print axioms trace_distance_factorization
#print axioms haar_two_factor_lift
#print axioms cp_two_factor_error
#print axioms central_comm_removes_block
#print axioms two_expectations_residual
#print axioms positive_compression_defect
#print axioms central_round_cut
#print axioms central_giant_gap
#print axioms disappeared_tail_included
#print axioms virtual_final_double_exception
#print axioms faithful_weight_lower
#print axioms absent_multiplicity
#print axioms duplicate_scalar_blocks_not_equivalent
end WeightedSoftAlgebra

import Std
namespace SoftMatrixTable
open Lean.Grind
section Products
variable {R : Type} [Ring R]
/-- The polar defect is estimated *after* killing the troublesome T*S(U) term. -/
theorem projection_kills (P T S u : R) (h : P*T=T) :
    (1-P)*(u*T)=(1-P)*(u*T-T*S) := by
  calc
    _ = (1-P)*(u*T-T*S) + (T-P*T)*S := by grind
    _ = _ := by rw [h]; grind
/-- Bounded-left-inverse comparison chain; no exact inverse assumption. -/
theorem bounded_left_inverse_chain (x L T u J : R) :
    x-L*u*J=(1-L*T)*x + L*(T*x-u*T)+L*u*(T-J) := by grind
theorem change_two_coisometry_legs (a b x u v : R) :
    a*x*b-u*x*v=(a-u)*x*b + u*x*(b-v) := by grind
theorem projection_cutoff_two_sides (Q x : R) :
    x-Q*x*Q=(1-Q)*x+Q*x*(1-Q) := by grind
/-- Same virtual intertwiner for the whole library, with stars named independently. -/
theorem common_chart_conjugation (g w g' ws ss gs x : R)
    (h : g'*w=w*g) (h' : ws*ss=gs*ws) :
    g'*(w*x*ws)*ss = w*(g*x*gs)*ws := by
  calc
    _ = (g'*w)*x*(ws*ss) := by grind
    _ = _ := by rw [h,h']; grind
theorem true_commutator_padding_identity (u x : R) (hu : u=1) (hx : x=1) :
    u*x*u*x=1 := by rw [hu,hx]; grind
end Products

theorem scalar_cutoff_low (p q : Nat) (h : 2*p≤q) : p*p≤(q-p)*(q-p) := by
  have hh : p≤q-p := by omega
  exact Nat.mul_le_mul hh hh
theorem scalar_round_low (p q : Nat) (h : 2*p≤q) :
    p*q≤2*(p*(q-p)) := by
  have hh : q≤2*(q-p) := by omega
  have z := Nat.mul_le_mul_left p hh
  simpa only [Nat.mul_left_comm, Nat.mul_assoc] using z
theorem scalar_round_high (p q : Nat) (h : q≤2*p) :
    (q-p)*q≤2*(p*(q-p)) := by
  have z := Nat.mul_le_mul_left (q-p) h
  simpa only [Nat.mul_left_comm, Nat.mul_assoc, Nat.mul_comm] using z
theorem polar_deficiency (p q : Nat) (h : p≤q) :
    (q-p)*(q-p)≤(q-p)*(q+p) :=
  Nat.mul_le_mul_left (q-p) (by omega)
theorem rank_positive_discrepancy (D N ov : Nat) (h : ov≤D) (h' : ov≤N) :
    D-N≤D+N-2*ov ∧ N-D≤D+N-2*ov := by omega

def squareSum : List Nat → Nat
 | [] => 0
 | x::xs => x*x + squareSum xs
/-- Deterministic operator-Schmidt purity lower bound after clearing denominators. -/
theorem schmidt_purity (xs : List Nat) (m : Nat) (hm : ∀j∈xs,j≤m) :
    squareSum xs ≤ m*xs.sum := by
  induction xs with
  | nil => simp [squareSum]
  | cons x xs ih =>
    have hx : x≤m := hm _ (by simp)
    have hxs : ∀j∈xs,j≤m := by intro j h; exact hm j (by simp [h])
    have h1 := Nat.mul_le_mul_right x hx
    simpa [squareSum,Nat.mul_add] using Nat.add_le_add h1 (ih hxs)
theorem index_zero_padding (angles : List Int) (b : Nat) :
    (angles++List.replicate b (0:Int)).sum=angles.sum := by
  simp
theorem count_lower_clock (m tol : Nat) (h : tol<m) : ¬ m≤tol := by omega
theorem zero_factor_amplification (d n hi : Nat) (hd : hi<d) (hn : 0<n) :
    hi<d*n := by
  have h := Nat.mul_le_mul_left d (show 1≤n by omega)
  simp at h
  omega
theorem both_dimension_signs : 3*3=8+1 ∧ 3*3+1=10 ∧ 2*2+1=5 := by decide
theorem scalar_slot_floor (positiveTerms : List Nat) : 1≤(1::positiveTerms).sum := by simp
#print axioms projection_kills
#print axioms bounded_left_inverse_chain
#print axioms change_two_coisometry_legs
#print axioms projection_cutoff_two_sides
#print axioms common_chart_conjugation
#print axioms true_commutator_padding_identity
#print axioms scalar_cutoff_low
#print axioms scalar_round_low
#print axioms scalar_round_high
#print axioms polar_deficiency
#print axioms rank_positive_discrepancy
#print axioms schmidt_purity
#print axioms index_zero_padding
#print axioms count_lower_clock
#print axioms zero_factor_amplification
#print axioms both_dimension_signs
#print axioms scalar_slot_floor
end SoftMatrixTable

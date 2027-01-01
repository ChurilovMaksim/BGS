import Std
namespace CenterPlanarWick
open Lean.Grind
section Products
variable {R : Type} [Ring R]
def comm (A B : R) := A*B-B*A
theorem relative_plane_movement (P L D : R) :
    comm P (L*D)=comm P L*D+L*comm P D := by unfold comm; grind
theorem same_word_telescope (P Q R' S : R) :
    P*Q-R'*S=(P-R')*Q+R'*(Q-S) := by grind
theorem crossing_insertion (P L D : R) :
    P*(L*D-L*P*D)*P=P*L*(1-P)*D*P := by grind
theorem crossing_outside_plane (P T S : R) :
    T*S-P*T*S*P=(1-P)*T*S+P*T*S*(1-P) := by grind
theorem split_reversal_sum (A B C D : R) :
    (A+B)*(C+D)+(A-B)*(C-D)=2*(A*C+B*D) := by grind
theorem split_reversal_diff (A B C D : R) :
    (A+B)*(C+D)-(A-B)*(C-D)=2*(A*D+B*C) := by grind
theorem jacobi_dispersion (A B C : R) :
    comm A (comm B C)=comm (comm A B) C+comm B (comm A C) := by
  unfold comm; grind
theorem scalar_subtraction_bracket (A B a b : R)
    (h₁ : a*B=B*a) (h₂ : A*b=b*A) (h₃ : a*b=b*a) :
    comm (A-a) (B-b)=comm A B := by
  calc
    _ = (A*B-B*A)-(a*B-B*a)-(A*b-b*A)+(a*b-b*a) := by unfold comm; grind
    _ = _ := by rw [h₁,h₂,h₃]; unfold comm; grind
theorem chord_replacement (A U K : R) :
    A*K*U-A*U=A*(K-1)*U := by grind
theorem offplane_product (P A X Y : R) :
    A*X-P*A*Y=A*(X-Y)+(1-P)*A*Y := by grind
end Products
/-- In a linearly presented shortest positively oriented cyclic interval,
    an entirely internal matched pair has strictly smaller interior distance. -/
theorem shortest_chord_has_distinct_interior
    (l i j r : Nat) (h₁ : l<i) (h₂ : i<j) (h₃ : j<r)
    (hmin : r-l≤j-i) : False := by omega
theorem adjacent_chord_does_not_cross_from_left
    (a b c : Nat) (h : a<b ∧ b<a+1 ∧ a+1<c) : False := by omega
theorem adjacent_chord_does_not_cross_from_right
    (a b c : Nat) (h : b<a ∧ a<c ∧ c<a+1) : False := by omega
/-- Budget on the soft common-angle pool after orienting by smaller dimension. -/
theorem orient_two_spaces (a b tau : Nat) (h : tau≤a) : tau*b≤a*b :=
  Nat.mul_le_mul_right b h
theorem mixed_budget_transfer (a b tau d e : Nat)
    (h : d*tau≤b*e) : a*(d*tau)≤a*(b*e) := Nat.mul_le_mul_left a h
theorem mixed_variance_cost (a b d e : Int) :
    (a*d)*(b*e)=(a*b)*(d*e) := by grind
theorem center_threshold (u v n : Nat) (h : u+n≤v) :
    n≤v ∧ u≤v := by omega
theorem product_summands_cutoff (a b : Nat) : a≤a+b := by omega
/-- Fourth moment of the three-point Gaussian cubature, after clearing denominators;
    coherent mean cannot be removed in a repeated-observable bracket. -/
theorem gaussian_fourth_negative : 4+8=12 ∧ 8=2*4 ∧ 12≠8 := by decide
theorem flat_diagonal_not_semicircle : 3≠2 := by decide
theorem planar_pairing_degrees : 2*2-2=2 ∧ 6*5-3*5=15 ∧ 3*5*7=105 := by decide
#print axioms relative_plane_movement
#print axioms same_word_telescope
#print axioms crossing_insertion
#print axioms crossing_outside_plane
#print axioms split_reversal_sum
#print axioms split_reversal_diff
#print axioms jacobi_dispersion
#print axioms scalar_subtraction_bracket
#print axioms chord_replacement
#print axioms offplane_product
#print axioms shortest_chord_has_distinct_interior
#print axioms adjacent_chord_does_not_cross_from_left
#print axioms adjacent_chord_does_not_cross_from_right
#print axioms orient_two_spaces
#print axioms mixed_budget_transfer
#print axioms mixed_variance_cost
#print axioms center_threshold
#print axioms product_summands_cutoff
#print axioms gaussian_fourth_negative
#print axioms flat_diagonal_not_semicircle
#print axioms planar_pairing_degrees
end CenterPlanarWick

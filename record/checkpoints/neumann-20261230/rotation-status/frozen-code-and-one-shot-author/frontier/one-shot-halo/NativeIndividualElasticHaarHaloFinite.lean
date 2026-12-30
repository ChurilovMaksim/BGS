import Lean
/- Exact finite angular-measure, closed-Weyl phase and conditioning lemmas, not the limiting dynamics. -/
namespace Bgs.NativeIndividualElasticHaarHalo
def omega (a b c d : Int) : Int := b*c-a*d
theorem symplectic_orientation (a b c d : Int) :
 omega a b c d= -omega c d a b := by simp [omega]; grind
theorem symplectic_add_displacements (a b c d e f : Int) :
 omega (a+c) (b+d) e f=omega a b e f+omega c d e f := by simp [omega]; grind
theorem closed_word_cocycle_exchange (a b c d e f : Int) :
 omega a b c d + omega (a+c) (b+d) e f
 -(omega c d a b+omega (a+c) (b+d) e f)=2*omega a b c d := by
 simp [omega]; grind
theorem quadratic_Wick_profile_completion (x a : Int) :
 2*(x*x+(a-x)*(a-x))=(2*x-a)*(2*x-a)+a*a := by grind
theorem displacement_constrained_two_components (a b x y u v : Int) :
 a+x+u=0 ∧ b+y+v=0 ↔ u= -a-x ∧ v= -b-y := by omega
theorem mean_variance_decomposition (q c p k : Int) :
 c*p+(q-c)*k=q*k+c*(p-k) := by grind
theorem elastic_total_probability (q c r : Int) :
 c*r+(q-c)*r=q*r := by grind
theorem conditioning_a_projection (p n x y : Int) :
 p*p*x + (n*p-p*p)*y=p*(p*x+(n-p)*y) := by grind
theorem coherent_cross_and_residual (u p r x : Int) :
 (u*p+r)*(u*p+r)*x =u*u*p*p*x+r*r*x+2*u*p*r*x := by grind
theorem two_errors_combine_on_each_arc (a b c A B C : Int)
 (ha:a.natAbs≤A.natAbs) (hb:b.natAbs≤B.natAbs) (hc:c.natAbs≤C.natAbs) :
 (a+b+c).natAbs≤A.natAbs+B.natAbs+C.natAbs := by
 exact Nat.le_trans (Int.natAbs_add_le (a+b) c)
   (Nat.add_le_add (Nat.le_trans (Int.natAbs_add_le a b) (Nat.add_le_add ha hb)) hc)
theorem finite_interval_residual_monotone (xs : List Nat) (v : Nat) (h:v∈xs) :
 v≤xs.sum := by
 induction xs with
 | nil => simp at h
 | cons x xs ih =>
  simp only [List.mem_cons] at h
  simp only [List.sum_cons]
  rcases h with rfl | h
  · omega
  · have hh:=ih h; omega
theorem nonzero_atom_counterexample_to_all_subsets (p : Nat) (hp:0<p) :
 ∃ d : Nat,d>0 ∧ d≤p := ⟨p,hp,Nat.le_refl p⟩
#print axioms symplectic_orientation
#print axioms symplectic_add_displacements
#print axioms closed_word_cocycle_exchange
#print axioms quadratic_Wick_profile_completion
#print axioms displacement_constrained_two_components
#print axioms mean_variance_decomposition
#print axioms elastic_total_probability
#print axioms conditioning_a_projection
#print axioms coherent_cross_and_residual
#print axioms two_errors_combine_on_each_arc
#print axioms finite_interval_residual_monotone
#print axioms nonzero_atom_counterexample_to_all_subsets
end Bgs.NativeIndividualElasticHaarHalo

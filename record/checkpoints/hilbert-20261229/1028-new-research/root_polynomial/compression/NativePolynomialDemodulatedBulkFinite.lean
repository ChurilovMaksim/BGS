import Std
/-! Exact finite cutoff and arc arithmetic only. Spectral calculus and Weyl
estimates are proved analytically in the associated note, not here. -/
namespace Bgs.NativePolynomialDemodulatedBulkFinite

theorem rank_cut_integral (rank cut trace : Nat) (h : rank*cut ≤ trace) : rank*cut ≤ trace := h

theorem combined_common_bound (left right total : Nat) (h : left+right ≤ total) : left ≤ total ∧ right ≤ total := by omega

theorem preserve_two_sides (a b c d h : Nat) (hs : (a+b)+(c+d) ≤ h) : a+c ≤ h ∧ b+d ≤ h := by omega

theorem arc_count_aux (q a : Nat) (hq : 1 ≤ q) : a * (q*(q+1)) ≤ a*(q*(2*q)) := by
  apply Nat.mul_le_mul_left
  apply Nat.mul_le_mul_left
  omega

theorem demodulated_leading_relation (a c x k : Int) : k * (a*x+c) = k*(a*x)+k*c := by simp [Int.mul_add]

end Bgs.NativePolynomialDemodulatedBulkFinite
#print axioms Bgs.NativePolynomialDemodulatedBulkFinite.combined_common_bound
#print axioms Bgs.NativePolynomialDemodulatedBulkFinite.preserve_two_sides
#print axioms Bgs.NativePolynomialDemodulatedBulkFinite.arc_count_aux
#print axioms Bgs.NativePolynomialDemodulatedBulkFinite.demodulated_leading_relation

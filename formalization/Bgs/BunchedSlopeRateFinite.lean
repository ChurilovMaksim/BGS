import Lean
namespace Bgs.BunchedSlopeRateFinite

/- Finite arithmetic margins; invariant C¹ graph transforms and oscillatory limits
remain the independently reviewed analytic proof. -/
theorem graph_derivative_cap :
    (8:Nat)*(16*10^11+10^13) < 16*10^13 := by decide

theorem finite_type_bunching :
    (8:Nat)*5 < 16*3 := by decide

theorem linear_frobenius_margin :
    (3:Nat)^2+4^2+2^2+3^2 < 7^2 := by decide

theorem backward_tail_two_hundred :
    (28:Nat)*10^80 < 4^200 := by decide

theorem log_distortion_t_guard :
    (10:Nat)^15*201*1000 < 10^80 := by decide

theorem dominant_terminal_harmonic :
    (36:Nat)*64*4 > 11*800 := by decide

theorem rational_reciprocal_comparison (A B : Nat)
    (h : 3*A ≤ B) :
    3*A ≤ B ∧ 2*A ≤ B := by omega

theorem generation_contiguous_count (first last : Nat)
    (h : first ≤ last) : (last - first + 1)+first = last+1 := by omega

end Bgs.BunchedSlopeRateFinite

import Lean
/-! Exact finite pieces of the frozen-field Wick and Fejer comparison, not a formalization of Egorov or universality. -/
namespace Bgs.NativeTrueFrozenPlanckScramblingFinite
theorem fourth_single_time (m d : Rat) (hm : m=1/2) (hd : d=1/5) : d+2*m^2=7/10 := by grind
theorem fourth_long_commutator (v : Rat) : 2*v^2-2*0=2*v^2 := by grind
theorem actual_half_commutator : 2*((1:Rat)/2)^2=1/2 := by grind
theorem gaussian_unequal_aperture_det (x y : Rat) (hd : x*y=1) :
 4*(2+x/2)*(2+y/2)=17+4*(x+y) := by grind
theorem fft_dc_removal (x n : Rat) :
 (x-1/n)+1/n=x := by grind
theorem dc_correction_linear (a x n : Rat) :
 a*(x-1/n)=a*x-a/n := by grind
theorem real_complex_Wick_bound (x y : Rat) : x^2-y^2≤x^2+y^2 := by
 by_cases hy : 0≤y
 · have hyy := Rat.mul_nonneg hy hy
   grind
 · have hn : 0≤ -y := by grind
   have hyy := Rat.mul_nonneg hn hn
   grind
theorem square_fejer_majorization (s t f : Rat) (ht : 0≤f) (hs : s≤2*t) : s*f≤2*t*f := by
 have hp := Rat.mul_nonneg (show 0≤2*t-s by grind) ht
 grind
theorem positive_cross_spectral_domination (x y : Rat) : 2*x*y≤x^2+y^2 := by
 by_cases h : 0≤x-y
 · have p := Rat.mul_nonneg h h
   grind
 · have hh : 0≤y-x := by grind
   have p := Rat.mul_nonneg hh hh
   grind
theorem conjugate_signed_winding (m : Int) : m+(-m)=0 := by omega
theorem short_corr_budget (a b c : Rat) : a*(b+c)=a*b+a*c := by grind
theorem positive_trace_constant (p : Rat) : p-(p-1)=1 := by grind
#print axioms fourth_single_time
#print axioms fourth_long_commutator
#print axioms actual_half_commutator
#print axioms gaussian_unequal_aperture_det
#print axioms fft_dc_removal
#print axioms dc_correction_linear
#print axioms real_complex_Wick_bound
#print axioms square_fejer_majorization
#print axioms positive_cross_spectral_domination
#print axioms conjugate_signed_winding
#print axioms short_corr_budget
#print axioms positive_trace_constant
end Bgs.NativeTrueFrozenPlanckScramblingFinite

import Std
namespace Bgs.NativeOpenSpectrumGuard

theorem derivative_coefficient (n m q : Rat) :
    q-m*q/n=(1-m/n)*q := by grind

theorem bounded_motif_coefficient (b : Rat) :
    (1+2*b)/2=1/2+b := by grind

theorem dyadic_clock_sieve (e : Rat) :
    2*(e+1)-e=e+2 := by grind

theorem determinant_radius_margin :
    (1 : Rat)/4 < 1/2 ∧ (149 : Rat) < 150 ∧ (150 : Rat) < 160 := by
  decide +kernel

theorem tangent_grid_no_alias (s k m l : Int)
    (hs : 2*k < s) (hm : 0 ≤ m) (hm' : m ≤ k)
    (hl : -k ≤ l) (hl' : l ≤ k) :
    -s < m+l ∧ m+l < s := by omega

end Bgs.NativeOpenSpectrumGuard

#print axioms Bgs.NativeOpenSpectrumGuard.determinant_radius_margin

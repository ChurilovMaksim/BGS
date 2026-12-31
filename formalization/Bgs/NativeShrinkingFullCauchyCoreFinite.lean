import Lean
/-! Exact finite schedule, normalizations and scaling controls; analytic and asymptotic statements not formalized. -/
namespace Bgs.NativeShrinkingFullCauchyCoreFinite
theorem triangle_delete (a b c : Int) : (a-c).natAbs≤(a-b).natAbs+(b-c).natAbs := by
  have H := Int.natAbs_add_le (a-b) (b-c)
  have he : a-b+(b-c)=a-c := by omega
  rw [he] at H
  exact H
theorem duplicate_zero_elapsed (a : Int) : (a-a).natAbs=0 := by simp
theorem reverse_schedule (a b : Rat) : (a-b)^2=(b-a)^2 := by grind
theorem loop_cancel (a b c d : Int) : (b-a)+(c-b)+(d-c)+(a-d)=0 := by omega
theorem fractional_order (x u : Rat) (_h : 0≤u) (h2 : u≤1) (hx : 0≤x) : u*x≤x := by
 have hp := Rat.mul_nonneg (show 0≤1-u by grind) hx
 grind
theorem elapsed_two_branches (m : Nat) : m+m=2*m :=by omega
theorem secondary_horizon (t h : Rat) : (t+h)^2≤2*t^2+2*h^2 := by
 have hp : 0≤(t-h)*(t-h) := by
  by_cases h0 : 0≤t-h
  · exact Rat.mul_nonneg h0 h0
  · have h1 : 0≤h-t := by grind
    have hp1 := Rat.mul_nonneg h1 h1
    grind
 grind
theorem Wick_order_ratio (u : Nat) : 2*u+2=2*(u+1) := by omega
theorem DC_ground_width : ((1:Rat)/2)/2=1/4 := by grind
theorem Cauchy_scale_square : ((1:Rat)/4)^2=1/16 := by grind
theorem spectral_chord (x y : Rat) : (x-y)^2=x^2+y^2-2*x*y := by grind
#print axioms triangle_delete
#print axioms duplicate_zero_elapsed
#print axioms reverse_schedule
#print axioms loop_cancel
#print axioms fractional_order
#print axioms elapsed_two_branches
#print axioms secondary_horizon
#print axioms Wick_order_ratio
#print axioms DC_ground_width
#print axioms Cauchy_scale_square
#print axioms spectral_chord
end Bgs.NativeShrinkingFullCauchyCoreFinite

import Lean

/-! Exact finite pulse, signed eight-term comb, rank and scalar margin kernels
only. Not a formalization of native semiclassical transport, Brownian heat,
complex determinant squares, or analytic stability. -/
namespace Bgs.NativeFixedTimeHeat

theorem rank_split (a : Int) : 41*a - 8*(5*a) = a := by omega

theorem four_actual_clocks (a : Int) (ha : 1 ≤ a) :
    5*(41*a)<4*(11*5*a) ∧ 4*(14*5*a)<7*(41*a) := by omega

theorem pulse_weights_cleared :
    (16*15^2=3600 ∧ 16*35^2=19600 ∧ 16*27^2=11664 ∧ 16*7^2=784) := by decide

theorem signed_eight_term (a b c d e f g h : Int)
    (hcd : d ≤ c) (hef : f ≤ e) (hgh : h ≤ g) :
    a-b ≤ a-b+c-d+e-f+g-h := by omega

theorem signed_eight_term_abs (a b c d e f g h : Int)
    (hcd : d ≤ c) (hef : f ≤ e) (hgh : h ≤ g) :
    a-b ≤ -( -a+b-c+d-e+f-g+h ) := by omega

theorem haar_pulse_exact (q : Int) :
    8*(4*q+1)^3-32*(8*q*(q-1)*(2*q-1)+36*q*(q-1)+27*q)=128*q+8 := by grind

theorem haar_pulse_defect_pos (q : Int) (hq : 0 ≤ q) :
    0 < 128*q+8 := by omega

theorem four_rational_bounds :
    20559569051658031*10000>6032*34081997929175000 ∧
    75689161278010697*10000>5551*136327991716700000 ∧
    17166348177782757*10000>5036*34081997929175000 ∧
    214192212146519591*10000>4489*477147971008450000 := by decide

theorem canonical_whole_strict :
    5*102058670810449330068951262456193877537821 >
    31*16411773804403304479566594395403125000000 := by decide

theorem comparison_twice :
    31*3>2*8*5 := by decide

theorem positive_extra_term (base add : Int) (h : 0 ≤ add) :
    base ≤ base+add := by omega

theorem exact_reciprocal_defect (x y h k : Int) (s : x+y=h+k) :
    x-h = -(y-k) := by omega

#print axioms rank_split
#print axioms four_actual_clocks
#print axioms pulse_weights_cleared
#print axioms signed_eight_term
#print axioms signed_eight_term_abs
#print axioms haar_pulse_exact
#print axioms haar_pulse_defect_pos
#print axioms four_rational_bounds
#print axioms canonical_whole_strict
#print axioms comparison_twice
#print axioms positive_extra_term
#print axioms exact_reciprocal_defect
end Bgs.NativeFixedTimeHeat

import Lean

/-! Exact two-channel adjugate, superposition and parity-nulling core; analytic specialization is separate. -/
namespace Bgs.AlgebraicReadout
theorem adjugateParity (a b c d : Int) :
 (d*a-b*c, d*b-b*d, a*c-c*a, a*d-c*b)=(a*d-b*c,0,0,a*d-b*c) := by
   apply Prod.ext <;> simp <;> grind
theorem detChannels (a b c d e f g h : Int) :
 (a*e+b*g)*(c*f+d*h)-(a*f+b*h)*(c*e+d*g)=(a*d-b*c)*(e*h-f*g) := by grind
theorem rowRecombination (a b x y u v : Int) :
 (a*x+b*y)*u+(a*x+b*y)*v=(a*x+b*y)*(u+v) := by grind
theorem firstRead (c d x y : Int) : (c*x+d*y)-d*y=c*x := by grind
theorem nulledTotals (a b x y : Int) (ha : a=0) (hb : b=0) : a*x+b*y=0 := by simp [ha,hb]
theorem trueSideError (output expected bound : Int)
    (h₁ : output-expected≤bound) (h₂ : -(output-expected)≤bound) :
    expected-bound≤output ∧ output≤expected+bound := by omega
#print axioms adjugateParity
#print axioms detChannels
#print axioms rowRecombination
#print axioms firstRead
#print axioms nulledTotals
#print axioms trueSideError
end Bgs.AlgebraicReadout

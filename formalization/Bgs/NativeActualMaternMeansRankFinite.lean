import Lean

/-! Exact finite statements underlying rationally scaled physical Matérn means.
This file does not formalize Lindemann–Weierstrass, the infinite physical
transport limit, or the complete transcendence-degree argument. -/
namespace Bgs.NativeActualMaternMeansRank

def jetPoly (j : Nat) (z : Rat) := z^j*(1+z-(j:Rat))
def det2 (a b c d : Rat) := a*d-b*c
def det3 (a b c d e f g h i : Rat) := a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

theorem exchange (q r x y : Rat) :
    (q*x+r*y)-(q*y+r*x)=(q-r)*(x-y) := by grind

theorem strictRearrangement (q r x y : Rat) (h : r<q) (k : x<y) :
    q*x+r*y<q*y+r*x := by
 have hp : 0 < (q-r)*(y-x) := Rat.mul_pos (by grind) (by grind)
 grind

theorem monomialRecovery (j : Nat) (z : Rat) :
    jetPoly j z+((j:Rat)-1)*z^j=z^(j+1) := by
 unfold jetPoly
 rw [Rat.pow_succ]
 grind

theorem confluentTwo (x y : Rat) :
  det2 (1+x) (1+y) (x*x) (y*y)=(y-x)*(x+y+x*y) := by
 unfold det2
 grind

theorem confluentThree (x y z : Rat) :
  det3 (1+x) (1+y) (1+z) (x*x) (y*y) (z*z)
    (x*x*(x-1)) (y*y*(y-1)) (z*z*(z-1)) =
    (y-x)*(z-x)*(z-y)*(x*y+x*z+y*z+x*y*z) := by
 unfold det3
 grind

theorem baselineKernelIdentity (t x : Rat) :
    (1+t*x)+(-t*x)=1 := by grind

theorem duplicateDerivativeFail (a b : Rat) : det2 a b a b=0 := by
 unfold det2
 grind

theorem sparseSecondZero : jetPoly 2 1=0 := by decide +kernel

theorem positiveKernelScaleSharpFactor (x : Rat) :
  27*(1+x)^4-256*x^3=(x-3)^2*(27*x*x+14*x+3) := by grind

theorem bareBenchmarkGap :
   (157511996:Rat)/7245215-(8:Rat)/3 = 414574268/21735645 := by decide +kernel

def pairChecks : Bool := ((List.range 15).drop 1).all fun x =>
  ((List.range 17).drop (x+1)).all fun y =>
    let a : Rat := x
    let b : Rat := y
    decide (det2 (1+a) (1+b) (a*a) (b*b)>0)
theorem pairGridPositive : pairChecks=true := by decide +kernel

end Bgs.NativeActualMaternMeansRank
#print axioms Bgs.NativeActualMaternMeansRank.exchange
#print axioms Bgs.NativeActualMaternMeansRank.strictRearrangement
#print axioms Bgs.NativeActualMaternMeansRank.monomialRecovery
#print axioms Bgs.NativeActualMaternMeansRank.confluentTwo
#print axioms Bgs.NativeActualMaternMeansRank.confluentThree
#print axioms Bgs.NativeActualMaternMeansRank.baselineKernelIdentity
#print axioms Bgs.NativeActualMaternMeansRank.duplicateDerivativeFail
#print axioms Bgs.NativeActualMaternMeansRank.sparseSecondZero
#print axioms Bgs.NativeActualMaternMeansRank.positiveKernelScaleSharpFactor
#print axioms Bgs.NativeActualMaternMeansRank.bareBenchmarkGap
#print axioms Bgs.NativeActualMaternMeansRank.pairGridPositive

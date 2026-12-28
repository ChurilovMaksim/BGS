import Lean

/-! Scoped finite algebra for the rank-defect surgery and mixed pairing law.
The unitary/analytic/measure limit is not a Lean theorem in this module. -/
namespace Bgs.NativeFiniteRankDefectMarkFinite

/-- The four Frobenius blocks give the exact cost 4s: both linear terms cancel. -/
theorem exactCost (s d t : Rat) :
  (s+d-2*t)+(s-d)+(s-d)+(s+d+2*t)=4*s := by grind

/-- Scalar slow defect across each mismatched pair. -/
theorem productTwo (x y : Rat) : (1-x)*(1-y)-1= -(x+y)+x*y := by grind

/-- At first order the count of mismatched pairs adds. -/
theorem matchCount (s a b : Rat) : -(s*a)-(s*b)= -(s*(a+b)) := by grind

/-- Finite cycle exponent loses one power from the first nontrivial relative permutation. -/
theorem cyclePower (k c : Nat) (h : c+1≤k) : c+2≤k+1 := by omega

/-- For a standard proper Gaussian plus an independent unit phase, the radial fourth moment
is 7 rather than the Gaussian value 8 at its variance 2. -/
theorem scarFourth : (2:Nat)+1+4=7 ∧ 2*2^2=8 ∧ 7≠8 := by decide

end Bgs.NativeFiniteRankDefectMarkFinite

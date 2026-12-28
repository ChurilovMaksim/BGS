import Std
/- Finite normalization and lattice certificate of 62398fef / cb5497b3.
   The limit and physical chaos assertion are not formalized here. -/
namespace BGS.NativePositivePairProjectiveAnchorFinite

/-- The nonzero anchor characters (7,0), Be2=(2,3) and e2 generate e1. -/
theorem firstCoframe (x y : Int) : 7*x - 3*(2*x+3*y) + 9*y = x := by omega

/-- Subtracting the (B-I)e2 and (B-I)e1 tests extracts twice the tested coordinate. -/
theorem secondHalfGrid (x y h k : Int) (a : 2*x+4*y=h) (b : 2*x+2*y=k) :
    2*y=h-k := by omega

/-- Clearing a common phase-distance denominator gives the 1/3000 separation. -/
theorem reflectedMargin (res scale e1 e2 both test : Nat)
    (a : e1 ≤ 13*(200*res)) (b : e2 ≤ 200*res)
    (c : both≤e1+e2) (d : test≤100*res) (e : scale≤both+test) :
    scale≤3000*res := by omega

/-- On the odd 41-grid, reducing twice the integer midpoint returns the sum. -/
theorem actualOddMidpoint (i j : Nat) : (2*(21*(i+j)))%41=(i+j)%41 := by omega

/-- Two positive insertions preserve the difference and translate the midpoint. -/
theorem pairedShift (i j b : Int) : (j+b)-(i+b)=j-i ∧ (i+b)+(j+b)=i+j+2*b := by omega

/-- The character ratio cannot be either sign when both true components have
    positive rationally certified absolute lower bounds. -/
theorem twoSigns (realPart imagPart s : Int) (a : realPart≠0) (b : imagPart≠0)
    (h : s=1 ∨ s= -1) :
    ¬ (realPart=s*realPart ∧ -imagPart=s*imagPart) := by
  rcases h with hp|hm
  · subst s; simp; omega
  · subst s; simp; omega

theorem finiteNativeGap : (25:Nat)^2<41*4^2 := by decide

end BGS.NativePositivePairProjectiveAnchorFinite

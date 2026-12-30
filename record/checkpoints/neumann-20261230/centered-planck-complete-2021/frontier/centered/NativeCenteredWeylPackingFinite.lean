import Lean
/-! Exact finite constituent algebra. The file proves for all finite lists the
rank/trace variance identity, the elementary shifted-frame algebra, and marked
variance normalizations. It does not formalize phase equidistribution or BGS. -/
namespace Bgs.NativeCenteredWeylPackingFinite

def moments (xs : List Int) : Int := (xs.map (fun x => x^2)).sum

def pairSquares : List Int → Int
  | [] => 0
  | a::xs => (xs.map (fun x => (a-x)^2)).sum + pairSquares xs

theorem shiftSquares (a : Int) (xs : List Int) :
  (xs.map (fun x => (a-x)^2)).sum =
    (xs.length:Int)*a^2 - 2*a*xs.sum + moments xs := by
  induction xs with
  | nil => simp [moments]
  | cons b xs ih =>
    simp [moments] at ih ⊢
    grind

theorem traceRankVariance (xs : List Int) :
  (xs.length:Int)*moments xs - xs.sum^2 = pairSquares xs := by
  induction xs with
  | nil => simp [moments, pairSquares]
  | cons a xs ih =>
    simp only [List.length_cons, List.sum_cons, pairSquares, shiftSquares]
    simp [moments] at ih ⊢
    grind

theorem pointSquare (a : Int) : 0 ≤ a*a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

theorem shiftedTwoFrame (x y b : Rat) :
   x*x+x*y-b*b-b*b=(x-b)*(x-b)+(x-b)*(y-b)+b*(3*x+y-4*b) := by grind

theorem signedFourthOrientation (a b : Int) : (a-b)^2+(a+b)^2=2*(a^2+b^2) := by grind

theorem traceCentralDeficit (s e q g : Rat) (h : g*s ≤ g*e+q) :
  g*(s-e) ≤ q := by grind

theorem twoCenterDeficit (s e e' q q' g : Rat)
  (h : 2*g*s ≤ g*(e+e')+q+q') : g*(2*s-e-e') ≤ q+q' := by grind

theorem meanSecondEighth (mu v : Rat) (h : v ≤ 2*mu^2) :
   v/8 ≤ (mu/2)^2 := by grind

theorem moyalTwoFactors (n u w : Rat) (hn : n ≠ 0) :
  n*w^4*(u/n)^2=(w^4*u^2)/n := by grind

#print axioms shiftSquares
#print axioms traceRankVariance
#print axioms pointSquare
#print axioms shiftedTwoFrame
#print axioms signedFourthOrientation
#print axioms traceCentralDeficit
#print axioms twoCenterDeficit
#print axioms meanSecondEighth
#print axioms moyalTwoFactors
end Bgs.NativeCenteredWeylPackingFinite

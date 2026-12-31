import Lean

/-! Finite rational scaling tests for the arbitrary-component-density extension.
The matrix Gaussian distribution, ergodic decomposition, analytic weak convergence
and heat relaxation are mathematical proofs in the companion, not formalized here. -/
namespace Bgs.ArbitraryDensityHeatFinite

theorem varianceScale (a s : Rat) : a*a*s = a*(a*s) := by grind

theorem successiveAgeScale (a b s : Rat) : (a*b)*(a*b)*s = a*a*(b*b*s) := by grind

theorem compositionDensity (a b r : Rat) (ha : a ≠ 0) (hb : b ≠ 0) :
  (r/a)/b = r/(a*b) := by
  grind

def weighted (w a : List Rat) : Rat :=
  match w,a with
  | [],_ => 0
  | _,[] => 0
  | x::xs,y::ys => x*y+weighted xs ys

theorem weightedScale (w a : List Rat) (r : Rat) :
    weighted w (a.map (fun x => r*x)) = r*weighted w a := by
  induction w generalizing a with
  | nil => simp [weighted]
  | cons x xs ih =>
    cases a with
    | nil => simp [weighted]
    | cons y ys => simp [weighted, ih]; grind

#print axioms varianceScale
#print axioms successiveAgeScale
#print axioms compositionDensity
#print axioms weightedScale
end Bgs.ArbitraryDensityHeatFinite

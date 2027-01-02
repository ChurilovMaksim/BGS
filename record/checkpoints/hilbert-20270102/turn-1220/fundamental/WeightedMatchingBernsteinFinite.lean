import Lean

/-! Finite algebraic and counting kernels for the signed pair Bernstein method.
This file does not formalize probability, the determinantal process or the analytic limit. -/
namespace Bgs.WeightedMatchingBernsteinFinite

theorem twoEndpointFreeColor (du dv used : Nat) (hd : 0 < du) (he : 0 < dv)
    (hu : used ≤ (du-1)+(dv-1)) (D : Nat) (a : du ≤ D) (b : dv ≤ D) :
    used < 2*D := by omega

theorem loopFreeColor (d used D : Nat) (h : 0 < d) (hd : d ≤ D)
    (hc : used ≤ d-1) : used < D := by omega

theorem copyColorBudget (Q G d c : Nat) (h : d ≤ Q*G) (hc : c ≤ 2*d) :
    c ≤ 2*Q*G := by grind

theorem sumFloorBudget (xs : List (Nat × Nat)) (h : ∀ z ∈ xs, z.1 ≤ z.2) :
    (xs.map Prod.fst).sum ≤ (xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons x r ih =>
    have h0 := h x (by simp)
    have h1 := ih (by intro z hz; exact h z (by simp [hz]))
    simp; omega

theorem pairMomentArithmetic (x y : Rat) : 2*x*y ≤ x^2+y^2 := by
  by_cases h : 0 ≤ x-y
  · have hh := Rat.mul_nonneg h h
    grind
  · have h' : 0 ≤ y-x := by grind
    have hh := Rat.mul_nonneg h' h'
    grind

theorem signedPartCombine (p n t : Rat) : 2*t*(p-n) = 2*t*p + (-2*t)*n := by grind

theorem productDecreasingRat (x y a b : Rat) (hx : 0≤x) (ha : x≤a)
    (hy : 0≤y) (hb : y≤b) : x*y ≤ a*b := by
  have h1 := Rat.mul_nonneg (show 0≤a-x by grind) hy
  have h2 := Rat.mul_nonneg (show 0≤a by grind) (show 0≤b-y by grind)
  grind

theorem centeredDiscreteLaplace (u v p : Rat) :
    p*(u-(p*u+(1-p)*v))+(1-p)*(v-(p*u+(1-p)*v))=0 := by grind

theorem squareMomentStop (t w M : Rat) :
    (t*w)^2*M=(w^2)*(t^2*M) := by grind

theorem matchingHolderscale (a b : Rat) (ha : 0≤a) (hb : a≤2*b) :
    a*a≤4*b*b := by
  have h := Rat.mul_nonneg (show 0≤2*b-a by grind) (show 0≤2*b+a by grind)
  grind

theorem squareRootMomentBudget (p n : Rat) : 2*p*n ≤ p^2+n^2 := pairMomentArithmetic p n

theorem forbiddenSignedNA : (1:Rat)*3-1*2 > 0 := by grind
theorem loopOrientContainsDiagonal (n : Nat) : n*(n-1)+n = n*n := by
  cases n with
  | zero => decide
  | succ k => simp; grind

#print axioms twoEndpointFreeColor
#print axioms loopFreeColor
#print axioms copyColorBudget
#print axioms sumFloorBudget
#print axioms pairMomentArithmetic
#print axioms signedPartCombine
#print axioms productDecreasingRat
#print axioms centeredDiscreteLaplace
#print axioms squareMomentStop
#print axioms matchingHolderscale
#print axioms squareRootMomentBudget
#print axioms forbiddenSignedNA
#print axioms loopOrientContainsDiagonal
end Bgs.WeightedMatchingBernsteinFinite

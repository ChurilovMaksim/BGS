import Lean

/-! Finite algebra guards for moving partial coordinate permutation
  matchings. The asymptotic Poisson scale, spectral estimates and the
  complete native primitive force sum are not formalized here. -/
namespace Bgs.PositionPermutationShadowFinite

theorem complementMass (p q w : Rat) :
  1-p-q+w=(1-p)*(1-q)+(w-p*q) := by grind

/-- The arithmetic inequality used to sum cyclic entry/exit leg products.
    The hypothesis is supplied by the nonnegative square (x-y)^2. -/
theorem cyclicCauchyTerm (x y : Rat) (h : 0≤(x-y)*(x-y)) :
  2*x*y≤x*x+y*y := by grind

/-- The genuine row outside a moved support is the negative of its missing
    part, not just small by Cauchy. -/
theorem orthogonalRowRemainder (a b : Rat) (h : a+b=0) : a = -b := by grind

/-- An absolutely summable run family can be majorized by the product of
    (1+activity), whose expansion factorizes by independent inclusion. -/
def zeta : List Rat → Rat
 | [] => 1
 | a::xs => zeta xs + a*zeta xs

def prod : List Rat → Rat
 | [] => 1
 | a::xs => (1+a)*prod xs

theorem intervalSubsetBoundCore : (xs : List Rat) → zeta xs=prod xs
 | [] => rfl
 | a::xs => by simp only [zeta,prod,intervalSubsetBoundCore xs]; grind
end Bgs.PositionPermutationShadowFinite

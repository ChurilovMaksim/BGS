import Lean

/-! Fresh finite constituent guards for recovered regularized Clark mean transfer.
The complex-analytic, log/discriminant, spectral and native asymptotic arguments
are not asserted as formalized. -/
namespace Bgs.RegularizedClarkTransferFinite

theorem radialSquare (r c : Rat) :
    1+r^2-2*r*c = (1-r)^2+r*(2-2*c) := by
  grind

theorem radialGap (r c : Rat) :
    r*(2-2*c) ≤ 1+r^2-2*r*c := by
  have hs : 0 ≤ (1-r)^2 := by
    by_cases hr : r ≤ 1
    · have h := Rat.mul_nonneg (show 0 ≤ 1-r by grind) (show 0 ≤ 1-r by grind)
      grind
    · have h := Rat.mul_nonneg (show 0 ≤ r-1 by grind) (show 0 ≤ r-1 by grind)
      grind
  grind

theorem twoRootTransfers (pin exterior twist meanRoot cap : Rat)
    (h₁ : pin ≤ exterior+cap) (h₂ : exterior ≤ twist+cap)
    (h₃ : twist ≤ meanRoot) :
    pin ≤ meanRoot+2*cap := by
  grind

theorem squareBound (x y : Rat) (hx : 0 ≤ x) (hxy : x ≤ y) :
    x^2 ≤ y^2 := by
  have h := Rat.mul_nonneg (show 0 ≤ y-x by grind) (show 0 ≤ y+x by grind)
  grind

#print axioms radialSquare
#print axioms radialGap
#print axioms twoRootTransfers
#print axioms squareBound
end Bgs.RegularizedClarkTransferFinite


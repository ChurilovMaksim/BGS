import Lean
/-! Bounded finite rational algebra only. The complex canonical PV moment
  bounds, Jacobi transform, strong Szego upper, holomorphic continuation,
  and infinite-process retrospective theorem are not formalized here. -/
namespace Bgs.OnePhaseRetrospectiveFinite

-- Exact moving logarithmic-ratio energy algebra for a unit complex phase.
theorem movingEnergyNorm (r c s : Rat) (h : c^2+s^2=1) :
  (1-r*c)^2+(r*s)^2=(1-r)^2+2*r*(1-c) := by grind

-- Each log-absolute Fourier coefficient has factor 1/2, not 1.
theorem halfEnergyCoefficient (t : Rat) :
  ((1:Rat)/2)^2*(2*t)=t/2 := by grind

-- Centered exponents allow both integral and half-integral shifts.
theorem parityCentered (n k j : Int) :
  (2*k-(n-1))-(2*j-(n-1))=2*(k-j) := by omega

-- Ratio comparison constants cancel per half-plane in a balanced pair.
theorem balancedRatioConstant (a b k : Rat) (hb : b≠0) (hk : k≠0) :
  (k*a)/(k*b)=a/b := by grind

-- The central phase inversion uses a genuine mixed corner cancellation.
theorem rectangleCorner (a b c d : Rat) :
  (a+c)-(a+d)-(b+c)+(b+d)=0 := by grind

-- Finite interlacing error in count cannot change limiting density.
theorem densityFromCount (x y l : Rat) (hl : 0<l) (h1 : x-y ≤ 1) :
  x/l - y/l ≤ 1/l := by
  have hp : 0 < l⁻¹ := Rat.inv_pos.mpr hl
  have hn : 0 ≤ l⁻¹ := by grind
  have hm := Rat.mul_le_mul_of_nonneg_right h1 hn
  grind

#print axioms movingEnergyNorm
#print axioms halfEnergyCoefficient
#print axioms parityCentered
#print axioms balancedRatioConstant
#print axioms rectangleCorner
#print axioms densityFromCount
end Bgs.OnePhaseRetrospectiveFinite

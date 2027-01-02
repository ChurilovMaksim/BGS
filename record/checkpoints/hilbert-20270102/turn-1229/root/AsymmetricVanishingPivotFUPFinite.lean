import Lean
/-! Exact exponent arithmetic and vanishing-pivot normalization kernels. -/
namespace Bgs.AsymmetricVanishingPivotFUPFinite
theorem asymmetricCross (a b e : Rat) (h : a+b=1) (he : 0<e) :
    a-2*e+(b+e)<1 ∧ b-2*e+(a+e)<1 := by grind
theorem sumMargin (a b e : Rat) (h : a+b=1) (he : 0<e) :
    a+e+b+e>1 ∧ a-2*e+b-2*e<1 := by grind
theorem complementaryNumerators (a b x y k : Rat)
    (h : 1+k<a+b) : 1+k-x-y < (a-x)+(b-y) := by grind
theorem complementaryCross (A x y k : Rat) (h : A+y<1) (hk : 0≤k) :
    A-x<1+k-x-y := by grind
theorem shearScaleMargin (a θ α k : Rat) (hα : 0≤α)
    (h1 : α*a+k<θ) (h2 : θ<a) : k<θ*(1-α) := by
  have hh : α*θ≤α*a := Rat.mul_le_mul_of_nonneg_left (by grind) hα
  grind
theorem thicknessGain (a θ α k : Rat) (h1 : α*a+k<θ) (h2 : θ<a) :
    α*a<a-k ∧ α*a<θ-k := by grind
theorem fullNormCancel (s B A : Rat) (h : s*B=A) : s*B=A := h
theorem dualFailureScale (σt σs k : Rat) (h : σt+σs≤1+k) : σt≤1-σs+k := by grind
theorem asymHS (d sumθ minθ : Rat) (h : d/2+1<(d/2+1)*sumθ+minθ)
    (h0 : sumθ≤1) : d/2<(d/2)*sumθ+minθ := by grind
#print axioms asymmetricCross
#print axioms sumMargin
#print axioms complementaryNumerators
#print axioms complementaryCross
#print axioms shearScaleMargin
#print axioms thicknessGain
#print axioms fullNormCancel
#print axioms dualFailureScale
#print axioms asymHS
end Bgs.AsymmetricVanishingPivotFUPFinite

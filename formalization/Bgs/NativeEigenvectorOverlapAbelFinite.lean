import Std
/-! Exact finite arithmetic of the positive Fourier center and weighted
return budget. Not a formalization of the spectral theorem or Poisson kernel. -/
namespace Bgs.NativeEigenvectorOverlapAbelFinite

/-- A nonnegative Fourier coefficient is maximized at cosine one. -/
theorem positiveCenter (a c : Int) (ha : 0≤a) (hc : c≤1) : a*c≤a := by
  have h := Int.mul_le_mul_of_nonneg_left hc ha
  simpa using h

/-- Two nonnegative localized returns add monotonically inside an Abel budget. -/
theorem twoReturnBudget (x y b : Rat) (hx : 0≤x) (hy : 0≤y)
    (h : x+y≤b) : x≤b ∧ y≤b := by grind

/-- The full-to-centered diagonal mass removes exactly one scalar. -/
theorem scalarMass (n : Nat) (hn : 0<n) : n-1+1=n := by omega

end Bgs.NativeEigenvectorOverlapAbelFinite
#print axioms Bgs.NativeEigenvectorOverlapAbelFinite.positiveCenter
#print axioms Bgs.NativeEigenvectorOverlapAbelFinite.twoReturnBudget
#print axioms Bgs.NativeEigenvectorOverlapAbelFinite.scalarMass

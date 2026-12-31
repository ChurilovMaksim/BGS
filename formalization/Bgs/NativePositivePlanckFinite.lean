import Lean

/-! Exact finite rational slices of the positive Planck spectral certificate.
    Includes a nonlinear minimum, finite rank loss, and two corrections.
    Neither the matrix spectral input nor the Gaussian asymptotics is formalized here. -/
namespace Bgs.NativePositivePlanckFinite

/-- Two-dimensional positive Gram after rotating the evaluation vector to the first axis. -/
theorem square_completion (a b c x y : Rat) :
    c * (a*x^2 + 2*b*x*y + c*y^2) = (a*c-b^2)*x^2 + (b*x+c*y)^2 := by grind

/-- Exact optimum on a normalized affine fiber, and a rational minimizing witness. -/
theorem point_minimum (a b c x y : Rat) (hdet : 0 ≤ a*c-b^2)
    (hx : 1 ≤ x^2) :
    a*c-b^2 ≤ c*(a*x^2+2*b*x*y+c*y^2) := by
  rw [square_completion]
  have h := Rat.mul_nonneg hdet (show 0 ≤ x^2-1 by grind)
  have hs : 0 ≤ (b*x+c*y)^2 := Lean.Grind.OrderedRing.sq_nonneg
  grind

/-- The saturating mass removes exactly one rank direction, not a scalar shift. -/
theorem rank_one_boundary (a b c w : Rat) (hw : c*w=a*c-b^2) :
    (a-w)*c-b^2=0 := by grind

/-- It is impossible to add an additional strictly positive point mass. -/
theorem excess_indefinite (a b c w e : Rat) (hc : 0<c) (he : 0<e)
    (hw : c*w=a*c-b^2) : (a-(w+e))*c-b^2<0 := by
  have h := Rat.mul_pos he hc
  grind

/-- Algebraic form of the linear Toeplitz edge correction (scaled no denominators). -/
theorem toeplitz_edge (n s a b : Rat) : n*(n-s)*a+n*(n-s)*b =
    n^2*(a+b)-n*s*(a+b) := by grind

/-- A rank one with real/imaginary Fourier sum is the squared Dirichlet term. -/
theorem squared_dirichlet (r i c s : Rat) (h : c^2+s^2=1) :
   (r*c-i*s)^2+(r*s+i*c)^2=r^2+i^2 := by
  have h1 := congrArg (fun z : Rat => z*r^2) h
  have h2 := congrArg (fun z : Rat => z*i^2) h
  grind

/-- The quadratic reciprocal remainder for the linearized inverse. -/
theorem reciprocal_expansion (p d q z : Rat) (hp : p*q=1) (hz : (p+d)*z=1) :
   z = q-d*q^2+d^2*q^2*z := by
  have h1 := congrArg (fun x : Rat => x*q*z) hp
  have h2 := congrArg (fun x : Rat => x*q) hz
  have h3 := congrArg (fun x : Rat => x*(d*q)) h1
  have h4 := congrArg (fun x : Rat => x*(d*q)) h2
  grind

end Bgs.NativePositivePlanckFinite

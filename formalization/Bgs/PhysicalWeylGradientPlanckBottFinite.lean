import Lean

/-! Finite exact exponent and topology kernels. The actual Gaussian
Berezin twirl, adaptive Egorov, positive frame estimates and homotopy
remain analytic in the proof source. -/
namespace Bgs.PhysicalWeylGradientPlanckBottFinite

/-- Rational exponents ell=u/v and R=N^((v+2u)/(4v)):
all the adaptive cutoff, frame and Moyal residual exponent numerators
are negative under the coherent hypothesis 2u<v. -/
theorem adaptiveResidualExponents (u v : Int) (h : 2*u<v) :
    4*u-(v+2*u)<0 ∧
    (v+2*u)-2*v<0 ∧
    4*u+(v+2*u)-4*v<0 ∧
    3*(v+2*u)+4*u-8*v<0 := by omega

/-- No invariant integral winding for the actual hyperbolic cohomology. -/
theorem catWinding (x y : Int) (hx : x=3*x+2*y) (hy : y=4*x+3*y) :
    x=0 ∧ y=0 := by omega

/-- The same applies in the inverse Egorov orientation. -/
theorem inverseCatWinding (x y : Int) (hx : x=3*x-2*y) (hy : y=(-4)*x+3*y) :
    x=0 ∧ y=0 := by omega

/-- A continuous real phase difference constrained within strict integer
distance one from zero has integer branch zero. -/
theorem zeroLiftBranch (k : Int) (h1 : -1<k) (h2 : k<1) : k=0 := by omega

end Bgs.PhysicalWeylGradientPlanckBottFinite

#print axioms Bgs.PhysicalWeylGradientPlanckBottFinite.adaptiveResidualExponents
#print axioms Bgs.PhysicalWeylGradientPlanckBottFinite.catWinding
#print axioms Bgs.PhysicalWeylGradientPlanckBottFinite.inverseCatWinding
#print axioms Bgs.PhysicalWeylGradientPlanckBottFinite.zeroLiftBranch

/- Scoped exact finite arithmetic for actual geometric pulse coding.
No formalization of the Duhamel or infinite holonomy limit is claimed. -/
import Std
namespace Bgs.GeometricMultipulseHolonomy

/-- The two real fractional-Weyl triples have opposite symplectic phases
under the true bare B and any integral power. This proves the basic B step
by exact algebra (iterate for any signed clock with the inverse). -/
theorem symplectic (a b c d : Int) :
    (3*a+2*b)*(4*c+3*d)-(4*a+3*b)*(3*c+2*d)=a*d-b*c := by
  grind

/-- A scaled version of the nonaccumulating conditional mean recursion
with contraction rho=1/8; accumulated error remains bounded, not s*error. -/
theorem conditionalMeanInvariant (x y e : Nat) (hx : 7*x≤8*e)
    (hy : 8*y≤x+8*e) : 7*y≤8*e := by omega

theorem conditionalMeanResidual (x y e p : Nat) (hx : 7*x≤8*e+p)
    (hy : 8*y≤x+8*e) : 8*(7*y-8*e)≤p := by omega

/-- Last nonzero unstable digit dominates all previous digits after geometric
spacing. This is the exact scaled-sign guard, not a proof of the irrational
component norm lower bound. -/
theorem lastDominance (a prior bound : Int)
    (ha : a>bound) (hp : prior≥-bound) : a+prior>0 := by omega

theorem physicalOddAndEvenSeam (m : Nat) :
    (m/2)+(m-m/2)=m ∧ (m/2≤m-m/2) ∧ (m-m/2≤m/2+1) := by omega

/-- The ordinary finite integer code has distinct final labels if the
actual lattice minimum exceeds all differences. -/
theorem separatedResidues (a b p : Nat) (ha : a<p) (hb : b<p)
    (h : a%p=b%p) : a=b := by
  simpa [Nat.mod_eq_of_lt ha,Nat.mod_eq_of_lt hb] using h

end Bgs.GeometricMultipulseHolonomy

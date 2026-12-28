import Lean

/-! Scoped finite algebra for the sine color-reference calculator. Includes a general
finite pair list variance identity, the two-site determinantal expansion and the
threshold balancing step. No stochastic process, infinite determinant or convergence
rate is asserted as a Lean theorem. -/
namespace Bgs.SineColorFredholmCalibrationFinite

structure PairTerm where
  w : Rat
  x : Rat
  y : Rat

def tsum (f : PairTerm → Rat) : List PairTerm → Rat
 | [] => 0
 | p :: ps => f p + tsum f ps

theorem pairVariance (ps : List PairTerm) :
    tsum (fun p => p.w*(p.x-p.y)^2) ps =
      tsum (fun p => p.w*p.x^2) ps + tsum (fun p => p.w*p.y^2) ps -
      2*tsum (fun p => p.w*p.x*p.y) ps := by
  induction ps with
  | nil => simp [tsum]; grind
  | cons p ps ih => simp only [tsum,ih]; grind

theorem matchingMarginalVariance (ps : List PairTerm)
    (h : tsum (fun p => p.w*p.x^2) ps = tsum (fun p => p.w*p.y^2) ps) :
    tsum (fun p => p.w*(p.x-p.y)^2) ps =
      2*(tsum (fun p => p.w*p.x^2) ps-tsum (fun p => p.w*p.x*p.y) ps) := by
  have hh := pairVariance ps
  grind

/-- The order-two finite Fredholm expansion, e.g. for an arbitrary real symmetric
DPP contraction with diagonal a,b and off-diagonal c. -/
theorem twoSiteDeterminant (a b c h k : Rat) :
    (1+h*a)*(1+k*b)-h*c*k*c = 1+h*a+k*b+h*k*(a*b-c*c) := by grind

/-- The same expansion by the four possible occupancy configurations. -/
theorem twoSiteExpectation (a b c h k : Rat) :
  let p:=a*b-c*c
  (1-a-b+p)+(a-p)*(1+h)+(b-p)*(1+k)+p*(1+h)*(1+k)
    = (1+h*a)*(1+k*b)-h*c*k*c := by dsimp; grind

/-- The Chebyshev bound in units where d is the threshold buffer, controlling
variance+mean-square divided by R². Balancing gives a residual of one more d. -/
theorem balancedThreshold (p d A R B : Rat) (hd : 0<d) (hR : 0<R)
    (hm : A=d*d*d*R*R)
    (hp : (p-B*d)*(R*R*d*d) ≤ A) : p ≤ (B+1)*d := by
  by_cases h : p ≤ (B+1)*d
  · exact h
  have h1 : 0 < p-(B+1)*d := by grind
  have h2 := Rat.mul_pos hR hR
  have h3 := Rat.mul_pos hd hd
  have h4 := Rat.mul_pos h1 (Rat.mul_pos h2 h3)
  grind

/-- An arithmetic finite geometric tail with no division, at arbitrary length. -/
def partialGeom (u : Rat) : Nat → Rat
 | 0 => 0
 | n+1 => 1+u*partialGeom u n

theorem partialGeomExact (u : Rat) (n : Nat) :
    (1-u)*partialGeom u n=1-u^n := by
  induction n with
  | zero => simp [partialGeom]; grind
  | succ n ih => simp only [partialGeom]; grind

end Bgs.SineColorFredholmCalibrationFinite

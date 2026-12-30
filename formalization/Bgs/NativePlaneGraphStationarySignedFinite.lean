import Lean
/-! Finite algebraic and residue kernels only. The complex contour, exact
physical kernel, stationary alias summation and asymptotic bounds are analytic. -/
namespace Bgs.NativePlaneGraphStationarySignedFinite

theorem bareEdgeQuadratic (x y : Rat) :
    -3*x*x+2*x*y-3*y*y = -2*x*x-2*y*y-(x-y)*(x-y) := by grind

theorem bareLoopQuadratic (x : Rat) : -3*x*x+2*x*x-3*x*x = -4*x*x := by grind

theorem rearrangementCross (u v p q : Rat) :
    u*p+v*q-(u*q+v*p)=(u-v)*(p-q) := by grind

theorem quotientExponent (m k l : Nat) (h : l≤k) (h' : k≤m) :
    (m-k)+(k-l)=m-l := by omega

theorem singletonInsertionExponent (j cycles : Nat) (h : cycles≤j) :
    j+1-(cycles+1)=j-cycles := by omega

theorem existingCycleInsertionExponent (j cycles : Nat) (h : cycles≤j) :
    j+1-cycles=(j-cycles)+1 := by omega

theorem representativeClock (m k : Nat) (h : k≤m) :
    k+(m-k)=m := by omega

theorem weightedMobiusFour (t : Rat) :
    1+6*t+11*t*t+6*t*t*t=(1+t)*(1+2*t)*(1+3*t) := by grind

theorem mixedPhaseCancellation (x y : Int) : x+y-x-y=0 := by omega

def zeta8Coeff (n : Int) (j : Fin 4) : Int :=
  if n % 8 = (j.val : Int) then 1
  else if n % 8 = (j.val : Int)+4 then -1 else 0

def imagePhase (r x y l : Int) : Int := (2*x-6*y)*l-3*r*l*l

def chirpPhase (r x y : Int) : Int := -3*r+r*(3*x*x-2*x*y+3*y*y)

set_option maxHeartbeats 10000000 in
/-- The four-image cyclotomic residue identity, in the basis 1,z,z²,z³ with z⁴=-1. -/
theorem fourImageResidue : ∀ (r x y : Fin 8) (j : Fin 4), r.val % 2 = 1 →
    zeta8Coeff (imagePhase r.val x.val y.val 0) j +
    zeta8Coeff (imagePhase r.val x.val y.val 1) j +
    zeta8Coeff (imagePhase r.val x.val y.val 2) j +
    zeta8Coeff (imagePhase r.val x.val y.val 3) j =
    2*zeta8Coeff (chirpPhase r.val x.val y.val) j := by decide

#print axioms bareEdgeQuadratic
#print axioms bareLoopQuadratic
#print axioms rearrangementCross
#print axioms quotientExponent
#print axioms singletonInsertionExponent
#print axioms existingCycleInsertionExponent
#print axioms representativeClock
#print axioms weightedMobiusFour
#print axioms mixedPhaseCancellation
#print axioms fourImageResidue
end Bgs.NativePlaneGraphStationarySignedFinite

import Std
/-! Exact finite arithmetic of the slow choice, centered ranks and transport.
Not a formalization of semiclassical diffusion, eigenangle analytic branches,
or the weak point-process law. -/
namespace Bgs.NativeGeneratorPhaseDiffuseRigidityFinite

/-- Rational exponents on a synthetic admissible diagonal sequence,
scaled by 32, are all negative as required. -/
theorem slowExample :
    (1-4 : Int)<0 ∧ (2-8 : Int)<0 ∧ (1-32 : Int)<0 := by decide

/-- Each complex exceptional relation costs at most two real conditions,
and the scalar condition costs one. -/
theorem realCodimensionBudget (n r h : Nat) (hc : n≤h+2*r+1) :
    n-(2*r+1)≤h := by omega

/-- Scalar removal doesn't enlarge a uniform component bound by more than two. -/
theorem scalarCenterBudget (a b M : Int)
    (ha : -M≤a ∧ a≤M) (hb : -M≤b ∧ b≤M) :
    -2*M≤a-b ∧ a-b≤2*M := by omega

/-- A finite transport bound obtained by adding three per-label bounds. -/
theorem transportAdd (x y z a b c : Nat)
    (hx : x≤a) (hy : y≤b) (hz : z≤c) : x+y+z≤a+b+c := by omega

end Bgs.NativeGeneratorPhaseDiffuseRigidityFinite
#print axioms Bgs.NativeGeneratorPhaseDiffuseRigidityFinite.slowExample
#print axioms Bgs.NativeGeneratorPhaseDiffuseRigidityFinite.realCodimensionBudget
#print axioms Bgs.NativeGeneratorPhaseDiffuseRigidityFinite.scalarCenterBudget
#print axioms Bgs.NativeGeneratorPhaseDiffuseRigidityFinite.transportAdd

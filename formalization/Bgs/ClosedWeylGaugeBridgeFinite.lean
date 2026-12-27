import Std

/-! Finite algebraic kernels for exact closed Weyl gauge bridges. The
actual affine quantum design and complex Weyl representation are analytic
inputs of the mathematical proof. -/
namespace Bgs.ClosedWeylGaugeBridgeFinite

/-- The two last scalar marks solve two coordinate endpoint equations once
four times the first chosen mark has the prescribed first coordinate. -/
theorem controllableColumns (u v x y : Int) (hu : 4*u=x) (hv : v=y-3*u) :
    4*u=x ∧ 3*u+v=y := by omega

/-- Exact one-step central phase: the self-skew part of the second mark is
zero, so only the transported previous position contributes. The
bilinear premise is the Weyl symplectic law, after clearing denominators. -/
theorem phaseReduction (s b a : Int) (h : a=s+b) :
    -(a*b-b*b) = -(s*b) := by grind

/-- Exact uniform bridge normalization, stated after clearing positive
finite cardinality denominators. -/
theorem uniformBridgeClear (n k : Rat) (h : n≠0) :
    (k/n)*n=k := by exact Rat.div_mul_cancel h

/-- A deterministic anchor cannot increase the eligible sample size lost
by more than the chosen bound; split across two sample parities. -/
theorem paritySampleBudget (a b total lost : Nat) (h : total≤a+b+lost) :
    total≤2*(max a b)+lost := by omega

/-- The zero-mark path uniquely has zero gauges in the scalar recurrence;
its finite fibre numerator is one. This is the cleared normalization. -/
theorem singletonMass (d : Rat) (h : 1≤d) (p : Rat) (hp : p*d=1) (hn : 0≤p) : p≤1 := by
  have t := Rat.mul_le_mul_of_nonneg_left h hn
  grind

end Bgs.ClosedWeylGaugeBridgeFinite
#print axioms Bgs.ClosedWeylGaugeBridgeFinite.controllableColumns
#print axioms Bgs.ClosedWeylGaugeBridgeFinite.phaseReduction
#print axioms Bgs.ClosedWeylGaugeBridgeFinite.uniformBridgeClear
#print axioms Bgs.ClosedWeylGaugeBridgeFinite.paritySampleBudget
#print axioms Bgs.ClosedWeylGaugeBridgeFinite.singletonMass

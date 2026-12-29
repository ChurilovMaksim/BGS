import Lean

/-! Finite algebraic margins in cubic coherent localization, covering and register
counts. This does not formalize smooth Egorov, the analytic packet, or the real cone. -/
namespace Bgs.ForwardCubicPacket

/-- The constant, linear, and quadratic terms of a third finite difference all cancel. -/
theorem jetCancellation (a b : Int) :
  1-3+3-1=(0:Int) ∧
  (a+3*b)-3*(a+2*b)+3*(a+b)-a=0 ∧
  (a+3*b)^2-3*(a+2*b)^2+3*(a+b)^2-a^2=0 := by grind

/-- The first Moyal bracket is alternating, for the primitive lattice characters. -/
theorem alternatingPoisson (k l : Int) : k*l-l*k=0 := by grind

/-- For det-one 2-by-2 maps the displacement Jacobian only sees the trace. -/
theorem jacobianDisplacement (a b c d : Int) (h : a*d-b*c=1) :
  (a-1)*(d-1)-b*c=2-(a+d) := by grind

/-- Cubic decay vs two-dimensional annular growth leaves one inverse dyadic factor. -/
theorem cubicShell (j : Nat) : 2^(3*j)=2^(2*j)*2^j := by
  have h : 3*j=2*j+j := by omega
  rw [h,Nat.pow_add]

/-- The combination of invariant packet errors at a separated pair of centers is additive. -/
theorem normalCutLoss (a b E : Nat) (ha : a≤E) (hb : b≤E) : a+b≤2*E := by omega

/-- Effective clock rank loss after multiplying a cap by P layers and H displaced times. -/
theorem registerLoss (P H n M R miss N : Nat) (h₁ : M≤P*R+P*H*n)
  (h₂ : N≤M+miss) : N-P*R≤miss+P*H*n := by omega

end Bgs.ForwardCubicPacket
#print axioms Bgs.ForwardCubicPacket.jetCancellation
#print axioms Bgs.ForwardCubicPacket.alternatingPoisson
#print axioms Bgs.ForwardCubicPacket.jacobianDisplacement
#print axioms Bgs.ForwardCubicPacket.cubicShell
#print axioms Bgs.ForwardCubicPacket.normalCutLoss
#print axioms Bgs.ForwardCubicPacket.registerLoss

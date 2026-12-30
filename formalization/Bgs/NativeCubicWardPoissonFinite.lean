import Lean

/-! Scoped rational algebra for the combined split-join positive cubic
identity and the marked conjugate resolvent derivative. No analytic limit,
CUE expectation, or native positive cubic mean is formalized. -/
namespace Bgs.NativeCubicWardPoissonFinite

theorem cubicCollapse (N a2 a3 : Rat) :
    6*(2*N*a2+(4/3)*a3)=12*N*a2+8*a3 := by grind

theorem holomorphicRealMoments (a2 b2 a3 ab2 : Rat)
    (h2 : a2=b2) (h3 : a3=3*ab2) :
    a2+b2=2*a2 ∧ 3*(a3+ab2)=4*a3 := by grind

theorem cubicVarianceDefect (x : Rat) :
    (x-1)*(x-1)*(x+2)=x*x*x-3*x+2 := by grind

theorem cubicVarianceFloor (x : Rat) (hx : 0≤x) :
    2*(x-1)*(x-1)≤(x-1)*(x-1)*(x+2) := by
  have hs : 0≤(x-1)*(x-1) := by
    by_cases h : 0≤x-1
    · exact Rat.mul_nonneg h h
    · have h' : 0≤1-x := by grind
      have hs' := Rat.mul_nonneg h' h'
      grind
  have hh := Rat.mul_nonneg hs hx
  grind

/-- Resolvent modulus and the height derivative recover the individual squares. -/
theorem heightSquare (b c C bd : Rat) (h : bd=2*c*C*b-2*b*b) :
    b*b=c*C*b-bd/2 := by grind

theorem heightCube (Q2 Q3 c C dq : Rat) (h : dq=4*c*C*Q2-4*Q3) :
    Q3=c*C*Q2-dq/4 := by grind

theorem markedConjugateSum (Q2 Q3 c C dq : Rat) (h : Q3=c*C*Q2-dq/4) :
    2*c*C*Q2-c*c*Q2-Q3=c*C*Q2-c*c*Q2+dq/4 := by grind

end Bgs.NativeCubicWardPoissonFinite
#print axioms Bgs.NativeCubicWardPoissonFinite.cubicCollapse
#print axioms Bgs.NativeCubicWardPoissonFinite.holomorphicRealMoments
#print axioms Bgs.NativeCubicWardPoissonFinite.cubicVarianceDefect
#print axioms Bgs.NativeCubicWardPoissonFinite.cubicVarianceFloor
#print axioms Bgs.NativeCubicWardPoissonFinite.heightSquare
#print axioms Bgs.NativeCubicWardPoissonFinite.heightCube
#print axioms Bgs.NativeCubicWardPoissonFinite.markedConjugateSum

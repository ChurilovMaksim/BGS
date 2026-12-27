import Std
import Std.Tactic

/-! Narrow integral matrix/Smith-component and algebraic-norm checks.
Not a formalization of Gibbs theory, disintegration, covering, or coherent asymptotics. -/
namespace Bgs.GibbsIntegralAffineFactorFinite

def mul (x y : Int × Int) : Int × Int :=
  (x.1*y.1+2*x.2*y.2, x.1*y.2+x.2*y.1)
def star (x : Int × Int) : Int × Int := (x.1,-x.2)

theorem quadraticNorm (a b : Int) :
    mul (a,b) (star (a,b)) = (a*a-2*b*b,0) := by
  simp [mul,star,Int.mul_neg]
  rw [Int.mul_comm b a]
  omega

theorem affineKernelTwoComponents (a : Int) : 2*a + 2*(-a) = 0 := by omega

theorem restrictedRowsThree (a : Int) :
    0+a-a=0 ∧ 2*a+2*(-a)=0 ∧ 0*0+1*a+0*(-a)=a := by omega

/-- Two independent columns; A=(1,1,1,1), B has rows (1,0,1,0),(1,0,0,0). -/
theorem rankTwoProjection (a b : Int) :
    a + (-a) + b + (-b) = 0 ∧
    ((a+b=0 ∧ a=0) ↔ (a=0 ∧ b=0)) := by omega

/-- For nonprimitive factor A=(2,2), exact mod-6 component split. -/
theorem disconnectedSix : ∀ a b : Fin 6,
    (2*(a.val+b.val))%6=0 ↔
      (a.val+b.val)%6=0 ∨ (a.val+b.val)%6=3 := by decide

/-- V=(1,-1) preserves the component, not merely its union. -/
theorem verticalPreservesSix : ∀ a b m : Fin 6,
    ((a.val+m.val)%6 + (b.val+6-m.val)%6)%6=(a.val+b.val)%6 := by decide

/-- Pell norm exclusion on a finite exact grid. -/
theorem finiteNormNonzero : ∀ a b : Fin 64,
    a.val*a.val=2*b.val*b.val → a.val=0 ∧ b.val=0 := by decide

/-- Literal coefficient cost margins (cleared rational denominators). -/
theorem actualOscMargin :
    ((10^70 : Nat)-12)*10^68 > (10^70+1)*(10^68-1) := by decide

#print axioms quadraticNorm
#print axioms affineKernelTwoComponents
#print axioms restrictedRowsThree
#print axioms rankTwoProjection
#print axioms disconnectedSix
#print axioms verticalPreservesSix
#print axioms finiteNormNonzero
#print axioms actualOscMargin
end Bgs.GibbsIntegralAffineFactorFinite

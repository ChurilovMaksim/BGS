import Lean

/-! Exact finite geometry, exponent budgets and averaged-alignment kernels for true
Planck-frequency W6 dephasing. The actual asymptotic transfer and local laws are analytic,
not asserted axioms or Lean formalizations of Anosov dynamics. -/
namespace Bgs.W6PlanckRadialJointFinite

/-- 6^(5/8) 5.7^(-11/16)<1, clearing the denominators at the sixteenth power. -/
theorem geometricHolderBudget : (6:Nat)^10 * 10^11 < 57^11 := by decide

/-- With exp(.1)<10/9 and the unstable cat eigenvalue <6, the Gibbs cylinder
cost is strictly below 1.1 log(5.7). -/
theorem cylinderBudget : (60:Nat)^10 * 10^11 < 57^11 * 9^10 := by decide

theorem manyRealStripsSaving :
    (11/10:Rat)*(8/5)-1 = 19/25 ∧ (19/25:Rat) < 4/5 := by constructor <;> grind

theorem planckWindowExponent :
    (1:Rat)-(11/10)*(4/5)=3/25 ∧ (1:Rat)+2/30<11/10 ∧ (21/20:Rat)<11/10 := by
  constructor
  · grind
  · constructor <;> grind

/-- Two positively oriented adjacent rectangles cancel the common real edge regardless
of its value. This differs from total signed prequantum curvature one. -/
theorem cancelCommonLeg (a b c d seam : Rat) :
   (a+b+seam)+(c+d-seam)=a+b+c+d := by grind

/-- Curvature evaluated on a fundamental domain detects the angular coefficient. -/
theorem fundamentalAreaSeparates (a c total realSum : Rat)
    (ht : total=1) (hr : realSum=0) (h : a*total+c*realSum=0) : a=0 := by grind

/-- Distinct real image strips cannot overlap, even when their circular phases coincide. -/
theorem disjointRealStrips (a b x eps : Rat) (h : 2*eps<b-a)
    (h₁ : x-a≤eps) (h₂ : b-x≤eps) : False := by grind

/-- In a real sign model perfectly aligned four branches have positive four-phase. -/
theorem fourSigns (a b x y : Int) (ha : a*a=1) (hb : b*b=1)
    (hx : x*x=1) (hy : y*y=1) : (a*x)*(a*y)*(b*x)*(b*y)=1 := by grind

/-- Reference-to-true branch distortion is harmless when the four bad events are pooled. -/
theorem unionDeficit (p d q c : Rat) (hc : 0≤c) (hp : p ≤ c*q) (hq : q ≤ 8*d) :
    p≤8*c*d := by
  have hh := Rat.mul_le_mul_of_nonneg_left hq hc
  grind

/-- Untwisted mixing transfers the average deficit to a global supremum loss. -/
theorem averageToSup (v bar eps err : Rat) (hb : bar≤1-eps)
    (hv : v≤bar+err) (he : 2*err≤eps) : v≤1-eps/2 := by grind

/-- Dropping an extensive O(N^-1) real correction at frequency N is not legitimate. -/
theorem quarterTurn (N x : Rat) (hn : N≠0) :
    N*(x+1/(4*N))-N*x=1/4 := by
  have h4 : 4*N≠0 := by grind
  have h := Rat.div_mul_cancel (a := 1) h4
  grind

end Bgs.W6PlanckRadialJointFinite

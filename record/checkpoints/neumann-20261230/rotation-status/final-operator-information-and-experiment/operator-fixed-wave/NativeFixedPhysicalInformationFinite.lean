import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/- Finite algebra *used* in the physical argument. No formal certification
   of analytic trace ideals, classical Green--Kubo limit or BGS is claimed. -/
namespace BGS.NativeFixedPhysicalInformationFinite
open Matrix
open scoped Matrix BigOperators
def omega (x y z w : ℤ) := x*w-y*z
theorem exactWindingClosure (b₁ b₂ x₁ x₂ s₁ s₂ : ℤ) :
    omega (b₁+x₁-s₁) (b₂+x₂-s₂) s₁ s₂ -
      omega (b₁+x₁) (b₂+x₂) b₁ b₂ =
    omega b₁ b₂ (s₁+x₁) (s₂+x₂) + omega x₁ x₂ s₁ s₂ := by
  simp [omega];ring
theorem cayleyCrossHalf (x₁ x₂ s₁ s₂ : ℤ) :
    omega (x₁-s₁) (x₂-s₂) (x₁+s₁) (x₂+s₂) = 2*omega x₁ x₂ s₁ s₂ := by
  simp [omega];ring
theorem cyclicTraceMarked {n : Type} [Fintype n] (A B : Matrix n n ℂ) :
    (A*B).trace=(B*A).trace := Matrix.trace_mul_comm A B
theorem commutatorVacuum {n : Type} [Fintype n] (A B : Matrix n n ℂ) :
    (A*B-B*A).trace=0 := by
  rw [Matrix.trace_sub,Matrix.trace_mul_comm A B,sub_self]
theorem holomorphicGraphQuotient (a e f h w w' z v : ℂ)
    (hg : f+h*w=(a+e*w)*w') :
    f*z+h*(w*z+v)-w'*(a*z+e*(w*z+v))=(h-w'*e)*v := by
  linear_combination z*hg
theorem cyclicProductTwoQuotients (p q a b c d : ℂ) :
    (p*a+q*0)+(0*c+b*d)=p*a+b*d := by ring
theorem twoShoreCentering (x y c : ℝ) :
    -(x^2/2)*c-(y^2/2)*c+x*y*c=-(x-y)^2*c/2 := by ring
theorem projectedDerivativeNormalization (s x y h : ℂ) (hs : s≠0) :
    (h*s-x*y)/s^2 = h/s - x*y/s^2 := by field_simp
theorem frequencyAlternationLag (u v c₀ c₁ : ℝ) :
    (c₀*(u^2+v^2)+4*c₁*u*v)/2 =
    ((c₀+2*c₁)*(u+v)^2+(c₀-2*c₁)*(u-v)^2)/4 := by ring
theorem physicalCoordinates (n s t c : ℝ) :
    c*((n*s)-(n*t))^2=n^2*(c*(s-t)^2) := by ring
theorem nuclearSlopeBudget :
    2*(36/10:ℚ)^2*(10:ℚ)^10/(1-842/1000)^2 < 2*(10:ℚ)^13 := by norm_num
theorem actualZeroFrequency :
    ((6603300-2*56:ℚ)/(4000:ℚ)^2)=41269925/100000000 := by norm_num
theorem completeEllipticMargin :
    (410/1000:ℚ)<(6603300-112)/(4000:ℚ)^2-(2/1000) ∧
    (6603300+112)/(4000:ℚ)^2+(2/1000)<416/1000 := by norm_num
theorem wholeGraphRadius :
    ((73/10000:ℚ)+(8493/10000)*(1/10))/(1-(73/10000)*(1+1/10))<1/10 ∧
    ((8493/10000:ℚ)+(1/10)*(73/10000))/(1-(73/10000)*(1+1/10))<87/100 := by norm_num
theorem wholeCalendarSignedVariance {n : Type} [Fintype n] (h k : n → ℝ)
    (C : n → n → ℝ) :
    ∑ i, ∑ j, C i j * ((h i-k i)*(h j-k j)) =
      ∑ i, ∑ j, C i j*(h i*h j-h i*k j-k i*h j+k i*k j) := by
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring
end BGS.NativeFixedPhysicalInformationFinite

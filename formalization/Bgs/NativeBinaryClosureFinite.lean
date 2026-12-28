import Std
/-! Scoped exact Cayley--Hamilton, no-wrap, and positive determinant arithmetic
for the actual adjacent-bit closure scheme. Not a formalization of the full
random-walk Fourier bound, tensor gap, or Haar law. -/
namespace Bgs.NativeBinaryClosureFinite

def step (x y : Int) : Int × Int := (3*x+4*y,2*x+3*y)
theorem cayleyHamiltonX (a b : Int) :
    (step (step a b).1 (step a b).2).1 =
      6*(step a b).1-a := by simp [step]; omega
theorem cayleyHamiltonY (a b : Int) :
    (step (step a b).1 (step a b).2).2 =
      6*(step a b).2-b := by simp [step]; omega

/-- Centered residues in the narrow box cannot wrap the integer recurrence. -/
theorem noWrap (h x y z k : Int) (hp : 0<h)
    (hx : -h<16*x ∧ 16*x<h)
    (hy : -h<16*y ∧ 16*y<h)
    (hz : -h<16*z ∧ 16*z<h)
    (hdiv : z-6*y+x=h*k) : z-6*y+x=0 := by
  have bounds : -h < z-6*y+x ∧ z-6*y+x<h := by omega
  by_cases hk : k=0
  · simp [hk] at hdiv; exact hdiv
  · by_cases hk₀ : 0<k
    · have h₁ : (1:Int)≤k := by omega
      have hh := Int.mul_le_mul_of_nonneg_left h₁ (show 0≤h by omega)
      simp at hh; omega
    · have h₁ : k≤(-1:Int) := by omega
      have hh := Int.mul_le_mul_of_nonneg_left h₁ (show 0≤h by omega)
      simp at hh; omega

/-- Exact conjugate quadratic norm identity for the native trace-six recurrence. -/
theorem algebraicNorm (lambda nu x y : Int) (hs : lambda+nu=6) (hp : lambda*nu=1) :
    (y-lambda*x)*(y-nu*x)=y*y-6*x*y+x*x := by grind

/-- The factor 6 or 2 in the two-branch accumulated squared defect estimate
is independent of the dimension. Integer proxy for the squared norm sums. -/
theorem branchBudget (x y z u v : Int) :
     x^2+(x+y)^2+(x+y+z)^2+(u+v)^2 ≤
        6*(x^2+y^2+z^2)+2*(u^2+v^2) := by
  have a:=Int.sq_nonneg (x-y)
  have b:=Int.sq_nonneg (x-z)
  have c:=Int.sq_nonneg (y-z)
  have d:=Int.sq_nonneg (u-v)
  have e:=Int.sq_nonneg y
  have f:=Int.sq_nonneg z
  grind

end Bgs.NativeBinaryClosureFinite
#print axioms Bgs.NativeBinaryClosureFinite.noWrap
#print axioms Bgs.NativeBinaryClosureFinite.algebraicNorm
#print axioms Bgs.NativeBinaryClosureFinite.branchBudget

import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp

theorem critical_rectangle_linear_cancel (s t : ℝ) : (s+t)-t-s=0 := by ring

theorem critical_rectangle_poisson_phase (s t b : ℝ)
    (h : b= -s) : t+b = t-s := by rw [h]; ring

theorem critical_rectangle_geometric_antisym (a1 a2 b1 b2 d11 d12 d21 d22 : ℝ) :
  (b2*(a2*d12+a1*d22)-b1*(a2*d11+a1*d21))
  -(a2*(b2*d12+b1*d22)-a1*(b2*d11+b1*d21))
  =(a1*b2-a2*b1)*(d11+d22) := by ring

theorem critical_rectangle_area_symplectic (a b c d : ℤ) :
  (3*a-4*b)*(-2*c+3*d)-(-2*a+3*b)*(3*c-4*d)=a*d-b*c := by ring

theorem critical_rectangle_ordinary_scalar (a b c d : ℤ) :
    -((-a-c)*d-(-b-d)*c) + (a*d-b*c)=2*(a*d-b*c) := by ring

theorem critical_rectangle_literal_qq_margin : (196:ℚ)-392/10-392/100-456*(3/5)/100=18768/125 := by norm_num

theorem critical_rectangle_literal_det_margin (p : ℚ) (hp : 3≤p) :
    (18768/125:ℚ)*p^2*(4*(3/5)/100*(16/49))*p^2>90 := by
  have h1 : p^2≥9 := by nlinarith
  have h2 : p^2*p^2≥81 := by nlinarith [mul_le_mul h1 h1 (by positivity : 0≤(9:ℚ)) (by positivity : 0≤p^2)]
  nlinarith

theorem critical_rectangle_scaling (e : ℝ) (he : e≠0) :
    e^6/e^2=e^4 := by field_simp

#print axioms critical_rectangle_linear_cancel
#print axioms critical_rectangle_poisson_phase
#print axioms critical_rectangle_geometric_antisym
#print axioms critical_rectangle_area_symplectic
#print axioms critical_rectangle_ordinary_scalar
#print axioms critical_rectangle_literal_qq_margin
#print axioms critical_rectangle_literal_det_margin
#print axioms critical_rectangle_scaling

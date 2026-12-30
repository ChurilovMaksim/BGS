import Mathlib

theorem relative_gaussian_crt_phase (N M j k u l : ℚ)
    (hN : N ≠ 0) (hM : M ≠ 0) :
    u*((j+l/2)/N-(k+l/2)/M)=u*(M*j-N*k-(N-M)*l/2)/(N*M) := by
  field_simp [hN,hM]
  ring

theorem relative_gaussian_kernel_factor (a b x y : ℝ) :
    -a*(x-y)^2-b*(x+y)^2=-(a+b)*x^2-(a+b)*y^2+2*(a-b)*x*y := by ring

theorem relative_gaussian_gram_square (x d l : ℝ) :
    x^2+(x+d*l)^2=2*(x+d*l/2)^2+d^2*l^2/2 := by ring

theorem relative_gaussian_lower_quadratic (a b x y : ℝ) (h : b ≤ a) :
    2*b*(x^2+y^2) ≤ a*(x-y)^2+b*(x+y)^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sq_nonneg (x-y))]

theorem relative_gaussian_minimum_aperture (gamma K D p : ℝ)
    (hK : 0 < K) (hD : 0 < D) (h : gamma = p*K/(2*D)) :
    gamma/K^2 = p/(2*K*D) := by
  rw [h]
  field_simp

theorem relative_gaussian_threshold_determinant (a b z : ℝ)
    (h : a < b) (hz : 0 < z) :
    Real.exp (-4*b*z) < Real.exp (-2*(a+b)*z) := by
  apply Real.exp_lt_exp.mpr
  nlinarith [mul_pos (sub_pos.mpr h) hz]

theorem relative_gaussian_positive_gram {ι κ : Type*} [Fintype ι] [Fintype κ]
    (w : κ → ℝ) (f : κ → ι → ℝ) (x : ι → ℝ) (hw : ∀ h, 0 ≤ w h) :
    0 ≤ ∑ h, w h * (∑ i, x i * f h i)^2 := by
  exact Finset.sum_nonneg (fun h _ => mul_nonneg (hw h) (sq_nonneg _))

theorem relative_gaussian_character_coprime (K N q r s : ℤ)
    (hbez : K*r+N*s=1) (hq : N ∣ K*q) :
    N ∣ q := by
  rcases hq with ⟨u, hu⟩
  refine ⟨r*u+s*q, ?_⟩
  calc
    q = (K*r+N*s)*q := by rw [hbez]; ring
    _ = r*(K*q)+N*s*q := by ring
    _ = N*(r*u+s*q) := by rw [hu]; ring

theorem relative_gaussian_character_weight (a b : ℝ) :
    0 ≤ a^2*b^2 := by positivity

#print axioms relative_gaussian_crt_phase
#print axioms relative_gaussian_kernel_factor
#print axioms relative_gaussian_gram_square
#print axioms relative_gaussian_lower_quadratic
#print axioms relative_gaussian_minimum_aperture
#print axioms relative_gaussian_threshold_determinant
#print axioms relative_gaussian_positive_gram
#print axioms relative_gaussian_character_coprime
#print axioms relative_gaussian_character_weight

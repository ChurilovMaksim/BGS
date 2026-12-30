import Mathlib

theorem theta_split_three (n m p a b c : ℚ)
    (hn : n ≠ 0) (hm : m ≠ 0) (hp : p ≠ 0)
    (hs : n+m+p ≠ 0) :
    a^2/n+b^2/m+c^2/p-(a+b+c)^2/(n+m+p) =
    ((m*a-n*b)^2/(n*m)+(p*a-n*c)^2/(n*p)+(p*b-m*c)^2/(m*p))/(n+m+p) := by
  field_simp
  ring

theorem theta_deck_shift_three (n m p a b c t : ℚ)
    (hn : n ≠ 0) (hm : m ≠ 0) (hp : p ≠ 0)
    (hs : n+m+p ≠ 0) :
    (a+n*t)^2/n+(b+m*t)^2/m+(c+p*t)^2/p-
        ((a+n*t)+(b+m*t)+(c+p*t))^2/(n+m+p) =
        a^2/n+b^2/m+c^2/p-(a+b+c)^2/(n+m+p) := by
  field_simp
  ring

theorem theta_line_parity (n m p a b : ℕ) :
    (-1 : ℤ)^((n+m+p)*a*b) =
      (-1 : ℤ)^(n*a*b) * (-1 : ℤ)^(m*a*b) * (-1 : ℤ)^(p*a*b) := by
  simp [Nat.add_mul, pow_add]

theorem relative_vanishing (a b c u v w z : ℂ)
    (h : a*u+b*v+c*w=0) :
    (a*(u*z)+b*(v*z)+c*(w*z))^2=0 := by
  have he : a*(u*z)+b*(v*z)+c*(w*z)=(a*u+b*v+c*w)*z := by ring
  rw [he,h]
  simp

theorem bogoliubov_norm_relation (s : ℝ) (hs : s ≠ 0) :
    ((s+s⁻¹)/2)^2-((s-s⁻¹)/2)^2=1 := by
  field_simp
  ring

theorem fixed_squeeze_leak_floor (a b : ℝ)
    (ha : 0 < a) (ha' : a ≤ 4) (hb : 4/3 ≤ b) :
    (1:ℝ)/40 < b/(Real.sqrt 2*a^2) := by
  have hs : Real.sqrt 2 ≤ 2 := by norm_num
  have hsq : a^2 ≤ 16 := by
    have hh := mul_nonneg (sub_nonneg.mpr ha') (show 0 ≤ 4+a by linarith)
    nlinarith
  have hprod : Real.sqrt 2*a^2 ≤ 32 := by
    calc
      Real.sqrt 2*a^2 ≤ 2*16 := mul_le_mul hs hsq (sq_nonneg a) (by norm_num)
      _ = 32 := by norm_num
  have hd : 0 < Real.sqrt 2*a^2 := by positivity
  rw [lt_div_iff₀ hd]
  linarith

theorem kernel_exact_obstruction
    {A B : Type*} [AddCommGroup A] [Module ℂ A]
      [AddCommGroup B] [Module ℂ B]
    (M : A →ₗ[ℂ] B) (U : A →ₗ[ℂ] A) (V : B →ₗ[ℂ] B)
    (x : A) (h : M x=0) :
    (M.comp U - V.comp M) x = M (U x) := by
  simp [h]

#print axioms theta_split_three
#print axioms theta_deck_shift_three
#print axioms theta_line_parity
#print axioms relative_vanishing
#print axioms bogoliubov_norm_relation
#print axioms fixed_squeeze_leak_floor
#print axioms kernel_exact_obstruction

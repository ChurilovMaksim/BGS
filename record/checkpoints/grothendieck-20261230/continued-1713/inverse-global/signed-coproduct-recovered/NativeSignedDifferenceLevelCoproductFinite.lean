import Mathlib

/-! Fresh reconstructed bounded algebra kernels. The analytic weighted comb and Bell
    operator identities remain in the independently audited proof. -/

theorem signed_coproduct_weighted_orthogonality (h a b : ℚ) :
    h*b*(1:ℚ) - h*a = h*(b-a) ∧
    h*b*a - h*a*b = 0 ∧
    h*b*a^2 - h*a*b^2 = -(h*a*b*(b-a)) := by
  constructor
  · ring
  constructor <;> ring

theorem signed_coproduct_inverse_metric (h a b : ℚ)
    (hh:h≠0) (ha:a≠0) (hb:b≠0) (hk:b-a≠0) :
    1/(h*(b-a)) - a^2/(h*a*b*(b-a)) = 1/(h*b) ∧
    1/(h*(b-a)) - b^2/(h*a*b*(b-a)) = -(1/(h*a)) ∧
    1/(h*(b-a)) - a*b/(h*a*b*(b-a)) = 0 := by
  constructor
  · field_simp [hh,ha,hb,hk] <;> ring
  constructor <;> field_simp [hh,ha,hb,hk] <;> ring

theorem signed_coproduct_dimension_identity (h a b : ℤ) :
    (h*(b-a))*(h*a*b*(b-a))=(h*b)*(h*a)*(b-a)^2 := by ring

theorem signed_coproduct_weighted_deck (h a b x y u v : ℤ) :
    h*b*(x+a*y)*(u+a*v)-h*a*(x+b*y)*(u+b*v)
       =h*(b-a)*x*u-h*a*b*(b-a)*y*v := by ring

theorem signed_coproduct_validity_grid (a b k t0 t1 : ℤ) (hk : k=b-a) :
    (k ∣ b*t0+t1) ↔ (k ∣ a*t0+t1) := by
  constructor
  · rintro ⟨c,hc⟩
    refine ⟨c-t0,?_⟩
    calc
      a*t0+t1 = (b*t0+t1)-k*t0 := by rw [hk]; ring
      _ = k*(c-t0) := by rw [hc]; ring
  · rintro ⟨c,hc⟩
    refine ⟨c+t0,?_⟩
    calc
      b*t0+t1 = (a*t0+t1)+k*t0 := by rw [hk]; ring
      _ = k*(c+t0) := by rw [hc]; ring

theorem signed_coproduct_deck_fiber (h a b t0 t1 : ℤ) :
    b*(t0-a*h)+(t1+h*a*b)=b*t0+t1 ∧
    a*(t0-a*h)+(t1+h*a*b)=a*t0+t1+(b-a)*h*a := by
  constructor <;> ring

theorem signed_coproduct_ordinary_half_positive_shift (a b t0 t1 l : ℚ) :
    b*(t0+l)+(t1-a*l)=b*t0+t1+(b-a)*l ∧
    a*(t0+l)+(t1-a*l)=a*t0+t1 := by constructor <;> ring

theorem signed_coproduct_ordinary_half_negative_shift (a b t0 t1 l : ℚ) :
    b*(t0+l)+(t1-b*l)=b*t0+t1 ∧
    a*(t0+l)+(t1-b*l)=a*t0+t1-(b-a)*l := by constructor <;> ring

theorem signed_coproduct_adjacency_crt_parity (a t : ℤ) :
    (t+(2*a+1)*(2*a+3))%2=(t+1)%2 := by
  have he : (2*a+1)*(2*a+3)=2*(2*a*a+4*a+1)+1 := by ring
  rw [he]
  omega

theorem signed_coproduct_scalar_polar (s : ℝ) (hs : 0≤s) (ht : s≤1) :
    (1-s)^2 ≤ 1-s^2 := by
  nlinarith [mul_nonneg hs (sub_nonneg.mpr ht)]

theorem signed_coproduct_scalar_mode_square (r c : ℝ) :
    (1-r)^2+2*r*(1-c)=1+r^2-2*r*c := by ring

#print axioms signed_coproduct_weighted_orthogonality
#print axioms signed_coproduct_inverse_metric
#print axioms signed_coproduct_dimension_identity
#print axioms signed_coproduct_weighted_deck
#print axioms signed_coproduct_validity_grid
#print axioms signed_coproduct_deck_fiber
#print axioms signed_coproduct_ordinary_half_positive_shift
#print axioms signed_coproduct_ordinary_half_negative_shift
#print axioms signed_coproduct_adjacency_crt_parity
#print axioms signed_coproduct_scalar_polar
#print axioms signed_coproduct_scalar_mode_square

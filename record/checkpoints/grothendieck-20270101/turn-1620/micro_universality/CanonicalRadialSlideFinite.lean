import Std
/-! Bounded slide and algebra identities only; no physical trajectory matching, atlas, or Fourier proof. -/
theorem synchronized_relative_cycle {I : Type} (e s : I → Int) (σ τ π : I → I)
    (hστ : ∀ i, τ i = σ (π i)) (hσ : ∀ i, e i = s (σ i))
    (hτ : ∀ i, e i = s (τ i)) (i : I) : e i = e (π i) := by
  calc
    e i = s (τ i) := hτ i
    _ = s (σ (π i)) := congrArg s (hστ i)
    _ = e (π i) := (hσ (π i)).symm

theorem total_clock_slide_three (d1 d2 d3 e1 e2 e3 : Int) :
  (d1+e1-e3)+(d2+e2-e1)+(d3+e3-e2)=d1+d2+d3 := by omega

theorem pulse_telescope_three (x0 x1 x2 x3 : Rat) :
  (x1-x0)+(x2-x1)+(x3-x2)=x3-x0 := by grind

theorem bare_sum_covariance_two (lam u1 u2 : Rat) :
  lam*(u1+u2)=lam*u1+lam*u2 := by grind

theorem forced_edge_triangle_proxy (a b c : Rat) (h : 3*c ≤ a+b+c) :
  c ≤ a ∨ c ≤ b := by grind

#print axioms synchronized_relative_cycle
#print axioms total_clock_slide_three
#print axioms pulse_telescope_three
#print axioms bare_sum_covariance_two
#print axioms forced_edge_triangle_proxy

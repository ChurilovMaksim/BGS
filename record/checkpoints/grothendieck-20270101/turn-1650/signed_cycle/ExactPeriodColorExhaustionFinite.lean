import Std

/-! Scoped exact scalar algebra for weighted physical period color exhaustion.
    No formalization of physical geometry, analytic covariance, Fredholm
    determinants, native spectrum or BGS is claimed. -/

theorem exact_calibration (actual target : Rat) (h : actual ≠ 0) :
    actual * (target / actual) = target := by grind

theorem two_color_first_clean (a b : Rat) :
    a + (1-a)*b = 1-(1-a)*(1-b) := by grind

theorem three_color_first_clean (a b c : Rat) :
    a + (1-a)*b + (1-a)*(1-b)*c = 1-(1-a)*(1-b)*(1-c) := by grind

theorem three_color_with_empty (a b c : Rat) (h : b=1) :
    a + (1-a)*b + (1-a)*(1-b)*c = 1 := by grind

theorem three_block_telescope (F₁ F₂ F₃ A₁ A₂ A₃ : Rat) :
    F₁*F₂*F₃-(F₁-A₁)*(F₂-A₂)*(F₃-A₃) =
      A₁*F₂*F₃+(F₁-A₁)*A₂*F₃+(F₁-A₁)*(F₂-A₂)*A₃ := by grind

theorem spectator_factor_cancel (G L R Rinv V₁ V₂ V₃ : Rat)
    (hG : G=R*L) (hR : R*Rinv=1) :
    G*Rinv*(V₂*V₃+(V₁-Rinv)*V₃+(V₁-Rinv)*(V₂-Rinv)) =
    L*(V₂*V₃+(V₁-Rinv)*V₃+(V₁-Rinv)*(V₂-Rinv)) := by grind

theorem no_all_contaminated_degree (B s Q p q : Nat)
    (hB : B*s > 2*Q) (hp : p ≤ Q) (hq : q ≤ Q) (hdeg : p+q ≥ B*s) : False := by omega

theorem first_lap_marker_product (z w T S a b : Rat) :
    (z*(1-T)*a)*(w*(1-S)*b) = (z*w*(1-T)*(1-S))*(a*b) := by grind

#print axioms exact_calibration
#print axioms two_color_first_clean
#print axioms three_color_first_clean
#print axioms three_color_with_empty
#print axioms three_block_telescope
#print axioms spectator_factor_cancel
#print axioms no_all_contaminated_degree
#print axioms first_lap_marker_product

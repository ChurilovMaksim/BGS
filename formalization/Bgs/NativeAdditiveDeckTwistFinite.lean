import Mathlib

theorem triple_deck_pairing (n a b c x y z : ℚ) (hn:n≠0) :
    (n*(a+b+c))*(n*(x+y+z))/(3*n)+
      (n*(a-b))*(n*(x-y))/(2*n)+
      (n*(a+b-2*c))*(n*(x+y-2*z))/(6*n)
      = n*(a*x+b*y+c*z) := by
  field_simp
  ring

theorem triple_twist_pullback_pairing (q1 q2 q3 a b c : ℚ) :
    q1*(a+b+c)+q2*(a-b+c)+q3*(a-2*c) =
    (q1+q2+q3)*a+(q1-q2)*b+(q1+q2-2*q3)*c := by
  ring

theorem twisted_character_covariance (a b q p : ℚ) :
    (2*a+3*b)*q-(3*a+4*b)*p =
      b*(3*q-4*p)-a*(-2*q+3*p) := by
  ring

theorem deck_pairing_metaplectic_parity (a b c : ℤ) :
    Even (12*a+16*b+6*c) := by
  refine ⟨6*a+8*b+3*c, ?_⟩
  ring

theorem pair_half_twists_return (a b : ℤ) :
    (2∣(3*a-4*b)-a) ∧ (2∣(-2*a+3*b)-b) := by
  constructor
  · exact ⟨a-2*b, by ring⟩
  · exact ⟨-a+b, by ring⟩

theorem deck_pure_sign_difference (k l : ℤ) :
    Even ((3*k+2*l)*(4*k+3*l)-k*l) := by
  refine ⟨6*k^2+8*k*l+3*l^2, ?_⟩
  ring

#print axioms triple_deck_pairing
#print axioms triple_twist_pullback_pairing
#print axioms twisted_character_covariance
#print axioms deck_pairing_metaplectic_parity
#print axioms pair_half_twists_return
#print axioms deck_pure_sign_difference

import Mathlib

/-!
Finite algebra guards for character contour estimates, Galois diameter
comparison and exact vacuum-word cancellation. No holomorphic or
semiclassical theorem is formalized here. Uncompiled draft.
-/

namespace Bgs

theorem deck_character_mass_margin :
    ((9/10 : ℚ)+45/1000)*(7/4) < 1657/1000 := by norm_num

theorem deck_character_anisotropic_contour_margin :
    (2 : ℚ)*(157/50)*(275/1000) > 1657/1000 := by norm_num

theorem different_clock_contour_margin :
    (2 : ℚ)*(157/50)*(27/100) > 1593/1000+8/100 := by norm_num

theorem different_clock_near_mask_area :
    (4 : ℚ)*(27/100)^2/((5/2)*(7/2)) < 34/1000 := by norm_num

theorem galois_high_block_determinant :
    (5/1000 : ℚ)*(355/1000) > (4/100)^2 := by norm_num

theorem galois_low_block_determinant :
    (4/1000 : ℚ)*(464/1000) > (4/100)^2 := by norm_num

theorem galois_literal_packet_guard :
    (895/1000 : ℚ)+(3592/100000)*(261/262) > 93078/100000 := by norm_num

theorem galois_generator_diameter_gap :
    (93078/100000 : ℚ)+109959/100000-2009/1000 > 21/1000 := by norm_num

/-- Two-step connected return vanishes from the full vacuum-word
    identity and its product of vacuum blocks. -/
theorem connected_return_two {R : Type*} [Ring R]
    (p q a b : R) (h : p+q=1)
    (hv : p*a*b*p = p*a*p*b*p) :
    p*a*q*b*p=0 := by
  have he : p*a*b*p = p*a*p*b*p + p*a*q*b*p := by
    calc
      p*a*b*p = p*a*(p+q)*b*p := by rw [h, mul_one]
      _ = p*a*p*b*p + p*a*q*b*p := by noncomm_ring
  rw [hv] at he
  exact add_left_cancel (show p*a*p*b*p + p*a*q*b*p = p*a*p*b*p+0 by simpa using he.symm)

/-- The three-step full connected return is zero when the two proper
    connected returns and the full vacuum-word identity are zero.
    The hypotheses represent finite ordered words, not spectral claims. -/
theorem connected_return_three {R : Type*} [Ring R]
    (p q a b c : R) (hp : p*p=p) (h : p+q=1)
    (hab : p*a*q*b*p=0) (hbc : p*b*q*c*p=0)
    (hv : p*a*b*c*p=p*a*p*b*p*c*p) :
    p*a*q*b*q*c*p=0 := by
  have he : p*a*b*c*p =
      p*a*p*b*p*c*p + p*a*p*b*q*c*p +
      p*a*q*b*p*c*p + p*a*q*b*q*c*p := by
    calc
      p*a*b*c*p=p*a*(p+q)*b*(p+q)*c*p := by rw [h]; simp
      _ = _ := by noncomm_ring
  have h1 : p*a*p*b*q*c*p=0 := by
    calc
      p*a*p*b*q*c*p = (p*a)*(p*b*q*c*p) := by noncomm_ring
      _ = 0 := by rw [hbc, mul_zero]
  have h2 : p*a*q*b*p*c*p=0 := by
    calc
      p*a*q*b*p*c*p = (p*a*q*b*p)*(c*p) := by noncomm_ring
      _ = 0 := by rw [hab, zero_mul]
  rw [h1,h2,add_zero,add_zero,hv] at he
  have hh : p*a*p*b*p*c*p + p*a*q*b*q*c*p = p*a*p*b*p*c*p+0 := by simpa using he.symm
  exact add_left_cancel hh

#print axioms deck_character_mass_margin
#print axioms deck_character_anisotropic_contour_margin
#print axioms different_clock_contour_margin
#print axioms different_clock_near_mask_area
#print axioms galois_high_block_determinant
#print axioms galois_low_block_determinant
#print axioms galois_literal_packet_guard
#print axioms galois_generator_diameter_gap
#print axioms connected_return_two
#print axioms connected_return_three

end Bgs

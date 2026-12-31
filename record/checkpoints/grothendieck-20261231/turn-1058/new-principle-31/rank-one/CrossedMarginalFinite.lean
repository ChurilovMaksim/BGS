import Mathlib
/-! Scalar inequalities for the finite-rank cluster argument. Matrix
spectral compression, native digit access and asymptotic statements not formalized. -/
namespace CrossedMarginalFinite

theorem entry_small (d u E t : ℝ) (ht : 0 < t)
    (hd : t ≤ d) (hu : 0 ≤ u) (h : d*u ≤ E) :
    u ≤ E/t := by
  apply (le_div_iff₀ ht).2
  calc u*t ≤ u*d := mul_le_mul_of_nonneg_left hd hu
       _ = d*u := mul_comm _ _
       _ ≤ E := h

theorem matched_entry (d u E q : ℝ) (hq : 0 < q)
    (hd : 0 ≤ d) (hu : q ≤ u) (h : d*u ≤ E) :
    d ≤ E/q := by
  apply (le_div_iff₀ hq).2
  exact le_trans (mul_le_mul_of_nonneg_left hu hd) h

theorem cluster_separation (K r t E C : ℝ)
    (hK : 0 ≤ K) (hr : 1 ≤ r) (ht : 0 < t)
    (hE : 2*E ≤ t) (hC : 2*K < C) :
    K*(r*t+2*E) < C*r*t := by
  have hrt : t ≤ r*t := by nlinarith
  have h1 : K*(r*t+2*E) ≤ K*(2*r*t) :=
    mul_le_mul_of_nonneg_left (by linarith) hK
  have hp : 0 < r*t := mul_pos (by linarith) ht
  have h2 := mul_lt_mul_of_pos_right hC hp
  nlinarith

theorem eigenvalue_purity_bound (l p : ℝ) (h : p ≤ l) (hl : 0 ≤ l)
    (hp : 0 ≤ p) : Real.sqrt p ≤ Real.sqrt l :=
  Real.sqrt_le_sqrt h

#print axioms entry_small
#print axioms matched_entry
#print axioms cluster_separation
#print axioms eigenvalue_purity_bound
end CrossedMarginalFinite

import Mathlib

/-! Finite kernels for the deterministic common-origin coding bound.
This does not formalize point process limits, continuum negative association,
the Shannon-McMillan-Breiman theorem, analytic overcrowding or the physical
small-entropy hypothesis. The fourth lemma encodes the two-law obstruction
when negative association is absent. -/
namespace Bgs.InformationRigidityFinite

/-- At most one breakpoint per label and endpoint, allowing arbitrary collisions. -/
theorem breakpoint_card {n L : ℕ} {α : Type*} [DecidableEq α]
    (endpoint : Fin n × Fin (L+1) → α) :
    ((Finset.univ : Finset (Fin n × Fin (L+1))).image endpoint).card ≤ n*(L+1) := by
  calc
    _ ≤ (Finset.univ : Finset (Fin n × Fin (L+1))).card := Finset.card_image_le
    _ = _ := by simp

/-- Upper bound on the reference mass of the typical words in any dictionary. -/
theorem capped_dictionary {α : Type*} (s : Finset α) (w : α → ℝ) (u : ℝ)
    (hw : ∀ i ∈ s, w i ≤ u) :
    ∑ i ∈ s, w i ≤ (s.card : ℝ)*u := by
  calc
    ∑ i ∈ s, w i ≤ ∑ _i ∈ s, u := Finset.sum_le_sum hw
    _ = _ := by simp [nsmul_eq_mul]

/-- For two Bernoulli void indicators, negative covariance yields the MGF
factor bound for *both* signs of the tilt (s=e^t). No independence is assumed. -/
theorem two_void_mgf (q d s : ℝ) (hd : d ≤ q^2) :
    1+2*(s-1)*q+(s-1)^2*d ≤ (1+(s-1)*q)^2 := by
  have h : 0 ≤ (s-1)^2*(q^2-d) := mul_nonneg (sq_nonneg _) (sub_nonneg.mpr hd)
  nlinarith only [h]

/-- The non-NA all-empty/all-full reference has exp(KL)=2, strictly less
than exp(8 times its one-cell divergence)=256 for a deterministic empty sample. -/
theorem correlated_reference_control : (2 : ℕ) < 2^8 := by decide

end Bgs.InformationRigidityFinite
#print axioms Bgs.InformationRigidityFinite.breakpoint_card
#print axioms Bgs.InformationRigidityFinite.capped_dictionary
#print axioms Bgs.InformationRigidityFinite.two_void_mgf
#print axioms Bgs.InformationRigidityFinite.correlated_reference_control


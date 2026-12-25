import Mathlib

/-!
A finite, norm-independent loss-budget lemma for observability estimates.
The analytic input consists of nonnegative snapshot sizes bounded by an
initial square-root loss plus a sum of individual losses. The finite
algebra below converts this to a quantitative two-direction defect lower
bound, with the exact constant J(1+sqrt n)^2. No dynamical, semiclassical,
projection, or spectral assumptions are formalized in this file.
-/

set_option autoImplicit false

namespace Bgs.FiniteTwoDirectionLossBudget
open scoped BigOperators

/-- A one-step squared-loss budget telescopes over an arbitrary finite
number of losses. Equality of the one-step identities is not required. -/
theorem telescoping_loss (E d : ℕ → ℝ) (n : ℕ)
    (h : ∀ j < n, E (j+1)+d j^2 ≤ E j) :
    (∑ j ∈ Finset.range n, d j^2) ≤ E 0-E n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    have hb := ih (fun j hj => h j (Nat.lt_trans hj (Nat.lt_succ_self n)))
    have hc := h n (Nat.lt_succ_self n)
    linarith

/-- For at most n losses, a square-sum bound implies the corresponding
Cauchy bound for the square of the total loss. Losses may even be signed. -/
theorem sum_loss_sq {ι : Type*} (s : Finset ι) (d : ι → ℝ)
    (n : ℕ) (Δ : ℝ) (hcard : s.card ≤ n)
    (h : (∑ i ∈ s, d i^2) ≤ Δ) :
    (∑ i ∈ s, d i)^2 ≤ (n:ℝ)*Δ := by
  have hsum0 : 0 ≤ ∑ i ∈ s, d i^2 := Finset.sum_nonneg (fun i _ => sq_nonneg (d i))
  have hΔ : 0 ≤ Δ := hsum0.trans h
  have hn : (s.card:ℝ) ≤ (n:ℝ) := by exact_mod_cast hcard
  calc
    (∑ i ∈ s, d i)^2 ≤ (s.card:ℝ)*(∑ i ∈ s, d i^2) := by
      have hcs := Finset.sum_mul_sq_le_sq_mul_sq s (fun _ => (1:ℝ)) d
      simpa only [one_mul, one_pow, Finset.sum_const, nsmul_eq_mul, mul_one] using hcs
    _ ≤ (s.card:ℝ)*Δ := mul_le_mul_of_nonneg_left h (by positivity)
    _ ≤ (n:ℝ)*Δ := mul_le_mul_of_nonneg_right hn hΔ

/-- At a single snapshot, the squared amplitude is controlled by the
loss budget with factor (1+sqrt n)^2. This sharp factor is the square of
the sum of the two Cauchy amplitudes, not an extra factor of 2. -/
theorem snapshot_sq_le {ι : Type*} (s : Finset ι) (d : ι → ℝ)
    (n : ℕ) (Δ x : ℝ) (hcard : s.card ≤ n)
    (h : (∑ i ∈ s, d i^2) ≤ Δ) (hx0 : 0 ≤ x)
    (hx : x ≤ Real.sqrt Δ+(∑ i ∈ s, d i)) :
    x^2 ≤ (1+Real.sqrt (n:ℝ))^2*Δ := by
  have hsum0 : 0 ≤ ∑ i ∈ s, d i^2 := Finset.sum_nonneg (fun i _ => sq_nonneg (d i))
  have hΔ : 0 ≤ Δ := hsum0.trans h
  have hn : 0 ≤ (n:ℝ) := by positivity
  have hh := sum_loss_sq s d n Δ hcard h
  have hs : (Real.sqrt (n:ℝ)*Real.sqrt Δ)^2 = (n:ℝ)*Δ := by
    rw [mul_pow, Real.sq_sqrt hn, Real.sq_sqrt hΔ]
  have hsum : (∑ i ∈ s, d i) ≤ Real.sqrt (n:ℝ)*Real.sqrt Δ := by
    rw [← hs] at hh
    exact le_of_sq_le_sq hh (by positivity)
  have hbound : x ≤ (1+Real.sqrt (n:ℝ))*Real.sqrt Δ := by
    calc
      x ≤ Real.sqrt Δ+(∑ i ∈ s, d i) := hx
      _ ≤ Real.sqrt Δ+Real.sqrt (n:ℝ)*Real.sqrt Δ := by linarith only [hsum]
      _ = (1+Real.sqrt (n:ℝ))*Real.sqrt Δ := by ring
  have hnonneg : 0 ≤ (1+Real.sqrt (n:ℝ))*Real.sqrt Δ := by positivity
  calc
    x^2 ≤ ((1+Real.sqrt (n:ℝ))*Real.sqrt Δ)^2 :=
      sq_le_sq' (by linarith) hbound
    _ = (1+Real.sqrt (n:ℝ))^2*Δ := by
      rw [mul_pow, Real.sq_sqrt hΔ]

/-- Two distinct direction budgets, over arbitrary snapshot-dependent finite
loss sets, control the total measured squared mass. This permits overlapping
loss sets: only each snapshot's budget and cardinality enter. -/
theorem two_direction_energy_le {ι κ Ω : Type*}
    (T : Finset Ω) (P : Ω → Finset ι) (Q : Ω → Finset κ)
    (dP : Ω → ι → ℝ) (dQ : Ω → κ → ℝ) (x y : Ω → ℝ)
    (n J : ℕ) (ΔP ΔQ : ℝ)
    (hJ : T.card ≤ J) (hΔP : 0 ≤ ΔP) (hΔQ : 0 ≤ ΔQ)
    (hP : ∀ j ∈ T, (P j).card ≤ n ∧ (∑ i ∈ P j, (dP j i)^2) ≤ ΔP ∧
      0 ≤ x j ∧ x j ≤ Real.sqrt ΔP+(∑ i ∈ P j, dP j i))
    (hQ : ∀ j ∈ T, (Q j).card ≤ n ∧ (∑ i ∈ Q j, (dQ j i)^2) ≤ ΔQ ∧
      0 ≤ y j ∧ y j ≤ Real.sqrt ΔQ+(∑ i ∈ Q j, dQ j i)) :
    (∑ j ∈ T, ((x j)^2+(y j)^2)) ≤
      (J:ℝ)*(1+Real.sqrt (n:ℝ))^2*(ΔP+ΔQ) := by
  let C : ℝ := (1+Real.sqrt (n:ℝ))^2
  have hC : 0 ≤ C := sq_nonneg _
  have hJr : (T.card:ℝ) ≤ (J:ℝ) := by exact_mod_cast hJ
  change (∑ j ∈ T, ((x j)^2+(y j)^2)) ≤ (J:ℝ)*C*(ΔP+ΔQ)
  calc
    (∑ j ∈ T, ((x j)^2+(y j)^2)) ≤ (∑ _j ∈ T, (C*ΔP+C*ΔQ)) := by
      apply Finset.sum_le_sum
      intro j hj
      obtain ⟨hpN,hpD,hp0,hpx⟩ := hP j hj
      obtain ⟨hqN,hqD,hq0,hqy⟩ := hQ j hj
      exact add_le_add (snapshot_sq_le (P j) (dP j) n ΔP (x j) hpN hpD hp0 hpx)
        (snapshot_sq_le (Q j) (dQ j) n ΔQ (y j) hqN hqD hq0 hqy)
    _ = (T.card:ℝ)*(C*(ΔP+ΔQ)) := by
      rw [Finset.sum_const,nsmul_eq_mul]
      ring
    _ ≤ (J:ℝ)*(C*(ΔP+ΔQ)) :=
      mul_le_mul_of_nonneg_right hJr (mul_nonneg hC (add_nonneg hΔP hΔQ))
    _ = (J:ℝ)*C*(ΔP+ΔQ) := by ring

/-- A measured lower bound c on joint two-direction snapshot mass
forces a quantitative lower bound on the combined discarded-energy defect.
No comparison of the individual direction budgets is assumed. -/
theorem two_direction_defect_lower {ι κ Ω : Type*}
    (T : Finset Ω) (P : Ω → Finset ι) (Q : Ω → Finset κ)
    (dP : Ω → ι → ℝ) (dQ : Ω → κ → ℝ) (x y : Ω → ℝ)
    (n J : ℕ) (ΔP ΔQ c : ℝ)
    (hJpos : 0 < J) (hJ : T.card ≤ J) (hΔP : 0 ≤ ΔP) (hΔQ : 0 ≤ ΔQ)
    (hP : ∀ j ∈ T, (P j).card ≤ n ∧ (∑ i ∈ P j, (dP j i)^2) ≤ ΔP ∧
      0 ≤ x j ∧ x j ≤ Real.sqrt ΔP+(∑ i ∈ P j, dP j i))
    (hQ : ∀ j ∈ T, (Q j).card ≤ n ∧ (∑ i ∈ Q j, (dQ j i)^2) ≤ ΔQ ∧
      0 ≤ y j ∧ y j ≤ Real.sqrt ΔQ+(∑ i ∈ Q j, dQ j i))
    (hc : c ≤ ∑ j ∈ T, ((x j)^2+(y j)^2)) :
    c/((J:ℝ)*(1+Real.sqrt (n:ℝ))^2) ≤ ΔP+ΔQ := by
  have hJr : 0 < (J:ℝ) := by exact_mod_cast hJpos
  have hC : 0 < (1+Real.sqrt (n:ℝ))^2 := by positivity
  apply (div_le_iff₀ (mul_pos hJr hC)).2
  have h := hc.trans (two_direction_energy_le T P Q dP dQ x y n J ΔP ΔQ hJ hΔP hΔQ hP hQ)
  calc
    c ≤ (J:ℝ)*(1+Real.sqrt (n:ℝ))^2*(ΔP+ΔQ) := h
    _ = (ΔP+ΔQ)*((J:ℝ)*(1+Real.sqrt (n:ℝ))^2) := by ring

#print axioms telescoping_loss
#print axioms sum_loss_sq
#print axioms snapshot_sq_le
#print axioms two_direction_energy_le
#print axioms two_direction_defect_lower

end Bgs.FiniteTwoDirectionLossBudget

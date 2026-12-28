import Mathlib
set_option autoImplicit false
open Finset
open scoped BigOperators

/-! Finite probabilistic constituents of TRACE393, §§2–4. No Weyl or
Egorov estimate, eigenvalue existence, pressure, or Gaussian limit is asserted. -/
namespace Bgs.Trace393GibbsTransport

variable {α β : Type*} [Fintype α] [Fintype β]

/-- Finite weighted supporting-line Jensen inequality, including possibly
zero total mass; the barycenter is supplied as an exact identity. -/
theorem supporting_line_jensen (w x : α → ℝ) (m b : ℝ)
    (f : ℝ → ℝ) (slope : ℝ)
    (hw : ∀ i, 0 ≤ w i)
    (hm : ∑ i, w i = m)
    (hb : ∑ i, w i * x i = m * b)
    (ht : ∀ i, f b + slope * (x i - b) ≤ f (x i)) :
    m * f b ≤ ∑ i, w i * f (x i) := by
  have hterm : ∀ i, w i * (f b + slope * (x i - b)) =
      w i * f b + slope * (w i * x i - w i * b) := by
    intro i
    ring
  have hsum : (∑ i, w i * (f b + slope * (x i - b))) = m * f b := by
    calc
      _ = ∑ i, (w i * f b + slope * (w i * x i - w i * b)) :=
        Finset.sum_congr rfl fun i _ => hterm i
      _ = (∑ i, w i * f b) + slope * ∑ i, (w i * x i - w i * b) := by
        rw [Finset.sum_add_distrib, Finset.mul_sum]
      _ = m * f b := by
        rw [Finset.sum_sub_distrib, ← Finset.sum_mul, ← Finset.sum_mul, hm, hb]
        ring
  rw [← hsum]
  exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (ht i) (hw i)

/-- Exponential supporting line at an arbitrary center and arbitrary real
tilt; negative and varying tilts require no separate argument. -/
theorem exp_tangent (s b x : ℝ) :
    Real.exp (s*b) + (s * Real.exp (s*b)) * (x-b) ≤ Real.exp (s*x) := by
  have h := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (s*(x-b)))
    (le_of_lt (Real.exp_pos (s*b)))
  have hExp : Real.exp (s*b) * Real.exp (s*(x-b)) = Real.exp (s*x) := by
    rw [← Real.exp_add]
    congr 1
    ring
  rw [hExp] at h
  calc
    _ = Real.exp (s*b) * (s*(x-b) + 1) := by ring
    _ ≤ Real.exp (s*x) := by simpa only [add_comm] using h

/-- Exact Jensen transport for a nonnegative finite overlap matrix with
given row/column masses. For a spectral or coherent overlap these are
the appropriate marginal identities, not independence assumptions. -/
theorem transport_supporting_jensen
    (p : α → β → ℝ) (r : α → ℝ) (c x : β → ℝ) (b : α → ℝ)
    (f : ℝ → ℝ) (slope : α → ℝ)
    (hp : ∀ i j, 0 ≤ p i j)
    (hrow : ∀ i, ∑ j, p i j = r i)
    (hcol : ∀ j, ∑ i, p i j = c j)
    (hbar : ∀ i, ∑ j, p i j * x j = r i * b i)
    (ht : ∀ i j, f (b i) + slope i * (x j - b i) ≤ f (x j)) :
    (∑ i, r i * f (b i)) ≤ ∑ j, c j * f (x j) := by
  calc
    _ ≤ ∑ i, ∑ j, p i j * f (x j) := by
      apply Finset.sum_le_sum
      intro i hi
      exact supporting_line_jensen (p i) x (r i) (b i) f (slope i)
        (hp i) (hrow i) (hbar i) (ht i)
    _ = ∑ j, ∑ i, p i j * f (x j) := Finset.sum_comm
    _ = _ := by
      apply Finset.sum_congr rfl
      intro j hj
      rw [← Finset.sum_mul, hcol j]

/-- The global real partition comparison for barycentric transport.
It is valid for each real tilt, without an upper bound on the tilt. -/
theorem transport_exp_jensen
    (p : α → β → ℝ) (r : α → ℝ) (c x : β → ℝ) (b : α → ℝ)
    (hp : ∀ i j, 0 ≤ p i j)
    (hrow : ∀ i, ∑ j, p i j = r i)
    (hcol : ∀ j, ∑ i, p i j = c j)
    (hbar : ∀ i, ∑ j, p i j * x j = r i * b i) (s : ℝ) :
    (∑ i, r i * Real.exp (s * b i)) ≤ ∑ j, c j * Real.exp (s * x j) :=
  transport_supporting_jensen p r c x b (fun y => Real.exp (s*y))
    (fun i => s * Real.exp (s*b i)) hp hrow hcol hbar (fun i j => exp_tangent s (b i) (x j))

/-- Stability of scalar real exponential partitions under uniform
pointwise detuning. No operator monotonicity of the exponential. -/
theorem partition_detune
    (w x y : α → ℝ) (s δ : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hδ : 0 ≤ δ)
    (hd : ∀ i, |x i - y i| ≤ δ) :
    (∑ i, w i * Real.exp (s * x i)) ≤
      Real.exp (|s| * δ) * ∑ i, w i * Real.exp (s * y i) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  have hshift : s * x i ≤ |s| * δ + s * y i := by
    have h1 : s * (x i - y i) ≤ |s| * δ := by
      calc
        _ ≤ |s * (x i - y i)| := le_abs_self _
        _ = |s| * |x i - y i| := abs_mul _ _
        _ ≤ _ := mul_le_mul_of_nonneg_left (hd i) (abs_nonneg s)
    calc
      s * x i = s * (x i - y i) + s * y i := by ring
      _ ≤ |s| * δ + s * y i := add_le_add h1 le_rfl
  have h := mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr hshift) (hw i)
  rw [Real.exp_add] at h
  calc
    _ ≤ w i * (Real.exp (|s| * δ) * Real.exp (s * y i)) := h
    _ = _ := by ring

/-- Abstract log-partition conclusion: a two-sided multiplicative
squeeze at positive scalar partitions gives a uniform additive log bound. -/
theorem log_partition_squeeze (Z M s δ : ℝ)
    (hZ : 0 < Z) (hM : 0 < M) (hδ : 0 ≤ δ)
    (hup : Z ≤ Real.exp (|s| * δ) * M)
    (hdown : M ≤ Real.exp (|s| * δ) * Z) :
    |Real.log Z - Real.log M| ≤ |s| * δ := by
  have hup' := Real.log_le_log hZ hup
  have hdown' := Real.log_le_log hM hdown
  rw [Real.log_mul (Real.exp_pos _).ne' hM.ne', Real.log_exp] at hup'
  rw [Real.log_mul (Real.exp_pos _).ne' hZ.ne', Real.log_exp] at hdown'
  exact abs_le.mpr ⟨by linarith, by linarith⟩

#print axioms supporting_line_jensen
#print axioms exp_tangent
#print axioms transport_supporting_jensen
#print axioms transport_exp_jensen
#print axioms partition_detune
#print axioms log_partition_squeeze
end Bgs.Trace393GibbsTransport

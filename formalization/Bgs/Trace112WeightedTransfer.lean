import Mathlib
set_option autoImplicit false
open Finset Matrix
open scoped BigOperators

/-! Exact finite-cut and mixed-norm constituents of TRACE112, §1.
No infinite-dimensional similarity, trace-class convergence, classical
map analyticity, Egorov or logarithmic asymptotic is asserted. -/
namespace Bgs.Trace112WeightedTransfer

section FiniteWeight
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Diagonal weight ratio entry by entry. For an arbitrary finite Fourier
cut this is meaningful regardless of the behavior of weights at infinity. -/
noncomputable def reweight (w : ι → ℂ) (A : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  fun i j => (w i / w j) * A i j

theorem reweight_one (w : ι → ℂ) (hw : ∀ i, w i ≠ 0) :
    reweight w 1 = 1 := by
  ext i j
  by_cases hij : i = j
  · subst j
    simp [reweight, Matrix.one_apply, hw i]
  · simp [reweight, Matrix.one_apply, hij]

/-- Exact cancellation of the intermediate weight in every matrix product. -/
theorem reweight_mul (w : ι → ℂ) (hw : ∀ i, w i ≠ 0)
    (A B : Matrix ι ι ℂ) :
    reweight w (A * B) = reweight w A * reweight w B := by
  ext i j
  simp only [reweight, Matrix.mul_apply, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro k hk
  field_simp [hw i, hw j, hw k] <;> ring

theorem reweight_pow (w : ι → ℂ) (hw : ∀ i, w i ≠ 0)
    (A : Matrix ι ι ℂ) (m : ℕ) :
    reweight w (A^m) = (reweight w A)^m := by
  induction m with
  | zero => simpa using reweight_one w hw
  | succ m ih =>
    rw [pow_succ A m, pow_succ (reweight w A) m, reweight_mul w hw, ih]

/-- The diagonal of each finite compression power is independent of
the weights. This alone does not imply a bounded similarity of infinite
operators: the limiting topology remains a separate proof obligation. -/
theorem reweight_pow_diag (w : ι → ℂ) (hw : ∀ i, w i ≠ 0)
    (A : Matrix ι ι ℂ) (m : ℕ) (i : ι) :
    ((reweight w A)^m) i i = (A^m) i i := by
  rw [← reweight_pow w hw A m]
  simp [reweight, hw i]

end FiniteWeight

section IdealEstimate
variable {R : Type*} [Ring R]

/-- Generic mixed-norm ideal perturbation. p represents an operator norm,
t a trace-ideal norm. Only the indicated triangle, module bounds and
contraction power inputs are used; A and B need not commute. -/
theorem ideal_power_difference
    (p t : R → ℝ) (A B : R) (θ ε : ℝ)
    (hθ : 0 ≤ θ)
    (ht0 : ∀ X, 0 ≤ t X)
    (htadd : ∀ X Y, t (X+Y) ≤ t X + t Y)
    (hleft : ∀ X Y, t (X*Y) ≤ p X * t Y)
    (hright : ∀ X Y, t (X*Y) ≤ t X * p Y)
    (hA : ∀ k : ℕ, p (A^k) ≤ θ^k)
    (hB : p B ≤ θ)
    (hAB : t (A-B) ≤ ε) (m : ℕ) :
    t (A^(m+1)-B^(m+1)) ≤ ε*(m+1 : ℕ)*θ^m := by
  have hε : 0 ≤ ε := (ht0 (A-B)).trans hAB
  induction m with
  | zero => simpa using hAB
  | succ m ih =>
    have hsplit : A^(m+1+1)-B^(m+1+1) =
        A^(m+1)*(A-B)+(A^(m+1)-B^(m+1))*B := by
      rw [pow_succ A (m+1), pow_succ B (m+1)]
      noncomm_ring
    rw [hsplit]
    have hL : t (A^(m+1)*(A-B)) ≤ θ^(m+1)*ε := by
      refine (hleft _ _).trans ?_
      exact mul_le_mul (hA (m+1)) hAB (ht0 _) (pow_nonneg hθ _)
    have hR : t ((A^(m+1)-B^(m+1))*B) ≤ (ε*(m+1 : ℕ)*θ^m)*θ := by
      calc
        t ((A^(m+1)-B^(m+1))*B) ≤ t (A^(m+1)-B^(m+1))*p B := hright _ _
        _ ≤ t (A^(m+1)-B^(m+1))*θ := mul_le_mul_of_nonneg_left hB (ht0 _)
        _ ≤ (ε*(m+1 : ℕ)*θ^m)*θ := mul_le_mul_of_nonneg_right ih hθ
    calc
      _ ≤ t (A^(m+1)*(A-B)) + t ((A^(m+1)-B^(m+1))*B) := htadd _ _
      _ ≤ θ^(m+1)*ε + (ε*(m+1 : ℕ)*θ^m)*θ := add_le_add hL hR
      _ = _ := by push_cast; rw [pow_succ θ m]; ring

end IdealEstimate

/-- The geometric bound applied to the ideal estimate uniformly in
the time index, for 0≤θ<1. This proof avoids an infinite series. -/
theorem geometric_peak_le (θ : ℝ) (hθ : 0 ≤ θ) (hθ1 : θ < 1) (m : ℕ) :
    (m+1 : ℕ) * θ^m ≤ 1/(1-θ) := by
  have hm : (m+1 : ℕ) * θ^m ≤ ∑ j ∈ Finset.range (m+1), θ^j := by
    calc
      _ = ∑ _j ∈ Finset.range (m+1), θ^m := by
        simp [nsmul_eq_mul]
      _ ≤ _ := by
        apply Finset.sum_le_sum
        intro j hj
        have hjm : j ≤ m := by
          have := Finset.mem_range.mp hj
          omega
        have hp : θ^(m-j) ≤ 1 := by
          calc
            θ^(m-j) ≤ (1 : ℝ)^(m-j) := pow_le_pow_left₀ hθ hθ1.le _
            _ = 1 := one_pow _
        have hmj : j+(m-j)=m := Nat.add_sub_of_le hjm
        rw [← hmj, pow_add]
        simpa using mul_le_mul_of_nonneg_left hp (pow_nonneg hθ j)
  refine hm.trans ?_
  apply (le_div_iff₀ (sub_pos.mpr hθ1)).mpr
  have hg := geom_sum_mul θ (m+1)
  have hrewrite : (∑ j ∈ Finset.range (m+1), θ^j)*(1-θ) =
      1-θ^(m+1) := by
    calc
      _ = -((∑ j ∈ Finset.range (m+1), θ^j)*(θ-1)) := by ring
      _ = _ := by rw [hg]; ring
  rw [hrewrite]
  linarith [pow_nonneg hθ (m+1)]

#print axioms reweight_one
#print axioms reweight_mul
#print axioms reweight_pow
#print axioms reweight_pow_diag
#print axioms ideal_power_difference
#print axioms geometric_peak_le
end Bgs.Trace112WeightedTransfer

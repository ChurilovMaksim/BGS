import Mathlib
open scoped BigOperators
open Matrix Finset ComplexConjugate
set_option autoImplicit false

/-! TRACE-106: the positive-square trace localization inequality,
at finite matrix level, and exact balance giving exponent 1/9.

The Fourier/Weyl alias, Egorov, analytic sublevel and weak-limit
inputs are not asserted by this module. -/
namespace Bgs.Trace106PositiveSquare

variable {n : Type*} [Fintype n] [DecidableEq n]

noncomputable def rowEnergy (Q : Matrix n n ℂ) (i : n) : ℝ :=
  ∑ j, ‖Q i j‖^2

/-- Row energy is exactly the real diagonal of QQ*. -/
theorem rowEnergy_diag (Q : Matrix n n ℂ) (i : n) :
    rowEnergy Q i = ((Q*Qᴴ) i i).re := by
  simp only [rowEnergy, Matrix.mul_apply, Matrix.conjTranspose_apply,
    Complex.re_sum]
  apply Finset.sum_congr rfl
  intro j hj
  rw [RCLike.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq,
    Complex.ofReal_re]

/-- Right multiplication by a coisometry preserves each row's energy. -/
theorem rowEnergy_right_mul (Q F : Matrix n n ℂ) (hF : F*Fᴴ=1) (i : n) :
    rowEnergy (Q*F) i = rowEnergy Q i := by
  have hmat : (Q*F)*(Q*F)ᴴ=Q*Qᴴ := by
    rw [Matrix.conjTranspose_mul]
    calc
      _ = Q*(F*Fᴴ)*Qᴴ := by noncomm_ring
      _ = _ := by rw [hF, Matrix.mul_one]
  rw [rowEnergy_diag, rowEnergy_diag, hmat]

/-- The diagonal cross-energy estimate uses ordinary finite sums and
Young's inequality, not any positivity claim for a quantization map. -/
theorem diag_cross_bound (Q F : Matrix n n ℂ) (hF : F*Fᴴ=1) (i : n) :
    ‖((Q*F)*Qᴴ) i i‖ ≤ rowEnergy Q i := by
  calc
    ‖((Q*F)*Qᴴ) i i‖ ≤ ∑ j, ‖(Q*F) i j‖*‖Q i j‖ := by
      rw [Matrix.mul_apply]
      calc
        _ ≤ ∑ j, ‖(Q*F) i j*(Qᴴ j i)‖ := norm_sum_le _ _
        _ = _ := by
          apply Finset.sum_congr rfl
          intro j hj
          rw [norm_mul, Matrix.conjTranspose_apply, RCLike.star_def,
            Complex.norm_conj]
    _ ≤ ∑ j, (‖(Q*F) i j‖^2+‖Q i j‖^2)/2 := by
      apply Finset.sum_le_sum
      intro j hj
      nlinarith [sq_nonneg (‖(Q*F) i j‖-‖Q i j‖)]
    _ = (rowEnergy (Q*F) i+rowEnergy Q i)/2 := by
      simp only [rowEnergy, ← Finset.sum_div, Finset.sum_add_distrib]
    _ = _ := by rw [rowEnergy_right_mul Q F hF i]; ring

/-- The exact finite matrix ingredient in (16):
|Tr(Q*Q F)|≤Re Tr(Q*Q) for arbitrary Q and unitary F.
Only the coisometry side FF*=I is needed. -/
theorem trace_gram_mul_unitary (Q F : Matrix n n ℂ) (hF : F*Fᴴ=1) :
    ‖Matrix.trace ((Qᴴ*Q)*F)‖ ≤ (Matrix.trace (Qᴴ*Q)).re := by
  have hcyc : Matrix.trace ((Qᴴ*Q)*F) = Matrix.trace ((Q*F)*Qᴴ) := by
    calc
      _ = Matrix.trace (Qᴴ*(Q*F)) := by rw [Matrix.mul_assoc]
      _ = _ := Matrix.trace_mul_comm _ _
  have henergy : (Matrix.trace (Qᴴ*Q)).re = ∑ i, rowEnergy Q i := by
    rw [Matrix.trace_mul_comm]
    simp only [Matrix.trace, Matrix.diag, Complex.re_sum]
    apply Finset.sum_congr rfl
    intro i hi
    exact (rowEnergy_diag Q i).symm
  rw [hcyc, henergy]
  calc
    _ ≤ ∑ i, ‖((Q*F)*Qᴴ) i i‖ := by
      simp only [Matrix.trace, Matrix.diag]
      exact norm_sum_le _ _
    _ ≤ _ := Finset.sum_le_sum (fun i hi => diag_cross_bound Q F hF i)

/-- Specialization to self-adjoint Q_N(eta), exactly the positivity
mechanism used in TRACE106: Q_N(eta)^2, not Q_N(eta^2) assumed positive. -/
theorem trace_square_mul_unitary (Q F : Matrix n n ℂ)
    (hQ : Qᴴ=Q) (hF : F*Fᴴ=1) :
    ‖Matrix.trace ((Q*Q)*F)‖ ≤ (Matrix.trace (Q*Q)).re := by
  simpa only [hQ] using trace_gram_mul_unitary Q F hF

/-- Positive-square localization with a trace-error input rather than an
unproved operator/partition assertion. Interior B may approximate Q²;
exterior C and exact split B+C=I are separate finite inputs. -/
theorem localized_trace_bound (B C Q F : Matrix n n ℂ)
    (hF : F*Fᴴ=1) (hQ : Qᴴ=Q) (hpartition : B+C=1)
    (ε L E : ℝ)
    (hB : ‖Matrix.trace (B*F)-Matrix.trace ((Q*Q)*F)‖≤ε)
    (hQmass : (Matrix.trace (Q*Q)).re≤L)
    (hC : ‖Matrix.trace (C*F)‖≤E) :
    ‖Matrix.trace F‖≤L+ε+E := by
  have hsplit : Matrix.trace F =
      Matrix.trace (B*F)+Matrix.trace (C*F) := by
    calc
      _ = Matrix.trace ((B+C)*F) := by rw [hpartition, Matrix.one_mul]
      _ = _ := by rw [Matrix.add_mul, Matrix.trace_add]
  have hinterior : ‖Matrix.trace (B*F)‖≤L+ε := by
    calc
      ‖Matrix.trace (B*F)‖ =
          ‖Matrix.trace ((Q*Q)*F)+(Matrix.trace (B*F)-Matrix.trace ((Q*Q)*F))‖ := by
        congr 1
        abel
      _ ≤ ‖Matrix.trace ((Q*Q)*F)‖+
          ‖Matrix.trace (B*F)-Matrix.trace ((Q*Q)*F)‖ := norm_add_le _ _
      _ ≤ L+ε := add_le_add
        ((trace_square_mul_unitary Q F hQ hF).trans hQmass) hB
  rw [hsplit]
  exact (norm_add_le _ _).trans (add_le_add hinterior hC)

/-- Exact balancing of the three terms in (17), with R=x⁹ and
delta=x⁻²; the beta=1/2 sublevel contribution is x⁻¹.
This formulation uses only rational powers / field identities, not
unformalized rpow continuity or root-existence claims. -/
theorem balance_ninth (x : ℝ) (hx : 1≤x) :
    1/x + (1/x^9)*(x^2)^4 + (1/x^9)^2*(x^2)^8 ≤ 3*(1/x) := by
  have hxpos : 0<x := lt_of_lt_of_le zero_lt_one hx
  have hx0 : x≠0 := ne_of_gt hxpos
  have h1 : (1/x^9)*(x^2)^4=1/x := by
    field_simp [hx0] <;> ring
  have h2 : (1/x^9)^2*(x^2)^8=(1/x)^2 := by
    field_simp [hx0] <;> ring
  have hinv : 1/x≤1 := (div_le_iff₀ hxpos).mpr (by simpa using hx)
  have hnon : 0≤1/x := div_nonneg zero_le_one (le_of_lt hxpos)
  have hsq : (1/x)^2≤1/x := by
    nlinarith [mul_nonneg hnon (sub_nonneg.mpr hinv)]
  rw [h1,h2]
  linarith

section Symmetrization

variable {ι V : Type*} [AddCommGroup V] [Module ℂ V]

/-- Finite pair-swapping average. The target can be an operator-valued
complex module, not just scalar Fourier coefficients. -/
theorem swap_average (s : Finset ι) (f : ι → ι → V) :
    (∑ i ∈ s, ∑ j ∈ s, f i j) =
      ∑ i ∈ s, ∑ j ∈ s, (1/2 : ℂ) • (f i j+f j i) := by
  have hswap : (∑ i ∈ s, ∑ j ∈ s, f j i) =
      ∑ i ∈ s, ∑ j ∈ s, f i j := Finset.sum_comm
  calc
    _ = (1/2 : ℂ) • ((∑ i ∈ s, ∑ j ∈ s, f i j)+
      (∑ i ∈ s, ∑ j ∈ s, f i j)) := by
        rw [smul_add, ← add_smul]
        have hh : (1/2 : ℂ)+(1/2)=1 := by norm_num
        rw [hh, one_smul]
    _ = (1/2 : ℂ) • ((∑ i ∈ s, ∑ j ∈ s, f i j)+
      (∑ i ∈ s, ∑ j ∈ s, f j i)) := by rw [hswap]
    _ = _ := by simp only [← Finset.sum_add_distrib, Finset.smul_sum]

/-- Exact disappearance of the odd (sine) part when paired coefficients
and output operator are symmetric, and the scalar sine coefficient
is antisymmetric. In TRACE106 g(v,w)=eta_hat(v)eta_hat(w)W(v+w). -/
theorem odd_pair_cancellation (s : Finset ι) (a b : ι → ι → ℂ)
    (g : ι → ι → V)
    (ha : ∀ i j, a j i=a i j) (hb : ∀ i j, b j i=-(b i j))
    (hg : ∀ i j, g j i=g i j) :
    (∑ i ∈ s, ∑ j ∈ s, (a i j • g i j+b i j • g i j)) =
      ∑ i ∈ s, ∑ j ∈ s, a i j • g i j := by
  calc
    _ = ∑ i ∈ s, ∑ j ∈ s, (1/2 : ℂ) •
      ((a i j • g i j+b i j • g i j)+(a j i • g j i+b j i • g j i)) :=
        swap_average s _
    _ = _ := by
      apply Finset.sum_congr rfl
      intro i hi
      apply Finset.sum_congr rfl
      intro j hj
      rw [ha i j, hb i j, hg i j, neg_smul]
      have heq : (a i j • g i j+b i j • g i j)+
          (a i j • g i j+-(b i j • g i j)) =
          a i j • g i j+a i j • g i j := by abel
      rw [heq, smul_add, ← add_smul]
      have hh : (1/2 : ℂ)+(1/2)=1 := by norm_num
      rw [hh, one_smul]

end Symmetrization

section AliasTail
variable {ι : Type*}

/-- Finite nonnegative alias split. In TRACE106, rel requires a nonzero
multiple of N between labels, which implies at least one tail label. -/
theorem alias_tail_split (s : Finset ι) (w : ι → ℝ)
    (tail : ι → Prop) [DecidablePred tail]
    (rel : ι → ι → Prop) [DecidableRel rel]
    (hw : ∀ i, 0≤w i) (hrel : ∀ i j, rel i j → tail i ∨ tail j) :
    (∑ i ∈ s, ∑ j ∈ s, if rel i j then w i*w j else 0) ≤
      2*(∑ i ∈ s, w i)*(∑ i ∈ s, if tail i then w i else 0) := by
  have hpoint (i j : ι) :
      (if rel i j then w i*w j else 0) ≤
        (if tail i then w i else 0)*w j +
        w i*(if tail j then w j else 0) := by
    have hij : 0≤w i*w j := mul_nonneg (hw i) (hw j)
    by_cases hr : rel i j
    · have ht := hrel i j hr
      by_cases hi : tail i <;> by_cases hj : tail j
      · simp only [hr, hi, hj, if_true]; linarith
      · simp [hr, hi, hj]
      · simp [hr, hi, hj]
      · exact False.elim (ht.elim hi hj)
    · by_cases hi : tail i <;> by_cases hj : tail j
      · simp only [hr, hi, hj, if_false, if_true]
        exact add_nonneg hij hij
      · simpa [hr, hi, hj] using hij
      · simpa [hr, hi, hj] using hij
      · simp [hr, hi, hj]
  calc
    _ ≤ ∑ i ∈ s, ∑ j ∈ s,
      ((if tail i then w i else 0)*w j +
        w i*(if tail j then w j else 0)) :=
        Finset.sum_le_sum (fun i hi => Finset.sum_le_sum
          (fun j hj => hpoint i j))
    _ = (∑ i ∈ s, ∑ j ∈ s, (if tail i then w i else 0)*w j)+
      (∑ i ∈ s, ∑ j ∈ s, w i*(if tail j then w j else 0)) := by
        simp only [Finset.sum_add_distrib]
    _ = _ := by
      rw [← Finset.sum_mul_sum, ← Finset.sum_mul_sum]
      ring

/-- Weighted second-moment control of the tail. This is the finite
inequality behind the N^-2 alias term; infinite series limit and
actual lattice-separation geometry remain separate inputs. -/
theorem tail_second_moment (s : Finset ι) (w l : ι → ℝ)
    (R : ℝ) (hR : 0<R) (hw : ∀ i, 0≤w i) :
    (∑ i ∈ s, if R/2≤l i then w i else 0) ≤
      (4/R^2)*(∑ i ∈ s, l i^2*w i) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  by_cases ht : R/2≤l i
  · rw [if_pos ht]
    have hsq : R^2 ≤ 4*l i^2 := by
      nlinarith [mul_nonneg (sub_nonneg.mpr ht)
        (show 0≤l i+R/2 by linarith)]
    have hRw : R^2*w i ≤ (4*l i^2)*w i :=
      mul_le_mul_of_nonneg_right hsq (hw i)
    have hR2 : 0<R^2 := by positivity
    calc
      w i ≤ (4*l i^2*w i)/R^2 := by
        apply (le_div_iff₀ hR2).mpr
        simpa only [mul_comm (w i) (R^2)] using hRw
      _ = _ := by ring
  · rw [if_neg ht]
    exact mul_nonneg (div_nonneg (by norm_num) (sq_nonneg R))
      (mul_nonneg (sq_nonneg (l i)) (hw i))

end AliasTail

#print axioms rowEnergy_diag
#print axioms rowEnergy_right_mul
#print axioms diag_cross_bound
#print axioms trace_gram_mul_unitary
#print axioms trace_square_mul_unitary
#print axioms localized_trace_bound
#print axioms balance_ninth
#print axioms swap_average
#print axioms odd_pair_cancellation
#print axioms alias_tail_split
#print axioms tail_second_moment
end Bgs.Trace106PositiveSquare

import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Perm

/-! Exact finite static comb, displacement Fourier, intensity Gram and
mixed-sign charge algebra. No native asymptotic, stochastic calculus,
principal-phase hard grid theorem or full BGS closure claimed. -/
namespace Bgs.CombPhaseDysonConstituents
open scoped BigOperators
open Matrix

section Comb
variable {I J K : Type*} [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J]

def blockCol (A : Matrix I I ℂ) (C : Matrix J I ℂ) : Matrix (I⊕J) I ℂ :=
  fun i j=>Sum.elim (fun k=>A k j) (fun k=>C k j) i

def blockRow (B : Matrix I J ℂ) : Matrix I (I⊕J) ℂ :=
  fun i j=>Sum.elim (fun k=> (1:Matrix I I ℂ) i k) (fun k=>B i k) j

omit [Fintype J] [DecidableEq J] in
/-- Exact static exterior rank factorization with a supplied Schur
elimination solution (1−A)X=B. -/
theorem static_exterior_factor (A : Matrix I I ℂ) (B X : Matrix I J ℂ)
    (C : Matrix J I ℂ) (D : Matrix J J ℂ) (h : (1-A)*X=B) :
    fromBlocks A B C D-fromBlocks 1 0 0 (D+C*X) =
      blockCol (A-1) C*blockRow (-X) := by
  have hB : (A-1)*(-X)=B := by
    rw [Matrix.mul_neg,Matrix.sub_mul,Matrix.one_mul,← neg_sub,neg_neg]
    simpa only [Matrix.sub_mul,Matrix.one_mul] using h
  ext i j
  cases i with
  | inl i =>
    cases j with
    | inl j =>
      change (A-1) i j=((A-1)*1 : Matrix I I ℂ) i j
      rw [Matrix.mul_one]
    | inr j =>
      change B i j-0=((A-1)*(-X) : Matrix I J ℂ) i j
      rw [hB,sub_zero]
  | inr i =>
    cases j with
    | inl j =>
      change C i j-0=(C*(1:Matrix I I ℂ) : Matrix J I ℂ) i j
      rw [Matrix.mul_one,sub_zero]
    | inr j =>
      change (D-(D+C*X)) i j=(C*(-X) : Matrix J J ℂ) i j
      rw [Matrix.mul_neg]
      simp

omit [DecidableEq J] in
/-- Actual rank bound of the centered static comparison via the explicit
rectangular factorization. -/
theorem static_exterior_rank (A : Matrix I I ℂ) (B X : Matrix I J ℂ)
    (C : Matrix J I ℂ) (D : Matrix J J ℂ) (h : (1-A)*X=B) :
    (fromBlocks A B C D-fromBlocks 1 0 0 (D+C*X)).rank ≤ Fintype.card I := by
  rw [static_exterior_factor A B X C D h]
  exact (Matrix.rank_mul_le_left _ _).trans (Matrix.rank_le_card_width _)

omit [DecidableEq J] in
/-- Static phase family multiplication affects only the exterior blocks
when interior A and B are unchanged. -/
theorem static_phase_scattering (A : Matrix I I ℂ) (B : Matrix I J ℂ)
    (C : Matrix J I ℂ) (D Ω : Matrix J J ℂ) [Invertible (1-A)] :
    Ω*D+(Ω*C)*⅟(1-A)*B=Ω*(D+C*⅟(1-A)*B) := by
  rw [Matrix.mul_add]
  simp only [Matrix.mul_assoc]

omit [DecidableEq J] in
/-- Exact solution of the stationary pair of block equations via invertible
interior elimination; no spectral simplicity assumption. -/
theorem stationary_elimination (A : Matrix I I ℂ) (B : Matrix I J ℂ)
    (C : Matrix J I ℂ) (D : Matrix J J ℂ) [Invertible (1-A)]
    (X : Matrix I K ℂ) (Y : Matrix J K ℂ) :
    ((1-A)*X=B*Y ∧ C*X+D*Y=Y) ↔
    (X=⅟(1-A)*B*Y ∧ (D+C*⅟(1-A)*B)*Y=Y) := by
  constructor
  · intro h
    have hX := congrArg (fun M=>⅟(1-A)*M) h.1
    rw [← Matrix.mul_assoc,invOf_mul_self,Matrix.one_mul,← Matrix.mul_assoc] at hX
    refine ⟨hX,?_⟩
    rw [hX] at h
    rw [Matrix.add_mul]
    simp only [Matrix.mul_assoc] at h ⊢
    rw [add_comm]
    exact h.2
  · rintro ⟨hX,hY⟩
    constructor
    · rw [hX,← Matrix.mul_assoc,← Matrix.mul_assoc,mul_invOf_self,Matrix.one_mul]
    · rw [Matrix.add_mul] at hY
      rw [hX]
      simp only [Matrix.mul_assoc] at hY ⊢
      rw [add_comm]
      exact hY

/-- Exact nested bare cycle-length geometric sum. -/
theorem nested_cycle_sum (n : ℕ) :
    8*(∑ j∈Finset.range n,(5:ℤ)*41^j)=41^n-1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,pow_succ,mul_add,ih]
    ring

/-- Exact bare comb squared multiplicity double sum recurrence. -/
theorem nested_comb_recurrence (n : ℕ) :
    (∑ i∈Finset.range (n+1),∑ j∈Finset.range (n+1), (5:ℤ)*41^(min i j)) =
      (∑ i∈Finset.range n,∑ j∈Finset.range n,(5:ℤ)*41^(min i j))
      +2*(∑ j∈Finset.range n,(5:ℤ)*41^j)+5*41^n := by
  rw [Finset.sum_range_succ]
  simp_rw [Finset.sum_range_succ]
  rw [Finset.sum_add_distrib]
  have h1 : (∑ i∈Finset.range n,(5:ℤ)*41^(min i n))=∑ i∈Finset.range n,(5:ℤ)*41^i := by
    apply Finset.sum_congr rfl; intro i hi; rw [min_eq_left (Nat.le_of_lt (Finset.mem_range.mp hi))]
  have h2 : (∑ j∈Finset.range n,(5:ℤ)*41^(min n j))=∑ j∈Finset.range n,(5:ℤ)*41^j := by
    apply Finset.sum_congr rfl; intro j hj; rw [min_eq_right (Nat.le_of_lt (Finset.mem_range.mp hj))]
  rw [h1,h2,min_self]
  ring

/-- Exact stationary multiplicity closed form from the nested-grid cycle
count, after clearing the denominator 5. -/
theorem bare_comb_stationary (n : ℕ) :
    5*(64*(∑ i∈Finset.range n,∑ j∈Finset.range n,(5:ℤ)*41^(min i j))+16*n)=
      42*(41^n-1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [nested_comb_recurrence,Nat.cast_succ,pow_succ]
    have h := nested_cycle_sum n
    nlinarith

end Comb

section Displacement
variable {A I : Type*} [Fintype A] [AddCommGroup A] [Fintype I]

/-- Complete displacement rebase is a genuine invertible finite map
when the chosen new root displacement itself is retained negated. -/
def rebase (a : A) (v : I→A) : A × (I→A) := (-a,fun i=>v i-a)
omit [Fintype A] [Fintype I] in
theorem rebase_involution (a : A) (v : I→A) :
    rebase (-a) (fun i=>v i-a)=(a,v) := by
  simp [rebase,sub_neg_eq_add,sub_add_cancel]

/-- Exact Fourier transform of complete displacement correlation for
arbitrary number of independent shores and multiplicative characters.
Each character's inverse translation law is supplied explicitly. -/
theorem complete_displacement_transform [DecidableEq I] (f : A→ℂ) (g : I→A→ℂ)
    (χ : I→A→ℂ) (hχ : ∀ i x y,χ i (y-x)=χ i y*χ i (-x)) :
    (∑ v : I→A, (∑ x,f x*∏ i,g i (x+v i))*(∏ i,χ i (v i))) =
      (∑ x,f x*∏ i,χ i (-x))*(∏ i,∑ y,g i y*χ i y) := by
  classical
  simp_rw [Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro x _
  simp_rw [mul_assoc,← Finset.prod_mul_distrib,← Finset.mul_sum]
  congr 1
  rw [← Fintype.prod_sum (fun i (y:A)=>g i (x+y)*χ i y)]
  have h (i : I) : (∑ y,g i (x+y)*χ i y)=χ i (-x)*(∑ y,g i y*χ i y) := by
    calc
      _ = ∑ y,g i y*χ i (y-x) := by
        simpa [add_sub_cancel_left] using Equiv.sum_comp (Equiv.addLeft x) (fun y=>g i y*χ i (y-x))
      _ = _ := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro y _
        rw [hχ]
        ring
  simp_rw [h]

/-- Actual arbitrary bounded adaptive mask applied to a complex signed
finite table costs at most its variation. -/
theorem adaptive_mask_variation {X : Type*} [Fintype X]
    (f g M : X→ℂ) (h : ∀ x,‖M x‖≤1) :
    ‖∑ x,M x*(f x-g x)‖≤∑ x,‖f x-g x‖ := by
  calc
    _ ≤ ∑ x,‖M x*(f x-g x)‖ := norm_sum_le _ _
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro x _
      rw [norm_mul]
      exact (mul_le_mul_of_nonneg_right (h x) (norm_nonneg _)).trans_eq (one_mul _)

/-- Payout shifted by a principal character: exact matched frequency
coefficient, with original complex feedback unchanged. -/
theorem shifted_phase_harmonic {X : Type*} [Fintype X]
    (w f χ : X→ℂ) (h : ∀ x,χ x*star (χ x)=1) :
    ∑ x,w x*f x*χ x*star (χ x)=∑ x,w x*f x := by
  simp_rw [mul_assoc,h,mul_one]

/-- Exact weighted finite coupling discrepancy when complex payout is
transported unchanged: equality of bins removes the contribution entirely. -/
theorem signed_bin_coupling {X B : Type*} [Fintype X] [Fintype B] [DecidableEq B]
    (w : X→ℂ) (f g : X→B) :
    (∑ b,‖(∑ x,if f x=b then w x else 0)-(∑ x,if g x=b then w x else 0)‖) ≤
      2*∑ x, if f x=g x then 0 else ‖w x‖ := by
  classical
  calc
    _ = ∑ b,‖∑ x,((if f x=b then w x else 0)-(if g x=b then w x else 0))‖ := by simp_rw [Finset.sum_sub_distrib]
    _ ≤ ∑ b,∑ x,‖(if f x=b then w x else 0)-(if g x=b then w x else 0)‖ :=
      Finset.sum_le_sum (fun b _=>norm_sum_le _ _)
    _ = _ := by
      rw [Finset.sum_comm,Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro x _
      by_cases h : f x=g x
      · simp [h]
      · rw [if_neg h]
        have hh : ∀ b, ‖(if f x=b then w x else 0)-(if g x=b then w x else 0)‖ =
            (if f x=b then ‖w x‖ else 0)+(if g x=b then ‖w x‖ else 0) := by
          intro b
          by_cases hf : f x=b <;> by_cases hg : g x=b <;> simp_all
        simp_rw [hh,Finset.sum_add_distrib]
        simp [two_mul]

/-- Finite same-root collision removal has exact pointwise complex norm
bound by positive absolute product mass of the excluded event. -/
theorem collision_exclusion_bound {X : Type*} [Fintype X] [DecidableEq X]
    (w : X→ℂ) (E : X→Bool) :
    ‖(∑ x,w x)-(∑ x,if E x then w x else 0)‖≤∑ x,if E x then 0 else ‖w x‖ := by
  rw [← Finset.sum_sub_distrib]
  refine (norm_sum_le _ _).trans ?_
  apply Finset.sum_le_sum
  intro x _
  cases E x <;> simp

/-- Localized counting Cauchy bound for any adaptive complex mask supported
on a prescribed finite set. No smoothing or cancellation of the sum assumed. -/
theorem localized_mask_counting {X : Type*} (s : Finset X) (f M : X→ℂ)
    (h : ∀ x∈s,‖M x‖≤1) :
    ‖∑ x∈s,M x*f x‖^2 ≤ (s.card:ℝ)*(∑ x∈s,‖f x‖^2) := by
  have ha : ‖∑ x∈s,M x*f x‖≤∑ x∈s,‖f x‖ := by
    refine (norm_sum_le _ _).trans ?_
    apply Finset.sum_le_sum
    intro i hi
    rw [norm_mul]
    simpa using mul_le_mul_of_nonneg_right (h i hi) (norm_nonneg (f i))
  exact (pow_le_pow_left₀ (norm_nonneg _) ha _).trans (by
    have hh := Finset.sum_mul_sq_le_sq_mul_sq s (fun i=>‖f i‖) (fun _=>(1:ℝ))
    simpa [mul_comm] using hh)

/-- Exact positive mass normalization of conditional complex amplitudes.
Zero-mass fibres contribute nothing, rather than an invented conditional law. -/
theorem conditional_amplitude_mass {X : Type*} [Fintype X] (W : X→ℝ) (f : X→ℂ)
    (hW : ∀ x,0≤W x) (h0 : ∀ x,W x=0→f x=0) :
    (∑ x,W x*‖f x/(W x:ℂ)‖)=∑ x,‖f x‖ := by
  apply Finset.sum_congr rfl
  intro x _
  by_cases h : W x=0
  · simp [h,h0 x h]
  · rw [norm_div,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (hW x)]
    field_simp

end Displacement

section Dyson
variable {I : Type*} [Fintype I] [DecidableEq I]

/-- Eigenvector intensity Gram, rather than one-step transition matrix. -/
def intensityGram (p : Matrix I I ℝ) : Matrix I I ℝ := p.transpose*p

omit [DecidableEq I] in
theorem intensity_gram_entry (p : Matrix I I ℝ) (a b : I) :
    intensityGram p a b=∑ i,p i a*p i b := rfl

omit [DecidableEq I] in
theorem intensity_gram_symmetric (p : Matrix I I ℝ) (a b : I) :
    intensityGram p a b=intensityGram p b a := by
  simp_rw [intensity_gram_entry,mul_comm]

omit [DecidableEq I] in
/-- Actual doubly stochastic Gram identity with both original
normalizations explicitly supplied. -/
theorem intensity_gram_row (p : Matrix I I ℝ) (a : I)
    (hr : ∀ i,∑ b,p i b=1) (hc : ∀ b,∑ i,p i b=1) :
    ∑ b,intensityGram p a b=1 := by
  simp_rw [intensity_gram_entry]
  rw [Finset.sum_comm]
  simp_rw [← Finset.mul_sum,hr,mul_one,hc]

omit [DecidableEq I] in
/-- Actual finite Gram quadratic positivity: exact square sum. -/
theorem intensity_gram_quadratic (p : Matrix I I ℝ) (x : I→ℝ) :
    (∑ a,∑ b,x a*intensityGram p a b*x b)=
      ∑ i,(∑ a,p i a*x a)^2 := by
  simp_rw [intensity_gram_entry,Finset.mul_sum,Finset.sum_mul]
  rw [Finset.sum_comm]
  -- swap the outer b and i summations, keeping all three independent indices
  calc
    _ = ∑ a,∑ i,∑ b,x a*(p i a*p i b)*x b := by
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro a _
      rw [Finset.sum_comm]
    _ = _ := by
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro i _
      rw [pow_two,Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro a _
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro b _
      ring

omit [DecidableEq I] in
/-- Centered Gram covariance subtraction after removal of common origin. -/
theorem centered_gram_covariance (p : Matrix I I ℝ) (a b : I)
    (N : ℝ) (hN : N≠0) (hcard : (Fintype.card I:ℝ)=N)
    (hc : ∀ b,∑ i,p i b=1) :
    (∑ i,(p i a-1/N)*(p i b-1/N))=intensityGram p a b-1/N := by
  simp_rw [sub_mul,mul_sub,Finset.sum_sub_distrib]
  rw [intensity_gram_entry]
  have h₁ : (∑ i,p i a*(1/N))=1/N := by rw [← Finset.sum_mul,hc,one_mul]
  have h₂ : (∑ i,(1/N)*p i b)=1/N := by rw [← Finset.mul_sum,hc,mul_one]
  rw [h₁,h₂]
  simp [hcard]
  field_simp
  ring

/-- Actual reference Gram row cancellation under the summed angular
derivative constraint; reference constant part then disappears. -/
theorem reference_gram_derivative (D : I→I→ℝ) (N : ℝ) (_hN : N+1≠0)
    (h : ∀ a,∑ b,D a b=0) :
    (∑ a,∑ b,((if a=b then 1 else 0)+1)/(N+1)*D a b)=
      (∑ a,D a a)/(N+1) := by
  classical
  simp_rw [add_div,add_mul,Finset.sum_add_distrib]
  have hsum : (∑ a,∑ b,(1/(N+1))*D a b)=0 := by simp [← Finset.mul_sum,h]
  rw [hsum,add_zero,div_eq_mul_inv, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro a _
  rw [Finset.sum_eq_single a]
  · simp [div_eq_mul_inv,mul_comm]
  · intro b _ hb; simp [Ne.symm hb]
  · simp

omit [DecidableEq I] in
/-- Exact antisymmetric pairing of the weighted pair drift over both
ordered directions, expressed on the full finite sum. -/
theorem weighted_pair_antisymmetry (C K : I→I→ℝ) (F : I→ℝ)
    (hc : ∀ a b,C a b=C b a) (hk : ∀ a b,K a b= -K b a) :
    (∑ a,∑ b,C a b*K a b*F a)=
      (∑ a,∑ b,C a b*K a b*(F a-F b))/2 := by
  have hrev : (∑ a,∑ b,C a b*K a b*F b)= -(∑ a,∑ b,C a b*K a b*F a) := by
    rw [Finset.sum_comm,← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro a _
    rw [← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro b _
    rw [hc b a,hk b a]
    ring
  simp_rw [mul_sub,Finset.sum_sub_distrib]
  rw [hrev]
  ring

omit [DecidableEq I] in
/-- Actual centered eigenvector intensity Gram quadratic is nonnegative
on every real vector when expressed as the Gram of centered intensities. -/
theorem centered_gram_psd (p : Matrix I I ℝ) (x : I→ℝ) (N : ℝ)
    (hN : N≠0) (hcard : (Fintype.card I:ℝ)=N)
    (hc : ∀ a,∑ i,p i a=1) :
    0≤∑ a,∑ b,x a*(intensityGram p a b-1/N)*x b := by
  let q : Matrix I I ℝ := fun i a=>p i a-1/N
  have he (a b : I) : intensityGram q a b=intensityGram p a b-1/N :=
    centered_gram_covariance p a b N hN hcard hc
  simp_rw [← he]
  rw [intensity_gram_quadratic]
  exact Finset.sum_nonneg (fun _ _=>sq_nonneg _)

omit [DecidableEq I] in
/-- The complete finite weighted Dyson comparison error is bounded by
the sum of absolute coefficient differences times the local derivative
and pair difference weights. No minimum angular gap appears in this algebra. -/
theorem weighted_dyson_error {J : Type*} [Fintype J] (C R D : I→I→ℝ)
    (p q : J→ℝ) :
    |((∑ a,∑ b,C a b*D a b)+∑ j,p j)-
      ((∑ a,∑ b,R a b*D a b)+∑ j,q j)| ≤
      (∑ a,∑ b,|C a b-R a b| *|D a b|)+∑ j,|p j-q j| := by
  rw [add_sub_add_comm,← Finset.sum_sub_distrib,← Finset.sum_sub_distrib]
  simp_rw [← Finset.sum_sub_distrib]
  refine (abs_add_le _ _).trans ?_
  apply add_le_add
  · refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    apply Finset.sum_le_sum
    intro a _
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    apply Finset.sum_le_sum
    intro b _
    rw [← sub_mul,abs_mul]
  · exact Finset.abs_sum_le_sum_abs _ _

omit [DecidableEq I] in
/-- The score pairing can always be bounded by the finite positive
intensity-weighted sum of absolute field values; no density derivative
or space-time estimate is asserted. -/
theorem intensity_score_budget (p : Matrix I I ℝ) (F u : I→ℝ)
    (hp : ∀ i a,0≤p i a) :
    |∑ i,(∑ a,p i a*F a)*u i|≤∑ i,∑ a,p i a*|F a| *|u i| := by
  simp_rw [Finset.sum_mul]
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  apply Finset.sum_le_sum
  intro i _
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  apply Finset.sum_le_sum
  intro a _
  rw [abs_mul,abs_mul,abs_of_nonneg (hp i a)]

end Dyson

section Signs
variable {I A : Type*} [Fintype I] [AddCommGroup A]

/-- Actual signed charge row is unchanged under every sign-preserving
permutation, not under an arbitrary permutation. -/
theorem sign_preserved_charge (p : Equiv.Perm I) (s : I→ℤ) (x : I→A)
    (h : ∀ i,s (p i)=s i) :
    (∑ i,s i • x (p i))=∑ i,s i • x i := by
  calc
    _ = ∑ i,s (p i) • x (p i) := by simp [h]
    _ = _ := Equiv.sum_comp p (fun i=>s i • x i)

/-- The mixed ±1 affine sign classes yield exact positive/negative
charge factorization under arbitrary additive groups. -/
theorem mixed_charge_split [DecidableEq I] (s : I→Bool) (x : I→A) :
    (∑ i, if s i then x i else -x i)=
      (∑ i∈Finset.univ.filter (fun i=>s i=true),x i)-
      (∑ i∈Finset.univ.filter (fun i=>s i=false),x i) := by
  classical
  rw [Finset.sum_filter,Finset.sum_filter,← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  cases s i <;> simp

/-- Exact sign factor squares to one in the two possible cases; the signed
symplectic bracket charge has the resulting two-sign cancellation. -/
theorem signed_zsmul_twice (s : Bool) (a : A) :
    (if s then (1:ℤ) else -1) • ((if s then (1:ℤ) else -1) • a)=a := by cases s <;> simp

/-- On a genuinely fixed invariant vector the mixed affine rank projection
has its exact character average: zero at nontrivial character, one at
the trivial character. Character orthogonality remains explicit. -/
theorem affine_fixed_action {V : Type*} [AddCommGroup V] [Module ℂ V]
    {J : Type*} [Fintype J] (P : J→V→V) (χ : J→ℂ) (q : ℂ) (x : V)
    (h : ∀ j,P j x=x) (hχ : q*(∑ j,χ j)=0 ∨ q*(∑ j,χ j)=1) :
    q • (∑ j,χ j • P j x)=0 ∨ q • (∑ j,χ j • P j x)=x := by
  simp_rw [h,← Finset.sum_smul,smul_smul]
  rcases hχ with hχ|hχ <;> simp [hχ]

/-- Exact finite rank-count constituent: independent permutations in the
two sign groups have product of factorial cardinalities. The identification
of the native invariant span is a separate analytic source theorem. -/
theorem sign_group_permutation_count [DecidableEq I] (s : I→Bool) :
    Fintype.card (Equiv.Perm {i:I//s i=true} × Equiv.Perm {i:I//s i=false}) =
      (Fintype.card {i:I//s i=true}).factorial*(Fintype.card {i:I//s i=false}).factorial := by
  rw [Fintype.card_prod,Fintype.card_perm,Fintype.card_perm]

omit [Fintype I] in
/-- A singleton sign group forces each sign-preserving permutation to
fix its endpoint; hence it cannot be a full derangement. -/
theorem singleton_sign_fixed (s : I→Bool) (p : Equiv.Perm I) (i : I)
    (h : ∀ j,s j=s i→j=i) (hp : ∀ j,s (p j)=s j) : p i=i :=
  h (p i) (hp i)

/-- Actual algebraic independent-shore Lie isolation: a bracket with
an isolated plus generator cannot create a minus component. -/
theorem isolated_plus_bracket {R : Type*} [Ring R] (k w v : R) :
    ((k,0):R×R)*(w,v)-(w,v)*(k,0)=(k*w-w*k,0) := by simp

/-- The second nested commutator against an isolated conjugate generator
stays on the selected shore exactly. -/
theorem isolated_nested_bracket {R : Type*} [Ring R] (k w v h : R) :
    (((k,0):R×R)*(w,v)-(w,v)*(k,0))*(h,0)-
      (h,0)*(((k,0):R×R)*(w,v)-(w,v)*(k,0))=
      ((k*w-w*k)*h-h*(k*w-w*k),0) := by simp

/-- Exact symplectic label determinant identity behind the isolated
Fourier bracket and its subsequent conjugate-label bracket. -/
theorem nested_stripe_determinant (w k : ℤ×ℤ) :
    ((w.1+k.1)*(-k.2)-(w.2+k.2)*(-k.1))= -(w.1*k.2-w.2*k.1) := by ring

end Signs
end Bgs.CombPhaseDysonConstituents

#print axioms Bgs.CombPhaseDysonConstituents.static_exterior_factor
#print axioms Bgs.CombPhaseDysonConstituents.static_exterior_rank
#print axioms Bgs.CombPhaseDysonConstituents.static_phase_scattering
#print axioms Bgs.CombPhaseDysonConstituents.stationary_elimination
#print axioms Bgs.CombPhaseDysonConstituents.nested_cycle_sum
#print axioms Bgs.CombPhaseDysonConstituents.nested_comb_recurrence
#print axioms Bgs.CombPhaseDysonConstituents.bare_comb_stationary
#print axioms Bgs.CombPhaseDysonConstituents.rebase_involution
#print axioms Bgs.CombPhaseDysonConstituents.complete_displacement_transform
#print axioms Bgs.CombPhaseDysonConstituents.adaptive_mask_variation
#print axioms Bgs.CombPhaseDysonConstituents.shifted_phase_harmonic
#print axioms Bgs.CombPhaseDysonConstituents.signed_bin_coupling
#print axioms Bgs.CombPhaseDysonConstituents.collision_exclusion_bound
#print axioms Bgs.CombPhaseDysonConstituents.localized_mask_counting
#print axioms Bgs.CombPhaseDysonConstituents.conditional_amplitude_mass
#print axioms Bgs.CombPhaseDysonConstituents.intensity_gram_entry
#print axioms Bgs.CombPhaseDysonConstituents.intensity_gram_symmetric
#print axioms Bgs.CombPhaseDysonConstituents.intensity_gram_row
#print axioms Bgs.CombPhaseDysonConstituents.intensity_gram_quadratic
#print axioms Bgs.CombPhaseDysonConstituents.centered_gram_covariance
#print axioms Bgs.CombPhaseDysonConstituents.reference_gram_derivative
#print axioms Bgs.CombPhaseDysonConstituents.weighted_pair_antisymmetry
#print axioms Bgs.CombPhaseDysonConstituents.centered_gram_psd
#print axioms Bgs.CombPhaseDysonConstituents.weighted_dyson_error
#print axioms Bgs.CombPhaseDysonConstituents.intensity_score_budget
#print axioms Bgs.CombPhaseDysonConstituents.sign_preserved_charge
#print axioms Bgs.CombPhaseDysonConstituents.mixed_charge_split
#print axioms Bgs.CombPhaseDysonConstituents.signed_zsmul_twice
#print axioms Bgs.CombPhaseDysonConstituents.affine_fixed_action
#print axioms Bgs.CombPhaseDysonConstituents.sign_group_permutation_count
#print axioms Bgs.CombPhaseDysonConstituents.singleton_sign_fixed
#print axioms Bgs.CombPhaseDysonConstituents.isolated_plus_bracket
#print axioms Bgs.CombPhaseDysonConstituents.isolated_nested_bracket
#print axioms Bgs.CombPhaseDysonConstituents.nested_stripe_determinant

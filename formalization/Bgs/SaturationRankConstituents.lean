import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Data.ZMod.Basic

/-! Finite exact scopes for TRACE1883 and TRACE1884: logarithmic response and
product modulus for arbitrary finite real fields, positive/strict cutoff lemmas,
finite kernel row and diagonal estimates, actual finite matching/tooth budgets,
finite exterior squared-tail transport, and exact N=41 modular arithmetic.
Not a proof of native pressure, infinite convergence, unitary interlacing,
Gauss sums, or the full fixed-map BGS target. -/
namespace Bgs.SaturationRankConstituents
open Finset BigOperators

theorem logBounds (t : ℝ) (ht : 0 ≤ t) :
    t / (1+t) ≤ Real.log (1+t) ∧ Real.log (1+t) ≤ t := by
  have hp : 0 < 1+t := by linarith
  have h := Real.log_le_sub_one_of_pos (inv_pos.mpr hp)
  rw [Real.log_inv] at h
  constructor
  · have he : t/(1+t) = 1-(1+t)⁻¹ := by field_simp; ring
    rw [he]
    linarith
  · linarith [Real.log_le_sub_one_of_pos hp]

theorem logEnergyLoss (u z : ℝ) (hu : u ≠ 0) :
    0 ≤ z^2 - Real.log (1+(u*z)^2)/u^2 ∧
    z^2 - Real.log (1+(u*z)^2)/u^2 ≤ z^2 * (u*z)^2 := by
  have hp : 0 < u^2 := sq_pos_of_ne_zero hu
  have ht : 0 ≤ (u*z)^2 := sq_nonneg _
  obtain ⟨hl, hh⟩ := logBounds _ ht
  constructor
  · have h := (div_le_iff₀ hp).2 (show Real.log (1+(u*z)^2) ≤ z^2*u^2 by nlinarith)
    linarith
  · have ha : (u*z)^2 - (u*z)^2 * (u*z)^2 ≤ (u*z)^2/(1+(u*z)^2) := by
      apply (le_div_iff₀ (by positivity)).2
      nlinarith [mul_nonneg ht (sq_nonneg ((u*z)^2))]
    have hb := (le_div_iff₀ hp).2 (show (z^2-z^2*(u*z)^2)*u^2 ≤ Real.log (1+(u*z)^2) by
      calc
        _ = (u*z)^2 - (u*z)^2*(u*z)^2 := by ring
        _ ≤ _ := ha.trans hl)
    linarith

theorem logEnergyNonnegative (u z : ℝ) :
    0 ≤ Real.log (1+(u*z)^2)/u^2 := by
  exact div_nonneg (Real.log_nonneg (by nlinarith [sq_nonneg (u*z)])) (sq_nonneg u)

theorem finiteHighTail {ι : Type*} (S : Finset ι) (u δ : ℝ) (z : ι → ℝ)
    (hu : u ≠ 0) (h : ∀ i ∈ S, (u*z i)^2 ≤ δ) :
    0 ≤ (∑ i ∈ S, z i ^2) - ∑ i ∈ S, Real.log (1+(u*z i)^2)/u^2 ∧
    (∑ i ∈ S, z i ^2) - (∑ i ∈ S, Real.log (1+(u*z i)^2)/u^2) ≤ δ * ∑ i ∈ S, z i^2 := by
  rw [← sum_sub_distrib, mul_sum]
  constructor
  · exact sum_nonneg fun i _ => (logEnergyLoss u (z i) hu).1
  · apply sum_le_sum
    intro i hi
    calc
      _ ≤ z i^2*(u*z i)^2 := (logEnergyLoss u (z i) hu).2
      _ ≤ δ*z i^2 := by nlinarith [mul_le_mul_of_nonneg_left (h i hi) (sq_nonneg (z i))]

theorem finiteTailSandwich {ι : Type*} [DecidableEq ι] (S L H : Finset ι)
    (hL : L ⊆ H) (hH : H ⊆ S) (z F : ι → ℝ) (e₁ e₂ : ℝ)
    (hf : ∀ i ∈ S, 0 ≤ F i ∧ F i ≤ z i^2)
    (hLow : ∑ i ∈ L, F i ≤ e₁)
    (hHigh : (∑ i ∈ S \ H, (z i^2 - F i)) ≤ e₂) :
    (∑ i ∈ S \ H, z i^2) - e₂ ≤ (∑ i ∈ S, F i) ∧
      (∑ i ∈ S, F i) ≤ (∑ i ∈ S \ L, z i^2) + e₁ := by
  have hLS := hL.trans hH
  have ha : ∑ i ∈ S \ H, F i ≤ ∑ i ∈ S, F i :=
    sum_le_sum_of_subset_of_nonneg sdiff_subset (fun i hi _ => (hf i hi).1)
  rw [sum_sub_distrib] at hHigh
  constructor
  · linarith
  · have hb : ∑ i ∈ S \ L, F i ≤ ∑ i ∈ S \ L, z i^2 :=
      sum_le_sum fun i hi => (hf i (mem_sdiff.mp hi).1).2
    have hc := sum_sdiff hLS (f := F)
    linarith

theorem blockTransfer {ι : Type*} (S : Finset ι) (w E : ι → ℝ) (W B : ℝ)
    (hW : 0 ≤ W) (hE : ∀ i ∈ S, 0 ≤ E i)
    (hw : ∀ i ∈ S, w i ≤ W) (hB : ∑ i ∈ S, E i ≤ B) :
    ∑ i ∈ S, w i * E i ≤ W*B := by
  calc
    _ ≤ ∑ i ∈ S, W*E i := sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hw i hi) (hE i hi)
    _ = W*∑ i ∈ S, E i := (mul_sum _ _ _).symm
    _ ≤ _ := mul_le_mul_of_nonneg_left hB hW

theorem finiteMatchedCountBudget {ι : Type*} (S : Finset ι) (a b : ι → ℝ)
    (r s e N : ℝ) (hN : 0 < N) (hs : 0 ≤ s)
    (ha : ∑ i ∈ S, a i^2 ≤ N*s^2)
    (hb : ∑ i ∈ S, b i ≤ N*e)
    (hr : ∀ i ∈ S, r ≤ a i+b i) :
    r*((S.card:ℝ)/N) ≤ s*Real.sqrt ((S.card:ℝ)/N)+e := by
  have hCS := Finset.sum_mul_sq_le_sq_mul_sq S a (fun _ => (1:ℝ))
  simp only [mul_one, one_pow, sum_const, nsmul_eq_mul, mul_one] at hCS
  have hc : (∑ i ∈ S, a i)^2 ≤ (S.card:ℝ) * (N*s^2) := by
    calc
      _ ≤ (∑ i ∈ S, a i^2)*S.card := hCS
      _ ≤ _ := by nlinarith [mul_le_mul_of_nonneg_right ha (show 0 ≤ (S.card:ℝ) by positivity)]
  have hq : 0 ≤ (S.card:ℝ)/N := by positivity
  have ht : (N*s*Real.sqrt ((S.card:ℝ)/N))^2 = (S.card:ℝ)*(N*s^2) := by
    rw [mul_pow, Real.sq_sqrt hq]
    field_simp
  have hpos : 0 ≤ N*s*Real.sqrt ((S.card:ℝ)/N) := by positivity
  have hd : ∑ i ∈ S, a i ≤ N*s*Real.sqrt ((S.card:ℝ)/N) := by
    rw [← ht] at hc
    nlinarith
  have he : (S.card:ℝ)*r ≤ (∑ i ∈ S, a i)+(∑ i ∈ S, b i) := by
    simpa [sum_add_distrib] using sum_le_sum hr
  rw [← mul_div_assoc]
  apply (div_le_iff₀ hN).2
  nlinarith


theorem toothBadBudget {ι : Type*} (S B : Finset ι) (c : ι → ℝ) (h C : ℝ)
    (hB : B ⊆ S) (hc : ∀ i ∈ S, 0 ≤ c i)
    (hbad : ∀ i ∈ B, h ≤ c i) (hC : ∑ i ∈ S, c i ≤ C) :
    (B.card:ℝ)*h ≤ C := by
  calc
    _ = ∑ _i ∈ B, h := by simp [nsmul_eq_mul]
    _ ≤ ∑ i ∈ B, c i := sum_le_sum hbad
    _ ≤ ∑ i ∈ S, c i := sum_le_sum_of_subset_of_nonneg hB (fun i hi _ => hc i hi)
    _ ≤ _ := hC

theorem rankBudgetGoodTeeth {ι : Type*} [DecidableEq ι]
    (S B : Finset ι) (c : ι → ℝ) (h C N x : ℝ) (hh : 0 < h)
    (hB : B ⊆ S) (hc : ∀ i ∈ S, 0 ≤ c i)
    (hbad : ∀ i ∈ B, h ≤ c i) (hC : ∑ i ∈ S, c i ≤ C)
    (hcut : C < N*x^2) :
    (S.card:ℝ)-N*x^2/h < ((S \ B).card:ℝ) := by
  have hb := toothBadBudget S B c h C hB hc hbad hC
  have hd : (B.card:ℝ) < N*x^2/h := (lt_div_iff₀ hh).2 (lt_of_le_of_lt hb hcut)
  rw [card_sdiff_of_subset hB, Nat.cast_sub (card_le_card hB)]
  linarith

theorem tailCutoffStability (S a b δ : ℝ) (h : |a-b| ≤ δ) :
    |max 0 (S-a)-max 0 (S-b)| ≤ δ := by
  rw [abs_le] at h ⊢
  rcases le_total 0 (S-a) with ha|ha <;>
    rcases le_total 0 (S-b) with hb|hb
  · rw [max_eq_right ha, max_eq_right hb]; constructor <;> linarith [h.1,h.2]
  · rw [max_eq_right ha,max_eq_left hb]; constructor <;> linarith [h.1,h.2]
  · rw [max_eq_left ha,max_eq_right hb]; constructor <;> linarith [h.1,h.2]
  · rw [max_eq_left ha,max_eq_left hb]; constructor <;> linarith [h.1,h.2]

/-- Modular checked coefficient update with provided inverses, not the Gauss sum. -/
theorem N41Row1 :
    (15 : ZMod 41) + 15 = 30 ∧
    (4 : ZMod 41)*30*27 = 1 ∧
    (2 : ZMod 41)*30*13 = 1 ∧
    (15 : ZMod 41) - 31^2*27 = 21 ∧
    -(31 : ZMod 41)*31*13 = 12 := by decide

theorem N41Row2 :
    (21 : ZMod 41)+15=36 ∧
    (4 : ZMod 41)*36*2=1 ∧
    (2 : ZMod 41)*36*4=1 ∧
    (21 : ZMod 41)-12^2*2=20 ∧
    -(12 : ZMod 41)*31*4=29 ∧
    (15 : ZMod 41)-31^2*2=20 := by decide

theorem N41Row3 :
    (20 : ZMod 41)+15=35 ∧
    (4 : ZMod 41)*35*29=1 ∧
    (2 : ZMod 41)*35*17=1 ∧
    (20 : ZMod 41)-29^2*29=26 ∧
    -(29 : ZMod 41)*31*17=10 ∧
    (15 : ZMod 41)-31^2*29=26 := by decide

theorem N41Row4 :
    (26 : ZMod 41)+15=0 ∧ (10 : ZMod 41)+31=0 := by decide


theorem countComparison {ι κ : Type*} (S : Finset ι) (R : Finset κ)
    (u v : ι → κ → ℝ) (w : κ → ℝ) (p L B : ℝ)
    (hw : ∀ j ∈ R, 0 ≤ w j)
    (hRank : ∀ j ∈ R, |(∑ i ∈ S,u i j)-(∑ i ∈ S,v i j)| ≤ p)
    (hBase : ∑ j ∈ R, w j * |(∑ i ∈ S,v i j)-L| ≤ B) :
    ∑ j ∈ R, w j * |(∑ i ∈ S,u i j)-L| ≤ B+p*(∑ j ∈ R,w j) := by
  have h : ∑ j ∈ R, w j * |(∑ i ∈ S,u i j)-L|
      ≤ ∑ j ∈ R, w j * (p+|(∑ i ∈ S,v i j)-L|) := by
    apply sum_le_sum
    intro j hj
    apply mul_le_mul_of_nonneg_left _ (hw j hj)
    calc
      _ ≤ |(∑ i ∈ S,u i j)-(∑ i ∈ S,v i j)|+|(∑ i ∈ S,v i j)-L| := by
        have hh := abs_add_le ((∑ i ∈ S,u i j)-(∑ i ∈ S,v i j)) ((∑ i ∈ S,v i j)-L)
        rwa [show ((∑ i ∈ S,u i j)-(∑ i ∈ S,v i j))+((∑ i ∈ S,v i j)-L) = (∑ i ∈ S,u i j)-L by ring] at hh
      _ ≤ _ := add_le_add_left (hRank j hj) _
  simp only [mul_add, sum_add_distrib, mul_comm _ p, ← mul_sum] at h
  linarith


theorem logRatioStrict (t v : ℝ) (ht : 0<t) (htv : t<v) :
    Real.log (1+v)/v < Real.log (1+t)/t := by
  have h := strictConcaveOn_log_Ioi.secant_strict_mono
    (show (1:ℝ) ∈ Set.Ioi 0 by norm_num) (show 1+t ∈ Set.Ioi 0 by exact add_pos_of_pos_of_nonneg zero_lt_one ht.le)
    (show 1+v ∈ Set.Ioi 0 by exact add_pos_of_pos_of_nonneg zero_lt_one (ht.trans htv).le)
    (show 1+t ≠ (1:ℝ) by linarith) (show 1+v ≠ (1:ℝ) by linarith)
    (show 1+t<1+v by linarith)
  simpa [Real.log_one] using h

theorem logResponseStrict (u v z : ℝ) (hu : 0<u) (huv : u<v) (hz : z≠0) :
    Real.log (1+(v*z)^2)/v^2 < Real.log (1+(u*z)^2)/u^2 := by
  have hv := hu.trans huv
  have hzpos : 0<z^2 := sq_pos_of_ne_zero hz
  have hu2 : u^2<v^2 := by nlinarith
  have ht : 0<(u*z)^2 := sq_pos_of_ne_zero (mul_ne_zero hu.ne' hz)
  have hv2 : (u*z)^2 < (v*z)^2 := by
    simpa [mul_pow] using mul_lt_mul_of_pos_right hu2 hzpos
  have hr := mul_lt_mul_of_pos_right (logRatioStrict _ _ ht hv2) hzpos
  rw [show Real.log (1+(v*z)^2)/(v*z)^2*z^2 = Real.log (1+(v*z)^2)/v^2 by field_simp,
      show Real.log (1+(u*z)^2)/(u*z)^2*z^2 = Real.log (1+(u*z)^2)/u^2 by field_simp] at hr
  exact hr

theorem finiteResponseStrict {ι : Type*} (S : Finset ι) (u v : ℝ) (z : ι→ℝ)
    (hu : 0<u) (huv : u<v) (hz : ∃ i ∈ S, z i≠0) :
    ∑ i ∈ S, Real.log (1+(v*z i)^2)/v^2 <
      ∑ i ∈ S, Real.log (1+(u*z i)^2)/u^2 := by
  apply sum_lt_sum
  · intro i _
    by_cases h : z i=0
    · simp [h, Real.log_one]
    · exact (logResponseStrict u v (z i) hu huv h).le
  · obtain ⟨i, hi, hn⟩ := hz
    exact ⟨i, hi, logResponseStrict u v (z i) hu huv hn⟩


theorem finiteKernelDiagonal {ι : Type*} [DecidableEq ι] (S : Finset ι)
    (n : ι→ℝ) (K : ι→ι→ℝ) (C : ℝ)
    (hn : ∀ i ∈ S, 0 ≤ n i) (hK : ∀ i ∈ S, ∀ j ∈ S, 0 ≤ K i j)
    (hdiag : ∀ i ∈ S, K i i = C) :
    C*(∑ i ∈ S,n i^2) ≤ ∑ i ∈ S, ∑ j ∈ S,n i*n j*K i j := by
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  calc
    C*n i^2 = n i*n i*K i i := by rw [hdiag i hi]; ring
    _ ≤ _ := single_le_sum (f := fun j => n i*n j*K i j)
      (fun j hj => mul_nonneg (mul_nonneg (hn i hi) (hn j hj)) (hK i hi j hj)) hi

theorem finiteFejerDiagonalLower {ι : Type*} [DecidableEq ι] (S : Finset ι)
    (n : ι→ℝ) (K : ι→ι→ℝ) (N E : ℝ)
    (hn : ∀ i ∈ S, 0 ≤ n i) (hN : ∑ i ∈ S,n i = N)
    (hK : ∀ i ∈ S, ∀ j ∈ S, 0 ≤ K i j)
    (hdiag : ∀ i ∈ S, K i i = 2*(S.card:ℝ)+1)
    (hFejer : ∑ i ∈ S, ∑ j ∈ S,n i*n j*K i j ≤ N^2+2*E) :
    N^2 ≤ 2*E := by
  have h1 := finiteKernelDiagonal S n K (2*(S.card:ℝ)+1) hn hK hdiag
  have hc := Finset.sum_mul_sq_le_sq_mul_sq S n (fun _ => (1:ℝ))
  simp only [mul_one,one_pow,sum_const,nsmul_eq_mul,mul_one,hN] at hc
  have hpos : 0 ≤ ∑ i ∈ S,n i^2 := sum_nonneg fun i _ => sq_nonneg _
  nlinarith

theorem finiteSymmetricKernelBudget {ι : Type*} (S : Finset ι)
    (n : ι→ℝ) (K : ι→ι→ℝ) (B : ℝ)
    (hK : ∀ i ∈ S, ∀ j ∈ S, 0 ≤ K i j)
    (hsym : ∀ i ∈ S, ∀ j ∈ S, K i j = K j i)
    (hrow : ∀ i ∈ S, ∑ j ∈ S, K i j ≤ B) :
    ∑ i ∈ S,∑ j ∈ S,n i*n j*K i j ≤ B*(∑ i ∈ S,n i^2) := by
  have hbound : ∀ i ∈ S, ∀ j ∈ S,
      n i*n j*K i j ≤ ((n i^2+n j^2)/2)*K i j := by
    intro i hi j hj
    exact mul_le_mul_of_nonneg_right (by nlinarith [sq_nonneg (n i-n j)]) (hK i hi j hj)
  have h1 : (∑ i ∈ S, ∑ j ∈ S, n j^2*K i j) = ∑ i ∈ S, n i^2*(∑ j ∈ S,K i j) := by
    rw [sum_comm]
    apply sum_congr rfl
    intro i hi
    rw [mul_sum]
    exact sum_congr rfl fun j hj => by rw [hsym j hj i hi]
  have h2 : (∑ i ∈ S, ∑ j ∈ S, n i^2*K i j) = ∑ i ∈ S, n i^2*(∑ j ∈ S,K i j) := by
    exact sum_congr rfl fun i _ => (mul_sum _ _ _).symm
  calc
    _ ≤ ∑ i ∈ S,∑ j ∈ S,((n i^2+n j^2)/2)*K i j :=
      sum_le_sum fun i hi => sum_le_sum fun j hj => hbound i hi j hj
    _ = ∑ i ∈ S,n i^2*(∑ j ∈ S,K i j) := by
      simp only [show ∀ a b c : ℝ, ((a+b)/2)*c = (a*c+b*c)/2 by intro a b c; ring]
      simp only [← sum_div, sum_add_distrib]
      rw [h1,h2]
      ring
    _ ≤ _ := by
      rw [mul_sum]
      exact sum_le_sum fun i hi => by nlinarith [mul_le_mul_of_nonneg_left (hrow i hi) (sq_nonneg (n i))]


theorem imaginaryFactorNormSq (y : ℝ) :
    Complex.normSq (1+Complex.I*(y:ℂ)) = 1+y^2 := by
  simp [Complex.normSq_apply]
  ring

theorem finiteProductModulus {ι : Type*} (S : Finset ι) (y : ι→ℝ) :
    Complex.normSq (∏ i ∈ S, (1+Complex.I*(y i:ℂ))) = ∏ i ∈ S, (1+(y i)^2) := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | insert a S ha ih =>
    rw [prod_insert ha, prod_insert ha,Complex.normSq_mul,imaginaryFactorNormSq,ih]

theorem finiteProductNonzero {ι : Type*} (S : Finset ι) (y : ι→ℝ) :
    (∏ i ∈ S, (1+Complex.I*(y i:ℂ))) ≠ 0 := by
  intro h
  have hh := finiteProductModulus S y
  rw [h,Complex.normSq_zero] at hh
  have hp : 0 < ∏ i ∈ S,(1+(y i)^2) := prod_pos fun i _ => by positivity
  linarith

theorem finiteProductLogModulus {ι : Type*} (S : Finset ι) (y : ι→ℝ) :
    Real.log (Complex.normSq (∏ i ∈ S, (1+Complex.I*(y i:ℂ)))) =
      ∑ i ∈ S, Real.log (1+(y i)^2) := by
  rw [finiteProductModulus]
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | insert a S ha ih =>
    rw [prod_insert ha,sum_insert ha,Real.log_mul (by positivity) (ne_of_gt (prod_pos fun i _ => by positivity)),ih]


theorem finiteLowTail {ι : Type*} (S : Finset ι) (u A : ℝ) (z : ι→ℝ)
    (_hA : 0 ≤ A) (hz : ∀ i ∈ S, (z i)^2 ≤ A) :
    ∑ i ∈ S, Real.log (1+(u*z i)^2)/u^2 ≤
      (S.card:ℝ)*(Real.log (1+u^2*A)/u^2) := by
  rw [← nsmul_eq_mul, ← sum_const]
  apply sum_le_sum
  intro i hi
  apply div_le_div_of_nonneg_right _ (sq_nonneg u)
  apply Real.log_le_log (by positivity)
  rw [mul_pow]
  gcongr
  exact hz i hi

theorem N41TraceSignPowers :
    (30:ZMod 41)^20 = -1 ∧ (36:ZMod 41)^20 = 1 ∧ (35:ZMod 41)^20 = -1 ∧
    (15+31+15:ZMod 41)^20 = 1 ∧ (21+12+21:ZMod 41)^20 = -1 ∧
    (20+29+20:ZMod 41)^20 = -1 ∧ (26+10+26:ZMod 41)^20 = 1 := by decide

theorem finiteTau41Guard : (41:ℚ) * (1/10^80) * (79/50) < 1/10^78 := by norm_num


theorem exteriorTailPoint (X Z : ℂ) (B L : ℝ) (_hB : 0≤B) (hL : 0≤L)
    (h : ‖X-Z‖≤B) (hx : 2*B+L<‖X‖) :
    B+L<‖Z‖ ∧ ‖X‖^2≤4*‖Z‖^2 := by
  have htriangle : ‖X‖≤‖X-Z‖+‖Z‖ := by
    have ht := norm_add_le (X-Z) Z
    simpa using ht
  have hz : B+L<‖Z‖ := by linarith
  constructor
  · exact hz
  · nlinarith [norm_nonneg X, norm_nonneg Z,
      mul_nonneg (show 0≤2*‖Z‖-‖X‖ by linarith) (show 0≤2*‖Z‖+‖X‖ by positivity)]

theorem exteriorTailBudget {ι : Type*} (S : Finset ι) (X Z : ι→ℂ) (w : ι→ℝ)
    (B L : ℝ) (hB : 0≤B) (hL : 0≤L) (hw : ∀ i ∈ S, 0≤w i)
    (h : ∀ i ∈ S, ‖X i-Z i‖≤B) :
    ∑ i ∈ S, w i*(if 2*B+L<‖X i‖ then ‖X i‖^2 else 0) ≤
      4*(∑ i ∈ S, w i*(if B+L<‖Z i‖ then ‖Z i‖^2 else 0)) := by
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  split_ifs with hx hz
  · have hp := (exteriorTailPoint (X i) (Z i) B L hB hL (h i hi) hx).2
    nlinarith [mul_le_mul_of_nonneg_left hp (hw i hi)]
  · exact False.elim (hz (exteriorTailPoint (X i) (Z i) B L hB hL (h i hi) hx).1)
  · rw [mul_zero]; exact mul_nonneg (by norm_num) (mul_nonneg (hw i hi) (sq_nonneg _))
  · simp

#print axioms logBounds
#print axioms logEnergyLoss
#print axioms logEnergyNonnegative
#print axioms finiteHighTail
#print axioms finiteTailSandwich
#print axioms blockTransfer
#print axioms finiteMatchedCountBudget
#print axioms toothBadBudget
#print axioms rankBudgetGoodTeeth
#print axioms tailCutoffStability
#print axioms N41Row1
#print axioms N41Row2
#print axioms N41Row3
#print axioms N41Row4
#print axioms countComparison
#print axioms logRatioStrict
#print axioms logResponseStrict
#print axioms finiteResponseStrict
#print axioms finiteKernelDiagonal
#print axioms finiteFejerDiagonalLower
#print axioms finiteSymmetricKernelBudget
#print axioms imaginaryFactorNormSq
#print axioms finiteProductModulus
#print axioms finiteProductNonzero
#print axioms finiteProductLogModulus
#print axioms finiteLowTail
#print axioms N41TraceSignPowers
#print axioms finiteTau41Guard
#print axioms exteriorTailPoint
#print axioms exteriorTailBudget

end Bgs.SaturationRankConstituents

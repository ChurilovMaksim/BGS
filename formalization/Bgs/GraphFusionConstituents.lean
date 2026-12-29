import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.BigOperators.Ring.Finset

open Finset BigOperators
/-! Finite analytic and algebraic constituents of TRACE1897/1898.
Exact probability-normalized basis products and Cauchy, finite positive
normalization and all-order Jensen, controlled fibre maps, signed finite
incidence inversion, genuine fixed-action gcd and Laurent compression,
and eigenproduct estimates. Native W6 amplitude bounds, toral kernel
determinant identification, full graph law and BGS remain separate. -/
namespace Bgs.GraphFusionConstituents

theorem productSumExact {ι G : Type*} [Fintype ι] [DecidableEq ι] [Fintype G]
    (f : ι→G→ℝ) :
    (∑ x : ι→G, ∏ i, f i (x i)) = ∏ i, ∑ a : G, f i a := by
  classical
  simpa using (Finset.sum_prod_piFinset (univ : Finset G) f)

theorem basisSumExact {ι G Ω : Type*} [Fintype ι] [DecidableEq ι] [Fintype G] [Fintype Ω]
    (e : Ω ≃ (ι→G)) (f : ι→G→ℝ) :
    (∑ x : Ω, ∏ i, f i (e x i)) = ∏ i, ∑ a : G, f i a := by
  calc
    _ = ∑ x : ι→G, ∏ i, f i (x i) := e.sum_comp (fun x => ∏ i, f i (x i))
    _ = _ := productSumExact f

theorem basisNormalizedL2 {ι G Ω : Type*} [Fintype ι] [DecidableEq ι] [Fintype G] [Fintype Ω]
    [Nonempty G] (e : Ω ≃ (ι→G)) (f : ι→G→ℂ) :
    (∑ x : Ω, ‖∏ i, f i (e x i)‖^2)/(Fintype.card Ω:ℝ) =
      ∏ i, ((∑ a : G, ‖f i a‖^2)/(Fintype.card G:ℝ)) := by
  classical
  simp_rw [norm_prod, ← prod_pow]
  rw [basisSumExact e (fun i a => ‖f i a‖^2)]
  rw [prod_div_distrib, prod_const, card_univ, ← Nat.cast_pow]
  congr 2
  exact (Fintype.card_congr e).trans (Fintype.card_fun)

theorem finiteTwoBasisRaw {Ω : Type*} (S : Finset Ω) (A B F : Ω→ℂ)
    (L R M : ℝ) (hL : 0≤L) (hR : 0≤R) (hM : 0≤M)
    (ha : ∑ x ∈ S, ‖A x‖^2 ≤ L^2)
    (hb : ∑ x ∈ S, ‖B x‖^2 ≤ R^2) (hf : ∀ x ∈ S, ‖F x‖≤M) :
    ‖∑ x ∈ S, A x*B x*F x‖ ≤ M*L*R := by
  have hCS := Finset.sum_mul_sq_le_sq_mul_sq S (fun x => ‖A x‖) (fun x => ‖B x‖)
  have hprod : (∑ x ∈ S, ‖A x‖*‖B x‖)^2 ≤ (L*R)^2 := by
    calc
      _ ≤ (∑ x ∈ S, ‖A x‖^2)*(∑ x ∈ S, ‖B x‖^2) := hCS
      _ ≤ L^2*R^2 := mul_le_mul ha hb (sum_nonneg fun _ _ => sq_nonneg _) (sq_nonneg _)
      _ = _ := by ring
  have hpos : 0≤L*R := mul_nonneg hL hR
  have hS : ∑ x ∈ S, ‖A x‖*‖B x‖ ≤ L*R := by nlinarith
  calc
    _ ≤ ∑ x ∈ S, ‖A x*B x*F x‖ := norm_sum_le _ _
    _ ≤ ∑ x ∈ S, M*(‖A x‖*‖B x‖) := by
      apply sum_le_sum
      intro x hx
      simp only [norm_mul]
      nlinarith [mul_le_mul_of_nonneg_left (hf x hx) (mul_nonneg (norm_nonneg (A x)) (norm_nonneg (B x)))]
    _ = M*(∑ x ∈ S, ‖A x‖*‖B x‖) := (mul_sum _ _ _).symm
    _ ≤ M*(L*R) := mul_le_mul_of_nonneg_left hS hM
    _ = _ := by ring

theorem finitePairedNormalization {Ω ι : Type*} (S : Finset Ω) (T : Finset ι)
    (F : ι→Ω→ℂ) (x₀ : Ω) (hx₀ : x₀∈S) (D : ℝ) (hD : 0<D) :
    (∏ i ∈ T, ‖F i x₀‖^2)/D ≤ (∑ x ∈ S, ∏ i ∈ T, ‖F i x‖^2)/D := by
  apply div_le_div_of_nonneg_right _ hD.le
  exact single_le_sum (f := fun x => ∏ i ∈ T, ‖F i x‖^2)
    (fun x _ => prod_nonneg fun i _ => sq_nonneg _) hx₀

theorem commonStarNormalization {Ω : Type*} (S : Finset Ω) (a : Ω→ℝ)
    (D : ℝ) (hD : 0<D) (hcard : (S.card:ℝ)≤D) :
    (∑ x ∈ S,a x)^2/D ≤ ∑ x ∈ S,a x^2 := by
  apply (div_le_iff₀ hD).2
  have h := Finset.sum_mul_sq_le_sq_mul_sq S a (fun _ => (1:ℝ))
  simp only [mul_one, one_pow, sum_const, nsmul_eq_mul, mul_one] at h
  exact h.trans (mul_le_mul_of_nonneg_left hcard (sum_nonneg fun _ _ => sq_nonneg _))

theorem indexInflation {Ω G : Type*} [DecidableEq G] (S : Finset Ω) (T : Finset G) (f : G→ℝ)
    (p : Ω→G) (D I : ℝ) (hD : 0<D) (_hI : 0≤I)
    (hf : ∀ y ∈ T, 0≤f y) (hp : ∀ x ∈ S,p x∈T)
    (hcount : ∀ y ∈ T, ((S.filter (fun x => p x=y)).card:ℝ) ≤ I*D) :
    (∑ x ∈ S,f (p x))/D ≤ I*(∑ y ∈ T,f y) := by
  classical
  have he : (∑ x ∈ S,f (p x)) = ∑ y ∈ T, ((S.filter (fun x=>p x=y)).card:ℝ)*f y := by
    rw [← sum_fiberwise_of_maps_to hp (fun x => f (p x))]
    apply sum_congr rfl
    intro y hy
    rw [← nsmul_eq_mul, ← sum_const]
    exact sum_congr rfl fun x hx => by rw [(mem_filter.mp hx).2]
  rw [he]
  apply (div_le_iff₀ hD).2
  calc
    _ ≤ ∑ y ∈ T, (I*D)*f y := sum_le_sum fun y hy => mul_le_mul_of_nonneg_right (hcount y hy) (hf y hy)
    _ = _ := by rw [← mul_sum]; ring


theorem finiteFusedMass {ι : Type*} (S : Finset ι) (a b : ι→ℂ)
    (L R δ : ℝ) (k : ι→ℂ) (hL : 0≤L) (hR : 0≤R) (hδ : 0≤δ)
    (ha : ∑ x ∈ S, ‖a x‖^2 ≤ L^2) (hb : ∑ x ∈ S, ‖b x‖^2 ≤ R^2)
    (hk : ∀ x ∈ S, ‖k x‖≤δ) :
    ‖∑ x ∈ S,a x*b x*k x‖≤δ*L*R :=
  finiteTwoBasisRaw S a b k L R δ hL hR hδ ha hb hk

theorem fusedPairSquaredNorm {ι : Type*} (S : Finset ι) (a b : ι→ℂ)
    (A : ℝ) (ha : 0≤A) (h : ∀ x ∈ S, ‖a x‖≤A) :
    ∑ x ∈ S, ‖a x*b x‖^2 ≤ A^2*(∑ x ∈ S, ‖b x‖^2) := by
  rw [mul_sum]
  apply sum_le_sum
  intro x hx
  rw [norm_mul,mul_pow]
  exact mul_le_mul_of_nonneg_right (by nlinarith [norm_nonneg (a x),h x hx]) (sq_nonneg _)

/-- An exact finite inversion interface: the equality-pattern poset need
only supply its standard incidence-Möbius cancellation. -/
theorem exactPatternInversion {P : Type*} [DecidableEq P] [Fintype P]
    (μ ζ : P→P→ℂ) (f g : P→ℂ)
    (h : ∀ p, g p=∑ q,ζ p q*f q)
    (hm : ∀ p q, ∑ t, μ p t*ζ t q = if p=q then 1 else 0) (p : P) :
    ∑ t, μ p t*g t = f p := by
  simp_rw [h,mul_sum]
  rw [sum_comm]
  calc
    _ = ∑ q, (∑ t, μ p t*ζ t q)*f q := by
      congr 1
      funext q
      rw [sum_mul]
      simp_rw [mul_assoc]
    _ = _ := by
      simp_rw [hm]
      simp

theorem sparseEigenvalueUpper {ι : Type*} (S : Finset ι) (c : ι→ℝ)
    (t : ι→ℕ) (T : ℕ) (lam A : ℝ)
    (hlam : 1≤lam) (hA : 0≤A) (hc : ∀ i ∈ S, |c i|≤A)
    (ht : ∀ i ∈ S, t i≤T) :
    |∑ i ∈ S,c i*lam^(t i)| ≤ (S.card:ℝ)*A*lam^T := by
  have h0 : 0≤lam := by linarith
  calc
    _ ≤ ∑ i ∈ S, |c i*lam^(t i)| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i ∈ S,A*lam^T := by
      apply sum_le_sum
      intro i hi
      rw [abs_mul,abs_of_nonneg (pow_nonneg h0 _)]
      exact mul_le_mul (hc i hi) (pow_le_pow_right₀ hlam (ht i hi)) (pow_nonneg h0 _) hA
    _ = _ := by simp [nsmul_eq_mul]; ring

theorem sparseStableEigenvalueUpper {ι : Type*} (S : Finset ι) (c : ι→ℝ)
    (t : ι→ℕ) (lam A : ℝ) (hlam : 1≤lam) (hA : 0≤A) (hc : ∀ i ∈ S, |c i|≤A) :
    |∑ i ∈ S,c i*(lam⁻¹)^(t i)| ≤ (S.card:ℝ)*A := by
  have hp : 0 < lam := by linarith
  have hi : 0≤lam⁻¹ := inv_nonneg.mpr hp.le
  have h1 : lam⁻¹≤1 := by exact inv_le_one_of_one_le₀ hlam
  calc
    _ ≤ ∑ i ∈ S, |c i*(lam⁻¹)^(t i)| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i ∈ S,A := by
      apply sum_le_sum
      intro i hj
      rw [abs_mul,abs_of_nonneg (pow_nonneg hi _)]
      exact (mul_le_mul (hc i hj) (pow_le_one₀ hi h1) (pow_nonneg hi _) hA).trans (by simp)
    _ = _ := by simp [nsmul_eq_mul]

theorem sparseDeterminantUpper {ι : Type*} (S : Finset ι) (c : ι→ℝ)
    (t : ι→ℕ) (T : ℕ) (lam A : ℝ)
    (hlam : 1≤lam) (hA : 0≤A) (hc : ∀ i ∈ S, |c i|≤A) (ht : ∀ i ∈ S,t i≤T) :
    |(∑ i ∈ S,c i*lam^(t i))*(∑ i ∈ S,c i*(lam⁻¹)^(t i))| ≤
      ((S.card:ℝ)*A)^2*lam^T := by
  rw [abs_mul]
  calc
    _ ≤ ((S.card:ℝ)*A*lam^T)*((S.card:ℝ)*A) :=
      mul_le_mul (sparseEigenvalueUpper S c t T lam A hlam hA hc ht)
        (sparseStableEigenvalueUpper S c t lam A hlam hA hc) (abs_nonneg _) (by positivity)
    _ = _ := by ring


theorem periodicMultiple {α : Type*} (F : ℕ→α→α)
    (h0 : ∀ x,F 0 x=x) (hadd : ∀ a b x,F (a+b) x=F a (F b x))
    (m : ℕ) (x : α) (hm : F m x=x) (q : ℕ) : F (m*q) x=x := by
  induction q with
  | zero => simp [h0]
  | succ q ih => rw [Nat.mul_succ,hadd,hm,ih]

theorem periodicModulo {α : Type*} (F : ℕ→α→α)
    (h0 : ∀ x,F 0 x=x) (hadd : ∀ a b x,F (a+b) x=F a (F b x))
    (m : ℕ) (x : α) (hm : F m x=x) (n : ℕ) :
    F n x=F (n%m) x := by
  calc
    _ = F (n%m+m*(n/m)) x := by rw [Nat.mod_add_div]
    _ = _ := by rw [hadd,periodicMultiple F h0 hadd m x hm]

theorem gcdFixedPoint {α : Type*} (F : ℕ→α→α)
    (h0 : ∀ x,F 0 x=x) (hadd : ∀ a b x,F (a+b) x=F a (F b x))
    (m n : ℕ) (x : α) (hm : F m x=x) (hn : F n x=x) :
    F (m.gcd n) x=x := by
  induction m,n using Nat.gcd.induction with
  | H0 n => simpa using hn
  | H1 m n hp ih =>
    rw [Nat.gcd_rec]
    apply ih
    · exact (periodicModulo F h0 hadd m x hm n).symm.trans hn
    · exact hm

theorem fixedPolynomialCompression {α : Type*} [AddCommMonoid α]
    (F : ℕ→α→α) (h0 : ∀ x,F 0 x=x)
    (hadd : ∀ a b x,F (a+b) x=F a (F b x)) (m : ℕ)
    (x : α) (hm : F m x=x) {ι : Type*} (S : Finset ι) (t c : ι→ℕ) :
    ∑ i ∈ S, c i • F (t i) x = ∑ i ∈ S,c i • F (t i%m) x := by
  exact sum_congr rfl fun i _ => by rw [periodicModulo F h0 hadd m x hm]

theorem fusedFiberL2 {ι κ : Type*} [DecidableEq κ] (S : Finset ι) (T : Finset κ)
    (p : ι→κ) (a : ι→ℂ) (K : ℝ) (_hK : 0≤K)
    (hmap : ∀ x ∈ S,p x∈T)
    (hcap : ∀ y∈T, ((S.filter fun x=>p x=y).card:ℝ)≤K) :
    ∑ y ∈ T, ‖∑ x ∈ S.filter (fun x=>p x=y),a x‖^2 ≤
      K*(∑ x ∈ S, ‖a x‖^2) := by
  classical
  have h : ∀ y∈T, ‖∑ x ∈ S.filter (fun x=>p x=y),a x‖^2 ≤
      K*(∑ x ∈ S.filter (fun x=>p x=y), ‖a x‖^2) := by
    intro y hy
    let U := S.filter (fun x=>p x=y)
    have hn := norm_sum_le U a
    have hp : (∑ x ∈ U, ‖a x‖)^2 ≤ (∑ x ∈ U, ‖a x‖^2)*(U.card:ℝ) := by
      have hc := Finset.sum_mul_sq_le_sq_mul_sq U (fun x=>‖a x‖) (fun _=>(1:ℝ))
      simpa only [mul_one,one_pow,sum_const,nsmul_eq_mul,mul_one] using hc
    calc
      _ ≤ (∑ x ∈ U, ‖a x‖)^2 := by nlinarith [norm_nonneg (∑ x ∈ U,a x),sum_nonneg fun x (_ : x∈U)=>norm_nonneg (a x)]
      _ ≤ _ := hp.trans (by nlinarith [mul_le_mul_of_nonneg_left (hcap y hy) (sum_nonneg fun x (_ : x∈U)=>sq_nonneg (‖a x‖))])
  calc
    _ ≤ ∑ y ∈ T,K*(∑ x ∈ S.filter (fun x=>p x=y), ‖a x‖^2) := sum_le_sum h
    _ = _ := by rw [← mul_sum, sum_fiberwise_of_maps_to hmap]


theorem normalizedTwoBasis {Ω : Type*} (S : Finset Ω) (A B F : Ω→ℂ)
    (D L R M : ℝ) (hD : 0<D) (hL : 0≤L) (hR : 0≤R) (hM : 0≤M)
    (ha : (∑ x ∈ S, ‖A x‖^2)/D≤L^2)
    (hb : (∑ x ∈ S, ‖B x‖^2)/D≤R^2)
    (hf : ∀ x ∈ S, ‖F x‖≤M) :
    ‖(∑ x ∈ S,A x*B x*F x)/(D:ℂ)‖≤M*L*R := by
  have hDsqrt := Real.sq_sqrt hD.le
  have ha' : ∑ x ∈ S, ‖A x‖^2 ≤ (L*Real.sqrt D)^2 := by
    rw [mul_pow,hDsqrt]; exact (div_le_iff₀ hD).1 ha
  have hb' : ∑ x ∈ S, ‖B x‖^2 ≤ (R*Real.sqrt D)^2 := by
    rw [mul_pow,hDsqrt]; exact (div_le_iff₀ hD).1 hb
  have h := finiteTwoBasisRaw S A B F (L*Real.sqrt D) (R*Real.sqrt D) M
    (by positivity) (by positivity) hM ha' hb' hf
  rw [norm_div,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hD]
  apply (div_le_iff₀ hD).2
  calc
    _ ≤ M*(L*Real.sqrt D)*(R*Real.sqrt D) := h
    _ = M*L*R*(Real.sqrt D)^2 := by ring
    _ = _ := by rw [hDsqrt]

theorem chargedAutomorphismNetwork {ι G Ω : Type*}
    [Fintype ι] [DecidableEq ι] [Fintype G] [Nonempty G] [Fintype Ω] [Nonempty Ω]
    (e₁ e₂ : Ω ≃ (ι→G)) (a b : ι→G→ℂ) (F : Ω→ℂ) (M : ℝ)
    (hM : 0≤M) (hf : ∀ x, ‖F x‖≤M) :
    ‖(∑ x : Ω, (∏ i,a i (e₁ x i))*(∏ i,b i (e₂ x i))*F x)/(Fintype.card Ω:ℂ)‖ ≤
      M*Real.sqrt (∏ i, (∑ y:G,‖a i y‖^2)/(Fintype.card G:ℝ))*
        Real.sqrt (∏ i, (∑ y:G,‖b i y‖^2)/(Fintype.card G:ℝ)) := by
  have ha : 0≤∏ i, (∑ y:G,‖a i y‖^2)/(Fintype.card G:ℝ) := by positivity
  have hb : 0≤∏ i, (∑ y:G,‖b i y‖^2)/(Fintype.card G:ℝ) := by positivity
  apply normalizedTwoBasis univ (fun x=>∏ i,a i (e₁ x i)) (fun x=>∏ i,b i (e₂ x i)) F
  · positivity
  · positivity
  · positivity
  · exact hM
  · rw [basisNormalizedL2 e₁ a,Real.sq_sqrt ha]
  · rw [basisNormalizedL2 e₂ b,Real.sq_sqrt hb]
  · exact fun x _=>hf x

theorem primitiveFusedAbsoluteMass {ι : Type*} (S : Finset ι) (a b k : ι→ℂ)
    (L R δ : ℝ) (hL : 0≤L) (hR : 0≤R) (hδ : 0≤δ)
    (ha : ∑ x ∈ S, ‖a x‖^2 ≤ L^2) (hb : ∑ x ∈ S, ‖b x‖^2 ≤ R^2)
    (hk : ∀ x∈S, ‖k x‖≤δ) :
    ∑ x ∈ S, ‖a x*b x*k x‖ ≤ δ*L*R := by
  have hCS := Finset.sum_mul_sq_le_sq_mul_sq S (fun x => ‖a x‖) (fun x => ‖b x‖)
  have hprod : (∑ x ∈ S, ‖a x‖*‖b x‖)^2 ≤ (L*R)^2 := by
    calc
      _ ≤ (∑ x ∈ S, ‖a x‖^2)*(∑ x ∈ S, ‖b x‖^2) := hCS
      _ ≤ L^2*R^2 := mul_le_mul ha hb (sum_nonneg fun _ _ => sq_nonneg _) (sq_nonneg _)
      _ = _ := by ring
  have hpos : 0≤L*R := mul_nonneg hL hR
  have hsum : ∑ x ∈ S, ‖a x‖*‖b x‖ ≤ L*R := by nlinarith
  calc
    _ ≤ ∑ x ∈ S,δ*(‖a x‖*‖b x‖) := by
      apply sum_le_sum
      intro x hx
      simp only [norm_mul]
      nlinarith [mul_le_mul_of_nonneg_left (hk x hx) (mul_nonneg (norm_nonneg (a x)) (norm_nonneg (b x)))]
    _ = δ*(∑ x ∈ S, ‖a x‖*‖b x‖) := (mul_sum _ _ _).symm
    _ ≤ δ*(L*R) := mul_le_mul_of_nonneg_left hsum hδ
    _ = _ := by ring


theorem commonStarAllOrders {ι : Type*} (S : Finset ι) (w : ι→ℝ)
    (r : ℕ) (hr : 1≤r) (hS : S.Nonempty) (hw : ∀ i∈S,0≤w i) :
    (∑ i∈S,w i)^r/(S.card:ℝ)^(r-1) ≤ ∑ i∈S,w i^r := by
  have h := Real.rpow_sum_le_const_mul_sum_rpow_of_nonneg S (f := w)
    (show (1:ℝ)≤r by exact_mod_cast hr) hw
  have hs : ((r-1:ℕ):ℝ) = (r:ℝ)-1 := by simpa using (Nat.cast_sub hr : ((r-1:ℕ):ℝ) = (r:ℝ)-(1:ℕ))
  rw [← hs] at h
  simp only [Real.rpow_natCast] at h
  exact (div_le_iff₀ (pow_pos (by exact_mod_cast hS.card_pos) _)).2 (by simpa [mul_comm] using h)

theorem periodicNeg {α : Type*} (F : ℤ→α→α) (h0 : ∀ x,F 0 x=x)
    (hadd : ∀ a b x,F (a+b) x=F a (F b x)) (m : ℤ) (x : α)
    (hm : F m x=x) : F (-m) x=x := by
  calc
    _ = F (-m) (F m x) := by rw [hm]
    _ = F ((-m)+m) x := (hadd _ _ _).symm
    _ = _ := by simp [h0]

theorem periodicIntMultiple {α : Type*} (F : ℤ→α→α) (h0 : ∀ x,F 0 x=x)
    (hadd : ∀ a b x,F (a+b) x=F a (F b x)) (m : ℤ) (x : α)
    (hm : F m x=x) (q : ℤ) : F (m*q) x=x := by
  have hnat : ∀ n : ℕ,F (m*n) x=x := by
    intro n
    induction n with
    | zero => simp [h0]
    | succ n ih => rw [Nat.cast_succ,mul_add,mul_one,hadd,hm,ih]
  cases q with
  | ofNat n => exact hnat n
  | negSucc n =>
    have he : (Int.negSucc n : ℤ) = -((n:ℤ)+1) := by omega
    rw [he,mul_neg]
    exact periodicNeg F h0 hadd _ x (by simpa using hnat (n+1))

theorem periodicIntModulo {α : Type*} (F : ℤ→α→α) (h0 : ∀ x,F 0 x=x)
    (hadd : ∀ a b x,F (a+b) x=F a (F b x)) (m : ℤ) (x : α)
    (hm : F m x=x) (n : ℤ) : F n x=F (n%m) x := by
  calc
    _ = F (n%m+m*(n/m)) x := by rw [Int.emod_add_mul_ediv]
    _ = _ := by rw [hadd,periodicIntMultiple F h0 hadd m x hm]

theorem fixedLaurentCompression {α : Type*} [AddCommGroup α] (F : ℤ→α→α)
    (h0 : ∀ x,F 0 x=x) (hadd : ∀ a b x,F (a+b) x=F a (F b x))
    (m : ℤ) (x : α) (hm : F m x=x) {ι : Type*} (S : Finset ι)
    (t c : ι→ℤ) (a : ℤ) :
    ∑ i∈S,c i • F (t i+a) x = ∑ i∈S,c i • F ((t i+a)%m) x := by
  exact sum_congr rfl fun i _=>by rw [periodicIntModulo F h0 hadd m x hm]


theorem allDistinctIndicatorExpansion {E : Type*} [DecidableEq E] (S : Finset E)
    (equal : E→Bool) :
    (if ∀ i∈S,equal i=false then (1:ℂ) else 0) =
      ∑ t ∈ S.powerset, ∏ i ∈ t, (if equal i then (-1:ℂ) else 0) := by
  classical
  rw [← prod_one_add]
  by_cases h : ∀ i∈S,equal i=false
  · rw [if_pos h]
    have he : ∀ i∈S, (1:ℂ)+(if equal i then -1 else 0)=1 := by
      intro i hi
      simp [h i hi]
    rw [prod_congr rfl he,prod_const_one]
  · rw [if_neg h]
    push Not at h
    obtain ⟨i,hi,he⟩ := h
    have hh : equal i=true := by cases hc : equal i <;> simp_all
    symm
    exact prod_eq_zero hi (by simp [hh])

theorem positiveShiftDeterminantBound (lam : ℝ) (t : ℕ) (hlam : 1≤lam) :
    |(lam^t-1)*((lam⁻¹)^t-1)| ≤ lam^t := by
  have h0 : 0≤lam := by linarith
  have h1 : 1≤lam^t := one_le_pow₀ hlam
  have h2 : 0≤(lam⁻¹)^t := pow_nonneg (inv_nonneg.mpr h0) _
  have h3 : (lam⁻¹)^t≤1 := pow_le_one₀ (inv_nonneg.mpr h0) (inv_le_one_of_one_le₀ hlam)
  rw [abs_mul,abs_of_nonneg (sub_nonneg.mpr h1),abs_of_nonpos (sub_nonpos.mpr h3)]
  calc
    _ ≤ (lam^t-1)*1 := mul_le_mul_of_nonneg_left (by linarith) (sub_nonneg.mpr h1)
    _ ≤ _ := by linarith

#print axioms productSumExact
#print axioms basisSumExact
#print axioms basisNormalizedL2
#print axioms finiteTwoBasisRaw
#print axioms finitePairedNormalization
#print axioms commonStarNormalization
#print axioms indexInflation
#print axioms finiteFusedMass
#print axioms fusedPairSquaredNorm
#print axioms exactPatternInversion
#print axioms sparseEigenvalueUpper
#print axioms sparseStableEigenvalueUpper
#print axioms sparseDeterminantUpper
#print axioms periodicMultiple
#print axioms periodicModulo
#print axioms gcdFixedPoint
#print axioms fixedPolynomialCompression
#print axioms fusedFiberL2
#print axioms normalizedTwoBasis
#print axioms chargedAutomorphismNetwork
#print axioms primitiveFusedAbsoluteMass
#print axioms commonStarAllOrders
#print axioms periodicNeg
#print axioms periodicIntMultiple
#print axioms periodicIntModulo
#print axioms fixedLaurentCompression
#print axioms allDistinctIndicatorExpansion
#print axioms positiveShiftDeterminantBound

end Bgs.GraphFusionConstituents

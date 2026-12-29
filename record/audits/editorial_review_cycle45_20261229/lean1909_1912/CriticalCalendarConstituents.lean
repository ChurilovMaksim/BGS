import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.BigOperators.Ring.Finset

open Finset BigOperators
open scoped ComplexConjugate
/-! Exact constituents of TRACE1909–1912: critical cutoff scaling and
contradiction under analytic comparison inputs, finite common-dual shifted
covariance under actual orthogonality, decoder energy and test TV, finite
chronological/closed wire and contraction bounds, noncommutative twist
cancellation and arbitrary moving-calendar recursion. Native Egorov,
classical spanning, W6, conditional equidistribution and full BGS remain
outside this formalization. -/
namespace Bgs.CriticalCalendarConstituents

theorem criticalTailBound (u K eps L lam C tail : ℝ)
    (hu : 0<u) (heps : 0<eps) (hK : eps*u^2/2≤K)
    (hL : 0≤L) (hlam : 0≤lam) (hloss : L≤lam/u^2)
    (hC : 0≤C) (htail : tail≤C*(u^3/K)*Real.sqrt L) :
    tail≤(2*C/eps)*Real.sqrt lam := by
  have hKp : 0<K := lt_of_lt_of_le (by positivity) hK
  have hsqrt : Real.sqrt L≤Real.sqrt lam/u := by
    have hs : 0≤Real.sqrt lam/u := by positivity
    have he : (Real.sqrt lam/u)^2=lam/u^2 := by rw [div_pow,Real.sq_sqrt hlam]
    nlinarith [Real.sq_sqrt hL,Real.sqrt_nonneg L]
  have hfrac : u^3/K≤2*u/eps := by
    apply (div_le_iff₀ hKp).2
    have hh := mul_le_mul_of_nonneg_left hK (show 0≤2*u/eps by positivity)
    have he : (2*u/eps)*(eps*u^2/2)=u^3 := by field_simp
    simpa [he] using hh
  calc
    _ ≤ C*(u^3/K)*Real.sqrt L := htail
    _ ≤ C*(2*u/eps)*(Real.sqrt lam/u) := by
      exact mul_le_mul (mul_le_mul_of_nonneg_left hfrac hC) hsqrt (Real.sqrt_nonneg _) (by positivity)
    _ = _ := by field_simp


theorem cutoffLowNorm (c t F : ℝ) (hc : 0<c) (hc1 : c≤1) (ht0 : 0≤t)
    (ht : t≤c/64) (hF0 : 0≤F) (hF : F^2=1-t^2) :
    (1/2:ℝ)≤F ∧ F≤1 := by
  constructor <;> nlinarith

theorem criticalCutoffContradiction (c t F δ E L : ℝ)
    (hc : 0<c) (hc1 : c≤1) (ht0 : 0≤t) (ht : t≤c/64)
    (hF0 : 0≤F) (hF : F^2=1-t^2) (hE : 0≤E) (hEb : E≤c/8)
    (_hL : 0≤L) (hsmall : 2*Real.sqrt (2*L)≤c/16)
    (hupper : δ≤2*Real.sqrt (2*L)+2*t+E*F) (hlower : c*F≤δ) : False := by
  obtain ⟨hlo,hhi⟩ := cutoffLowNorm c t F hc hc1 ht0 ht hF0 hF
  nlinarith [mul_le_mul_of_nonneg_left hlo hc.le,mul_le_mul_of_nonneg_left hhi hE]

theorem criticalEgorovTerms (u K eps C : ℝ) (hu : 0<u) (_heps : 0≤eps)
    (hK0 : 0≤K) (hK : K≤eps*u^2) (hC : 0≤C) :
    C*(K^3/u^6+(K/u^3)^3+K/u^3) ≤ C*(eps^3+(eps/u)^3+eps/u) := by
  have h1 : K/u^2≤eps := (div_le_iff₀ (by positivity)).2 hK
  have h2 : K/u^3≤eps/u := by
    apply (div_le_iff₀ (by positivity)).2
    have he : eps/u*u^3=eps*u^2 := by field_simp
    rw [he]
    exact hK
  apply mul_le_mul_of_nonneg_left _ hC
  have h3 : K^3/u^6≤eps^3 := by
    have hh := pow_le_pow_left₀ (show 0≤K/u^2 by positivity) h1 3
    simpa [div_pow,← pow_mul] using hh
  have h4 := pow_le_pow_left₀ (show 0≤K/u^3 by positivity) h2 3
  linarith

theorem finiteContractionPowers {R : Type*} [NormedRing R] [NormOneClass R]
    (A : R) (g : ℝ) (hg : 0≤g) (ha : ‖A‖≤1) (h2 : ‖A^2‖≤g)
    (m : ℕ) : ‖A^m‖≤g^(m/2) := by
  have he : m=2*(m/2)+m%2 := by omega
  conv_lhs => rw [he,pow_add,pow_mul]
  calc
    _ ≤ ‖(A^2)^(m/2)‖*‖A^(m%2)‖ := norm_mul_le _ _
    _ ≤ g^(m/2)*1 := by
      apply mul_le_mul
      · exact (norm_pow_le _ _).trans (pow_le_pow_left₀ (norm_nonneg _) h2 _)
      · exact (norm_pow_le _ _).trans (by simpa using pow_le_pow_left₀ (norm_nonneg _) ha (m%2))
      · exact norm_nonneg _
      · positivity
    _ = _ := by simp

theorem eigenPowerComparison {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    (T : E→ₗᵢ[ℂ] E) (x y : E) (z : ℂ) (hz : ‖z‖=1)
    (hy : T y=z • y) :
    ‖T x-z • x‖≤2*‖x-y‖ := by
  have he : T x-z • x=T (x-y)+z • (y-x) := by
    rw [map_sub,hy,smul_sub]
    abel
  rw [he]
  calc
    _ ≤ ‖T (x-y)‖+‖z • (y-x)‖ := norm_add_le _ _
    _ = _ := by rw [T.norm_map,norm_smul,hz,one_mul,norm_sub_rev y x,two_mul]


theorem shiftedCovariance {G Ω : Type*} [DecidableEq G]
    (S : Finset G) (T : Finset Ω) (χ : Ω→G→ℂ) (f k : G→ℂ) (D : ℂ)
    (horth : ∀ x∈S,∀ y∈S,∑ a∈T,χ a x*conj (χ a y)=if x=y then D else 0) :
    (∑ a∈T,(∑ x∈S,f x*k x*χ a x)*conj (∑ y∈S,f y*χ a y)) =
      D*(∑ x∈S,(Complex.normSq (f x):ℂ)*k x) := by
  classical
  have hr : ∀ a, (∑ x∈S,f x*k x*χ a x)*conj (∑ y∈S,f y*χ a y) =
      ∑ x∈S,∑ y∈S,f x*k x*conj (f y)*(χ a x*conj (χ a y)) := by
    intro a
    rw [map_sum]
    simp only [map_mul]
    rw [sum_mul_sum]
    exact sum_congr rfl fun x _=>sum_congr rfl fun y _=>by ring
  simp_rw [hr]
  rw [sum_comm,mul_sum]
  apply sum_congr rfl
  intro x hx
  rw [sum_comm]
  simp_rw [← mul_sum]
  calc
    _ = ∑ y∈S, f x*k x*conj (f y)*(if x=y then D else 0) :=
      sum_congr rfl fun y hy=>by rw [horth x hx y hy]
    _ = _ := by
      have he : ∀ y∈S, f x*k x*conj (f y)*(if x=y then D else 0)=
          if x=y then D*((Complex.normSq (f x):ℂ)*k x) else 0 := by
        intro y _
        by_cases h : x=y
        · subst y
          rw [if_pos rfl,if_pos rfl,← Complex.mul_conj]
          ring
        · simp [h]
      rw [sum_congr rfl he,sum_ite_eq,if_pos hx]

theorem shiftedCovarianceNormalized {G Ω : Type*} [DecidableEq G]
    (S : Finset G) (T : Finset Ω) (χ : Ω→G→ℂ) (f k : G→ℂ) (hT : T.Nonempty)
    (horth : ∀ x∈S,∀ y∈S,
      ∑ a∈T,χ a x*conj (χ a y)=if x=y then (T.card:ℂ) else 0) :
    (∑ a∈T,(∑ x∈S,f x*k x*χ a x)*conj (∑ y∈S,f y*χ a y))/(T.card:ℂ) =
      ∑ x∈S,(Complex.normSq (f x):ℂ)*k x := by
  rw [shiftedCovariance S T χ f k _ horth]
  have hn : (T.card:ℂ)≠0 := by exact_mod_cast hT.card_ne_zero
  field_simp [hn]

theorem finiteDecoderMass {ι : Type*} [DecidableEq ι] (S : Finset ι) (a : ι→ℝ)
    (x₀ : ι) (h0 : x₀∈S) (hn : ∀ x∈S,0≤a x)
    (hmax : ∀ x∈S,a x≤a x₀) :
    2*(∑ x∈S.erase x₀,a x^2) ≤
      ∑ x∈S,∑ y∈S.erase x,a x*a y := by
  have hA : ∑ x∈S.erase x₀,a x^2≤∑ x∈S.erase x₀,a x₀*a x := by
    exact sum_le_sum fun x hx=>by
      have hh := mul_le_mul_of_nonneg_right (hmax x (mem_of_mem_erase hx)) (hn x (mem_of_mem_erase hx))
      nlinarith
  have hB : ∀ x∈S.erase x₀,a x₀*a x≤∑ y∈S.erase x,a x*a y := by
    intro x hx
    have hh : x₀∈S.erase x := mem_erase.mpr ⟨Ne.symm (mem_erase.mp hx).1,h0⟩
    rw [mul_comm]
    exact single_le_sum (f := fun y=>a x*a y)
      (fun y hy=>mul_nonneg (hn x (mem_of_mem_erase hx)) (hn y (mem_of_mem_erase hy))) hh
  have hC := sum_le_sum hB
  have hD := sum_erase_add (s:=S) (f:=fun x=>∑ y∈S.erase x,a x*a y) h0
  linarith

theorem finiteIntensityTestBound {ι : Type*} (S : Finset ι) (p q : ι→ℝ) (χ : ι→ℂ)
    (hχ : ∀ i∈S,‖χ i‖≤1) :
    ‖∑ i∈S,((p i-q i):ℂ)*χ i‖≤∑ i∈S,|p i-q i| := by
  calc
    _ ≤ ∑ i∈S,‖((p i-q i):ℂ)*χ i‖ := norm_sum_le _ _
    _ ≤ _ := sum_le_sum fun i hi=>by
      rw [norm_mul,← Complex.ofReal_sub,Complex.norm_real,Real.norm_eq_abs]
      exact (mul_le_mul_of_nonneg_left (hχ i hi) (abs_nonneg _)).trans_eq (mul_one _)


theorem movingCalendarEven (x : ℕ→ℝ) (g : ℝ) (hg : 0≤g)
    (h2 : ∀ n,x (n+2)≤g*x n) (m : ℕ) :
    x (2*m)≤g^m*x 0 := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Nat.mul_succ,pow_succ]
    calc
      _ ≤ g*x (2*m) := h2 _
      _ ≤ g*(g^m*x 0) := mul_le_mul_of_nonneg_left ih hg
      _ = _ := by ring

theorem movingCalendarBound (x : ℕ→ℝ) (g : ℝ) (hg : 0≤g)
    (h1 : ∀ n,x (n+1)≤x n) (h2 : ∀ n,x (n+2)≤g*x n) (m : ℕ) :
    x m≤g^(m/2)*x 0 := by
  have he : m=2*(m/2)+m%2 := by omega
  have hh := movingCalendarEven x g hg h2 (m/2)
  have hm : m%2=0 ∨ m%2=1 := by omega
  rcases hm with h|h
  · have he' : m=2*(m/2) := by omega
    rwa [← he'] at hh
  · have he' : m=2*(m/2)+1 := by omega
    have hc : x m≤x (2*(m/2)) := by simpa only [← he'] using h1 (2*(m/2))
    exact hc.trans hh

theorem arbitraryProjectionPairBudget (x : ℕ→ℝ) (g u : ℝ) (hg : 0≤g)
    (h1 : ∀ n,x (n+1)≤x n) (h2 : ∀ n,x (n+2)≤g*x n) (h0 : x 0≤u) (d : ℕ) :
    x (d-1)≤g^((d-1)/2)*u := by
  exact (movingCalendarBound x g hg h1 h2 (d-1)).trans (mul_le_mul_of_nonneg_left h0 (pow_nonneg hg _))

noncomputable def chronologicalSum {ι R : Type*} [Ring R] (S : Finset ι) :
    List (ι→R) → R
  | [] => 1
  | f::fs => ∑ i∈S, chronologicalSum S fs * f i

theorem chronologicalExpansion {ι R : Type*} [Ring R] (S : Finset ι)
    (fs : List (ι→R)) :
    chronologicalSum S fs = (fs.reverse.map fun f=>∑ i∈S,f i).prod := by
  induction fs with
  | nil => simp [chronologicalSum]
  | cons f fs ih =>
    simp only [chronologicalSum,List.reverse_cons,List.map_append,List.map_cons,List.map_nil,List.prod_append,List.prod_cons,List.prod_nil,mul_one]
    rw [← mul_sum,ih]

theorem twoClassMergedDistinct {α : Type*} [AddGroup α] (w v a : α)
    (h : v=w+a) (ha : a≠0) : v≠w := by
  intro he
  apply ha
  rw [he] at h
  exact add_left_cancel (show w+a=w+0 by simpa using h.symm)

theorem partitionBoundTransfer {ι : Type*} (S : Finset ι) (μ T : ι→ℂ)
    (C B : ℝ) (_hC : 0≤C) (hB : 0≤B)
    (hμ : ∑ i∈S,‖μ i‖≤C) (hT : ∀ i∈S,‖T i‖≤B) :
    ‖∑ i∈S,μ i*T i‖≤C*B := by
  calc
    _ ≤ ∑ i∈S,‖μ i*T i‖ := norm_sum_le _ _
    _ ≤ ∑ i∈S,‖μ i‖*B := sum_le_sum fun i hi=>by rw [norm_mul]; exact mul_le_mul_of_nonneg_left (hT i hi) (norm_nonneg _)
    _ = (∑ i∈S,‖μ i‖)*B := (sum_mul _ _ _).symm
    _ ≤ _ := mul_le_mul_of_nonneg_right hμ hB


theorem twistedRatioErrorIdentity {R : Type*} [Ring R]
    (X B Ei t ti : R) (ht : t*ti=1) (hcomm : Commute t B) :
    X*(B*Ei)-(B*Ei)*X=(X*B-t*B*X)*Ei+t*B*(X*Ei-ti*Ei*X) := by
  have he : t*B*ti=B := by rw [hcomm.eq,mul_assoc,ht,mul_one]
  calc
    _ = X*B*Ei-(t*B*ti)*Ei*X := by rw [he]; simp [mul_assoc]
    _ = _ := by noncomm_ring

theorem twistedInverseErrorIdentity {R : Type*} [Ring R]
    (X E Ei t ti : R) (ht : ti*t=1) (hcomm : Commute ti Ei)
    (hE : E*Ei=1) (hEi : Ei*E=1) :
    X*Ei-ti*Ei*X=-(ti*Ei)*(X*E-t*E*X)*Ei := by
  have he : ti*Ei*t=Ei := by rw [hcomm.eq,mul_assoc,ht,mul_one]
  symm
  calc
    _ = -(ti*Ei)*X*(E*Ei)+(ti*Ei*t)*E*X*Ei := by noncomm_ring
    _ = _ := by rw [hE,he,hEi]; simp; abel

theorem twistedRatioErrorBound {R : Type*} [NormedRing R]
    (X B Ei t ti : R) (e : ℝ) (he : 0≤e)
    (ht : t*ti=1) (hcomm : Commute t B)
    (htnorm : ‖t‖≤1) (hB : ‖B‖≤1) (hEi : ‖Ei‖≤2)
    (hnum : ‖X*B-t*B*X‖≤e) (hinv : ‖X*Ei-ti*Ei*X‖≤4*e) :
    ‖X*(B*Ei)-(B*Ei)*X‖≤6*e := by
  rw [twistedRatioErrorIdentity X B Ei t ti ht hcomm]
  have htB : ‖t*B‖≤1 := by
    calc
      _ ≤ ‖t‖*‖B‖ := norm_mul_le _ _
      _ ≤ (1:ℝ)*1 := mul_le_mul htnorm hB (norm_nonneg B) (by norm_num)
      _ = _ := by norm_num
  calc
    _ ≤ ‖(X*B-t*B*X)*Ei‖+‖t*B*(X*Ei-ti*Ei*X)‖ := norm_add_le _ _
    _ ≤ e*2+1*(4*e) := by
      apply add_le_add
      · exact (norm_mul_le _ _).trans (mul_le_mul hnum hEi (norm_nonneg _) he)
      · exact (norm_mul_le _ _).trans (mul_le_mul htB hinv (norm_nonneg _) (by norm_num))
    _ = _ := by ring


noncomputable def wirePath {ι : Type*} [Fintype ι] [DecidableEq ι]
    (fs : List (Matrix ι ι ℂ)) (a b : ι) : ℂ :=
  match fs with
  | [] => if a=b then 1 else 0
  | f::rest => ∑ j, f a j*wirePath rest j b

theorem wirePathProduct {ι : Type*} [Fintype ι] [DecidableEq ι]
    (fs : List (Matrix ι ι ℂ)) (a b : ι) :
    wirePath fs a b=fs.prod a b := by
  induction fs generalizing a with
  | nil => simp [wirePath,Matrix.one_apply]
  | cons f fs ih =>
    simp only [wirePath,List.prod_cons,Matrix.mul_apply,ih]

theorem closedWireTrace {ι : Type*} [Fintype ι] [DecidableEq ι]
    (fs : List (Matrix ι ι ℂ)) :
    (∑ i,wirePath fs i i)=Matrix.trace fs.prod := by
  simp [Matrix.trace,wirePathProduct]

theorem finiteWireNormBudget {R : Type*} [NormedRing R] [NormOneClass R]
    (fs : List R) (q : R→ℝ) (hq : ∀ x∈fs,0≤q x)
    (h : ∀ x∈fs,‖x‖≤q x) :
    ‖fs.prod‖≤(fs.map q).prod := by
  induction fs with
  | nil => simp
  | cons a fs ih =>
    simp only [List.prod_cons,List.map_cons]
    have hqa := hq a (by simp)
    have hsub : ∀ x∈fs,0≤q x := fun x hx=>hq x (by simp [hx])
    have hrest : ∀ x∈fs,‖x‖≤q x := fun x hx=>h x (by simp [hx])
    exact (norm_mul_le _ _).trans (mul_le_mul (h a (by simp)) (ih hsub hrest) (norm_nonneg _) hqa)

theorem coarseningExponentialBudget (D c r b e T : ℝ)
    (hD : 0≤D) (hc : 0≤c) (_hr : 0≤r) (_hb : 0≤b) (_he : 0≤e)
    (hcover : r≤2*(b+e))
    (hpair : T≤D*Real.exp (-c*b))
    (hmiddle : T≤D*Real.exp (-c*e)) :
    T≤D*Real.exp (-c*r/4) := by
  by_cases h : r≤4*b
  · exact hpair.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (by nlinarith [mul_nonneg hc (show 0≤4*b-r by linarith)])) hD)
  · have hh : r≤4*e := by linarith
    exact hmiddle.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (by nlinarith [mul_nonneg hc (show 0≤4*e-r by linarith)])) hD)


theorem pairGapExponential {R : Type*} [NormedRing R] [NormOneClass R]
    (A : R) (δ : ℝ) (_hδ : 0≤δ) (hδ1 : δ≤1) (ha : ‖A‖≤1)
    (h2 : ‖A^2‖≤1-δ) (m : ℕ) :
    ‖A^m‖≤Real.exp (-δ*(m/2:ℕ)) := by
  have hg : 0≤1-δ := sub_nonneg.mpr hδ1
  have he := Real.add_one_le_exp (-δ)
  have he' : 1-δ≤Real.exp (-δ) := by linarith
  have h := finiteContractionPowers A (1-δ) hg ha h2 m
  calc
    _ ≤ (Real.exp (-δ))^(m/2) := h.trans (pow_le_pow_left₀ hg he' _)
    _ = _ := by rw [← Real.exp_nat_mul]; congr 1; ring

theorem movingCalendarExponential (x : ℕ→ℝ) (δ u : ℝ)
    (_hδ : 0≤δ) (hδ1 : δ≤1) (hu : 0≤u)
    (h1 : ∀ n,x (n+1)≤x n) (h2 : ∀ n,x (n+2)≤(1-δ)*x n) (h0 : x 0≤u) (d : ℕ) :
    x (d-1)≤Real.exp (-δ*((d-1)/2:ℕ))*u := by
  have hg : 0≤1-δ := sub_nonneg.mpr hδ1
  have he := Real.add_one_le_exp (-δ)
  have he' : 1-δ≤Real.exp (-δ) := by linarith
  have h := arbitraryProjectionPairBudget x (1-δ) u hg h1 h2 h0 d
  calc
    _ ≤ (Real.exp (-δ))^((d-1)/2)*u :=
      h.trans (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hg he' _) hu)
    _ = _ := by rw [← Real.exp_nat_mul]; congr 2; ring

#print axioms criticalTailBound
#print axioms cutoffLowNorm
#print axioms criticalCutoffContradiction
#print axioms criticalEgorovTerms
#print axioms finiteContractionPowers
#print axioms eigenPowerComparison
#print axioms shiftedCovariance
#print axioms shiftedCovarianceNormalized
#print axioms finiteDecoderMass
#print axioms finiteIntensityTestBound
#print axioms movingCalendarEven
#print axioms movingCalendarBound
#print axioms arbitraryProjectionPairBudget
#print axioms chronologicalExpansion
#print axioms twoClassMergedDistinct
#print axioms partitionBoundTransfer
#print axioms twistedRatioErrorIdentity
#print axioms twistedInverseErrorIdentity
#print axioms twistedRatioErrorBound
#print axioms wirePathProduct
#print axioms closedWireTrace
#print axioms finiteWireNormBudget
#print axioms coarseningExponentialBudget
#print axioms pairGapExponential
#print axioms movingCalendarExponential

end Bgs.CriticalCalendarConstituents

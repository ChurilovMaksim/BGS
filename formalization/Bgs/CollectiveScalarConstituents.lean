import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.GroupTheory.Index
import Mathlib.Algebra.BigOperators.Ring.Finset

open Finset BigOperators
/-! Finite exact constituents of TRACE1917–1920. Collective chord and
weighted-span bounds, complex entrywise-square perturbation and finite Schur
bound, exact collective charge/one-shore selection, genuine block-diagonal
scalar restoration with the admitted zero record, finite conditional affine
preimage/product/phase transport bounds. No native quantum/classical
asymptotic gap or full BGS closure asserted. -/
namespace Bgs.CollectiveScalarConstituents

theorem collectiveChargeLinear {ι : Type*} (S : Finset ι) (l c h : ι→ℤ) :
    ∑ i∈S,l i*(c i+h i) = (∑ i∈S,l i*c i)+(∑ i∈S,l i*h i) := by
  simp [mul_add,sum_add_distrib]

theorem initialLaterAnchor {ι : Type*} (S : Finset ι) (l n : ι→ℤ) (w : ℤ) :
    ∑ i∈S,l i*(n i*w) = w*(∑ i∈S,l i*n i) := by
  rw [mul_sum]
  exact sum_congr rfl fun i _=>by ring

theorem singleShoreStripe {ι : Type*} [DecidableEq ι] (S : Finset ι)
    (l n : ι→ℤ) (i : ι) (hi : i∈S) (w h : ℤ) :
    ∑ j∈S,l j*(n j*w+if j=i then h else 0) =
      w*(∑ j∈S,l j*n j)+l i*h := by
  simp only [mul_add,sum_add_distrib]
  rw [initialLaterAnchor S l n w]
  congr 1
  simp_rw [mul_ite,mul_zero]
  simp [sum_ite_eq',hi]

theorem integerNoAlias (a b B N : ℤ) (hN : 2*B<N) (ha : -B≤a ∧ a≤B)
    (hb : -B≤b ∧ b≤B) (h : a%N=b%N) : a=b := by
  have he : (a+B)%N=(b+B)%N := by
    calc
      _ = (a%N+B%N)%N := Int.add_emod _ _ _
      _ = (b%N+B%N)%N := by rw [h]
      _ = _ := (Int.add_emod _ _ _).symm
  rw [Int.emod_eq_of_lt (by omega) (by omega),Int.emod_eq_of_lt (by omega) (by omega)] at he
  omega

theorem separatedMagnitude (a b u v : ℤ) (hA : 0 < |u|) (hB : |v|≤233)
    (hs : 233 * |b| < |a|) : a*u≠b*v := by
  intro h
  have hh : |a| * |u| = |b| * |v| := by simpa [abs_mul] using congrArg (fun x:ℤ=> |x|) h
  have hu : 1 ≤ |u| := by omega
  have h1 := mul_le_mul_of_nonneg_left hu (abs_nonneg a)
  have h2 := mul_le_mul_of_nonneg_left hB (abs_nonneg b)
  nlinarith

theorem geometricWeightSeparation (i j : ℕ) (u v : ℤ)
    (hij : i<j) (hu : |u|≤233) (hv : 0 < |v|) :
    (257:ℤ)^j*v≠(257:ℤ)^i*u := by
  apply separatedMagnitude _ _ _ _ hv hu
  rw [abs_of_nonneg (pow_nonneg (by norm_num) _),abs_of_nonneg (pow_nonneg (by norm_num) _)]
  have he : (257:ℤ)^i*257≤(257:ℤ)^j := by
    rw [← pow_succ]
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  have hp : 0<(257:ℤ)^i := by positivity
  nlinarith

noncomputable def scalarBlock {ι : Type*} (s : ℂ) (B : Matrix ι ι ℂ) :
    Matrix (Unit⊕ι) (Unit⊕ι) ℂ := Matrix.fromBlocks (fun _ _=>s) 0 0 B

theorem scalarBlockMultiply {ι : Type*} [Fintype ι] (s t : ℂ)
    (A B : Matrix ι ι ℂ) :
    scalarBlock s A * scalarBlock t B=scalarBlock (s*t) (A*B) := by
  ext i j
  cases i <;> cases j <;> simp [scalarBlock,Matrix.fromBlocks,Matrix.mul_apply,Fintype.sum_sum_type,Matrix.of_apply]

theorem scalarBlockTrace {ι : Type*} [Fintype ι] (s : ℂ) (A : Matrix ι ι ℂ) :
    Matrix.trace (scalarBlock s A)=s+Matrix.trace A := by
  simp [scalarBlock,Matrix.fromBlocks,Matrix.of_apply,Matrix.trace,Fintype.sum_sum_type]

theorem scalarBlockOne {ι : Type*} [DecidableEq ι] :
    scalarBlock 1 (1 : Matrix ι ι ℂ) = 1 := by
  ext i j
  cases i <;> cases j <;> simp [scalarBlock,Matrix.fromBlocks,Matrix.of_apply,Matrix.one_apply]

theorem scalarBlockWord {ι : Type*} [Fintype ι] [DecidableEq ι]
    (xs : List (ℂ×Matrix ι ι ℂ)) :
    (xs.map fun z=>scalarBlock z.1 z.2).prod =
      scalarBlock (xs.map Prod.fst).prod (xs.map Prod.snd).prod := by
  induction xs with
  | nil => simp [scalarBlockOne]
  | cons a xs ih => simp [ih,scalarBlockMultiply]

theorem scalarRestoredCyclicTrace {ι : Type*} [Fintype ι] [DecidableEq ι]
    (xs : List (ℂ×Matrix ι ι ℂ)) :
    Matrix.trace ((xs.map fun z=>scalarBlock z.1 z.2).prod) =
      (xs.map Prod.fst).prod+Matrix.trace (xs.map Prod.snd).prod := by
  rw [scalarBlockWord,scalarBlockTrace]

theorem scalarScoreRestoration {Ω : Type*} [DecidableEq Ω] (S : Finset Ω)
    (z : Ω) (full centered : Ω→ℂ)
    (h : ∀ x∈S,full x=centered x+(if x=z then 1 else 0)) :
    ∑ x∈S,full x=(∑ x∈S,centered x)+(if z∈S then 1 else 0) := by
  rw [sum_congr rfl h,sum_add_distrib,sum_ite_eq']

theorem allScalarExcluded {Ω ι : Type*} (S : Finset (ι→Ω)) (z : Ω)
    (i j : ι) (hne : i≠j) (h : ∀ w∈S, Function.Injective w) :
    (fun _ : ι=>z)∉S := by
  intro hz
  exact hne (h _ hz rfl)


theorem collectiveChordTriangle (u v : ℂ) (hu : ‖u‖=1) (hv : ‖v‖=1) :
    ‖u*v-1‖≤‖u-1‖+‖v-1‖ ∧
    ‖u-1‖≤‖u*v-1‖+‖v-1‖ ∧ ‖v-1‖≤‖u*v-1‖+‖u-1‖ := by
  constructor
  · rw [show u*v-1=u*(v-1)+(u-1) by ring]
    calc
      _ ≤ ‖u*(v-1)‖+‖u-1‖ := norm_add_le _ _
      _ = _ := by rw [norm_mul,hu,one_mul,add_comm]
  constructor
  · rw [show u-1=(u*v-1)-u*(v-1) by ring]
    calc
      _ ≤ ‖u*v-1‖+‖u*(v-1)‖ := norm_sub_le _ _
      _ = _ := by rw [norm_mul,hu,one_mul]
  · rw [show v-1=(u*v-1)-v*(u-1) by ring]
    calc
      _ ≤ ‖u*v-1‖+‖v*(u-1)‖ := norm_sub_le _ _
      _ = _ := by rw [norm_mul,hv,one_mul]

theorem twoCollectiveChords (u v : ℂ) (hu : ‖u‖=1) (hv : ‖v‖=1)
    (δ : ℝ) (h : δ≤max ‖u-1‖ ‖v-1‖) :
    (δ/2≤‖u-1‖ ∧ δ/2≤‖v-1‖) ∨
    (δ/2≤‖u-1‖ ∧ δ/2≤‖u*v-1‖) ∨
    (δ/2≤‖v-1‖ ∧ δ/2≤‖u*v-1‖) := by
  obtain ⟨h0,h1,h2⟩:=collectiveChordTriangle u v hu hv
  rw [le_max_iff] at h
  rcases h with h|h
  · by_cases hv' : δ/2≤‖v-1‖
    · exact Or.inl ⟨by linarith [norm_nonneg (u-1)],hv'⟩
    · exact Or.inr (Or.inl ⟨by linarith [norm_nonneg (u-1)],by linarith⟩)
  · by_cases hu' : δ/2≤‖u-1‖
    · exact Or.inl ⟨hu',by linarith [norm_nonneg (v-1)]⟩
    · exact Or.inr (Or.inr ⟨by linarith [norm_nonneg (v-1)],by linarith⟩)

theorem weightedSpanAbsorb (common relative E ε : ℝ)
    (hc : 0≤common) (hr : 0≤relative) (he : 0≤E) (_hε : 0≤ε) (hep : ε≤1/10^20)
    (h1 : common≤10*E+100*ε*(common+relative))
    (h2 : relative≤2000*(E+common+10*ε*(common+relative))) :
    common+relative≤10^6*E := by
  have hsum : 0≤common+relative := by positivity
  have hsmall := mul_le_mul_of_nonneg_right hep hsum
  nlinarith

theorem finiteAverageNearSurvivor {ι : Type*} (S : Finset ι) (F : ι→ℂ)
    (D e : ℝ) (hD : 0<D) (he : 0≤e)
    (hc : (S.card:ℝ)≤D) (hF : ∀ i∈S,‖F i‖≤e) :
    ‖(∑ i∈S,F i)/(D:ℂ)‖≤e := by
  rw [norm_div,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hD]
  apply (div_le_iff₀ hD).2
  calc
    _ ≤ ∑ i∈S,‖F i‖ := norm_sum_le _ _
    _ ≤ ∑ _i∈S,e := sum_le_sum hF
    _ = (S.card:ℝ)*e := by simp [nsmul_eq_mul]
    _ ≤ _ := by nlinarith [mul_le_mul_of_nonneg_right hc he]

theorem squareEntryL1 {ι : Type*} (S : Finset ι) (a b : ι→ℂ)
    (E : ℝ) (hE : 0≤E)
    (ha : ∑ i∈S,‖a i‖^2≤1) (hb : ∑ i∈S,‖b i‖^2≤1)
    (hd : ∑ i∈S,‖a i-b i‖^2≤E^2) :
    ∑ i∈S,‖(a i)^2-(b i)^2‖≤2*E := by
  have hsum : ∑ i∈S,‖a i+b i‖^2≤4 := by
    have h : ∑ i∈S,‖a i+b i‖^2≤∑ i∈S,(2*‖a i‖^2+2*‖b i‖^2) := by
      apply sum_le_sum
      intro i hi
      nlinarith [norm_add_le (a i) (b i),norm_nonneg (a i+b i),norm_nonneg (a i),norm_nonneg (b i),sq_nonneg (‖a i‖-‖b i‖)]
    rw [sum_add_distrib,← mul_sum,← mul_sum] at h
    linarith
  have he : (∑ i∈S,‖a i-b i‖*‖a i+b i‖)^2≤(2*E)^2 := by
    calc
      _ ≤ (∑ i∈S,‖a i-b i‖^2)*(∑ i∈S,‖a i+b i‖^2) := Finset.sum_mul_sq_le_sq_mul_sq _ _ _
      _ ≤ E^2*4 := mul_le_mul hd hsum (sum_nonneg fun _ _=>sq_nonneg _) (sq_nonneg _)
      _ = _ := by ring
  have hc : ∑ i∈S,‖a i-b i‖*‖a i+b i‖≤2*E := by nlinarith
  simpa only [← norm_mul,show ∀ x y:ℂ,(x-y)*(x+y)=x^2-y^2 by intro x y; ring] using hc

theorem complexSquareStochasticDominates {ι : Type*} (S : Finset ι)
    (u x : ι→ℂ) :
    ‖∑ i∈S,(u i)^2*x i‖≤∑ i∈S,Complex.normSq (u i)*‖x i‖ := by
  calc
    _ ≤ ∑ i∈S,‖(u i)^2*x i‖ := norm_sum_le _ _
    _ = _ := by simp only [norm_mul,norm_pow,Complex.normSq_eq_norm_sq]


theorem affineOutsidePreimage {G H : Type*} [AddCommGroup G] [AddCommGroup H]
    (f : G→+H) (B : AddSubgroup H) (eta : H) (x x0 : G)
    (h0 : eta-f x0∈B) :
    eta-f x∈B ↔ x-x0∈B.comap f := by
  change eta-f x∈B ↔ f (x-x0)∈B
  rw [map_sub]
  constructor
  · intro h
    have hh := B.sub_mem h0 h
    convert hh using 1; abel
  · intro h
    have hh := B.sub_mem h0 h
    convert hh using 1; abel

theorem originalOutsideUnderQuotient {G : Type*} [AddCommGroup G]
    (Bad Other : AddSubgroup G) (x : G) :
    x∈Bad⊔Other ↔ ∃ b∈Bad,∃ y∈Other,x=b+y := by
  simp [AddSubgroup.mem_sup,eq_comm]

theorem finiteAffineProductBound {ι G : Type*} [Fintype ι] [DecidableEq ι] [Fintype G]
    (S : Finset (ι→G)) (T : ι→Finset G) (f : ι→G→ℂ)
    (hmap : ∀ x∈S,∀ i,x i∈T i) :
    ‖∑ x∈S,∏ i,f i (x i)‖≤∏ i,∑ y∈T i,‖f i y‖ := by
  classical
  have hs : S⊆Fintype.piFinset T := fun x hx=>Fintype.mem_piFinset.mpr (hmap x hx)
  calc
    _ ≤ ∑ x∈S,‖∏ i,f i (x i)‖ := norm_sum_le _ _
    _ ≤ ∑ x∈Fintype.piFinset T,‖∏ i,f i (x i)‖ :=
      sum_le_sum_of_subset_of_nonneg hs (fun x hx _=>norm_nonneg _)
    _ = _ := by
      simp_rw [norm_prod]
      exact (Finset.prod_univ_sum T (fun i y=>‖f i y‖)).symm

theorem conditionalTowerBound {ι : Type*} (S : Finset ι) (w : ι→ℝ) (G err : ι→ℂ)
    (e : ℝ) (hw : ∀ i∈S,0≤w i) (he : ∀ i∈S,‖err i‖≤e) :
    ‖∑ i∈S,(w i:ℂ)*G i*err i‖≤e*(∑ i∈S,w i*‖G i‖) := by
  calc
    _ ≤ ∑ i∈S,‖(w i:ℂ)*G i*err i‖ := norm_sum_le _ _
    _ ≤ ∑ i∈S,e*(w i*‖G i‖) := by
      apply sum_le_sum
      intro i hi
      rw [norm_mul,norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (hw i hi)]
      nlinarith [mul_le_mul_of_nonneg_left (he i hi) (mul_nonneg (hw i hi) (norm_nonneg (G i)))]
    _ = _ := (mul_sum _ _ _).symm

theorem phaseTransportPoint (s u z v : ℂ)
    (_hz : ‖z‖=1) (hv : ‖v‖=1)
    (hs : s=(‖s‖:ℂ)*z) (hu : u=(‖u‖:ℂ)*v) :
    ‖s‖*‖z-v‖≤2*‖s-u‖ := by
  have he : (‖s‖:ℂ)*(z-v)=(s-u)+((‖u‖:ℂ)-(‖s‖:ℂ))*v := by
    calc
      _ = (‖s‖:ℂ)*z-(‖u‖:ℂ)*v+((‖u‖:ℂ)-(‖s‖:ℂ))*v := by ring
      _ = _ := by rw [← hs,← hu]
  have hh := norm_add_le (s-u) (((‖u‖:ℂ)-(‖s‖:ℂ))*v)
  rw [← he,norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (norm_nonneg s)] at hh
  rw [norm_mul,← Complex.ofReal_sub,Complex.norm_real,Real.norm_eq_abs,hv,mul_one] at hh
  have hn := abs_norm_sub_norm_le u s
  rw [norm_sub_rev u s] at hn
  linarith

theorem phaseTransportL2 {ι : Type*} (S : Finset ι) (s u z v : ι→ℂ)
    (E : ℝ) (hE : 0≤E)
    (hz : ∀ i∈S,‖z i‖=1) (hv : ∀ i∈S,‖v i‖=1)
    (hs : ∀ i∈S,s i=(‖s i‖:ℂ)*z i) (hu : ∀ i∈S,u i=(‖u i‖:ℂ)*v i)
    (hn : ∑ i∈S,‖s i‖^2≤1) (herr : ∑ i∈S,‖s i-u i‖^2≤E^2) :
    ∑ i∈S,‖s i‖^2*‖z i-v i‖≤2*E := by
  have hc := Finset.sum_mul_sq_le_sq_mul_sq S (fun i=>‖s i‖) (fun i=>‖s i-u i‖)
  have hsq : (∑ i∈S,‖s i‖*‖s i-u i‖)^2≤E^2 :=
    hc.trans (by simpa using mul_le_mul hn herr (sum_nonneg fun _ _=>sq_nonneg _) (by norm_num : (0:ℝ)≤1))
  have hbound : ∑ i∈S,‖s i‖*‖s i-u i‖≤E := by nlinarith
  calc
    _ ≤ ∑ i∈S,2*(‖s i‖*‖s i-u i‖) := by
      apply sum_le_sum
      intro i hi
      have hp := phaseTransportPoint (s i) (u i) (z i) (v i) (hz i hi) (hv i hi) (hs i hi) (hu i hi)
      nlinarith [mul_le_mul_of_nonneg_left hp (norm_nonneg (s i))]
    _ = 2*(∑ i∈S,‖s i‖*‖s i-u i‖) := (mul_sum _ _ _).symm
    _ ≤ _ := by linarith

theorem productBoundedTelescoping (xs : List (ℝ×ℝ))
    (h : ∀ p∈xs,0≤p.1 ∧ p.1≤1 ∧ 0≤p.2 ∧ p.2≤1) :
    |(xs.map Prod.fst).prod-(xs.map Prod.snd).prod|≤(xs.map fun p=>|p.1-p.2|).sum := by
  induction xs with
  | nil => simp
  | cons p xs ih =>
    have hp := h p (by simp)
    have ht : ∀ p∈xs,0≤p.1 ∧ p.1≤1 ∧ 0≤p.2 ∧ p.2≤1 := fun p hp=>h p (by simp [hp])
    have hi := ih ht
    have ha : 0≤(xs.map Prod.fst).prod := List.prod_nonneg (by intro a ha; obtain ⟨p,hp,he⟩:=List.mem_map.mp ha; subst a; exact (ht p hp).1)
    have hprod : ∀ ys : List ℝ, (∀ a∈ys,0≤a ∧ a≤1) → ys.prod≤1 := by
      intro ys hys
      induction ys with
      | nil => simp
      | cons a ys ih =>
        have hhead:=hys a (by simp)
        have htail : ∀ x∈ys,0≤x ∧ x≤1 := fun x hx=>hys x (by simp [hx])
        simp only [List.prod_cons]
        exact (mul_le_mul hhead.2 (ih htail) (List.prod_nonneg fun x hx=>(htail x hx).1) (by norm_num)).trans_eq (by norm_num)
    have ha1 : (xs.map Prod.fst).prod≤1 := hprod _ (by
      intro a ha; obtain ⟨p,hp,he⟩:=List.mem_map.mp ha; subst a; exact ⟨(ht p hp).1,(ht p hp).2.1⟩)
    simp only [List.map_cons,List.prod_cons,List.sum_cons]
    rw [show p.1*(xs.map Prod.fst).prod-p.2*(xs.map Prod.snd).prod=
      (p.1-p.2)*(xs.map Prod.fst).prod+p.2*((xs.map Prod.fst).prod-(xs.map Prod.snd).prod) by ring]
    calc
      _ ≤ |(p.1-p.2)*(xs.map Prod.fst).prod|+|p.2*((xs.map Prod.fst).prod-(xs.map Prod.snd).prod)| := abs_add_le _ _
      _ ≤ _ := by
        simp only [abs_mul,abs_of_nonneg ha,abs_of_nonneg hp.2.2.1]
        have h1 := mul_le_mul_of_nonneg_left ha1 (abs_nonneg (p.1-p.2))
        have h2 := mul_le_mul hp.2.2.2 hi (abs_nonneg _) (by norm_num : (0:ℝ)≤1)
        linarith


theorem schurSquareBound {ι κ : Type*} (S : Finset ι) (T : Finset κ)
    (K : ι→κ→ℝ) (x : κ→ℝ) (R C : ℝ)
    (hR : 0≤R) (_hC : 0≤C)
    (hK : ∀ i∈S,∀ j∈T,0≤K i j)
    (hrow : ∀ i∈S,∑ j∈T,K i j≤R)
    (hcol : ∀ j∈T,∑ i∈S,K i j≤C) :
    ∑ i∈S,(∑ j∈T,K i j*x j)^2≤R*C*(∑ j∈T,x j^2) := by
  have hr : ∀ i∈S,(∑ j∈T,K i j*x j)^2≤R*(∑ j∈T,K i j*x j^2) := by
    intro i hi
    have hc := Finset.sum_mul_sq_le_sq_mul_sq T (fun j=>Real.sqrt (K i j)) (fun j=>Real.sqrt (K i j)*x j)
    have h1 : (∑ j∈T,Real.sqrt (K i j)*(Real.sqrt (K i j)*x j))=∑ j∈T,K i j*x j := by
      exact sum_congr rfl fun j hj=>by rw [← mul_assoc,← sq,Real.sq_sqrt (hK i hi j hj)]
    have h2 : (∑ j∈T,Real.sqrt (K i j)^2)=∑ j∈T,K i j :=
      sum_congr rfl fun j hj=>Real.sq_sqrt (hK i hi j hj)
    have h3 : (∑ j∈T,(Real.sqrt (K i j)*x j)^2)=∑ j∈T,K i j*x j^2 :=
      sum_congr rfl fun j hj=>by rw [mul_pow,Real.sq_sqrt (hK i hi j hj)]
    rw [h1,h2,h3] at hc
    exact hc.trans (mul_le_mul_of_nonneg_right (hrow i hi) (sum_nonneg fun j hj=>mul_nonneg (hK i hi j hj) (sq_nonneg _)))
  calc
    _ ≤ ∑ i∈S,R*(∑ j∈T,K i j*x j^2) := sum_le_sum hr
    _ = R*(∑ j∈T,(∑ i∈S,K i j)*x j^2) := by
      rw [← mul_sum,sum_comm]
      simp_rw [sum_mul]
    _ ≤ R*(∑ j∈T,C*x j^2) := mul_le_mul_of_nonneg_left
      (sum_le_sum fun j hj=>mul_le_mul_of_nonneg_right (hcol j hj) (sq_nonneg _)) hR
    _ = _ := by rw [← mul_sum,mul_assoc]

theorem coarseLossFromTwoTails (a b e : ℝ) (ha : 0≤a ∧ a≤e)
    (hb : 0≤b ∧ b≤2*e) (_he : 0≤e) :
    a^2+b^2≤5*e^2 := by
  nlinarith [mul_nonneg (show 0≤e-a by linarith [ha.2]) (show 0≤e+a by linarith [ha.1]),
    mul_nonneg (show 0≤2*e-b by linarith [hb.2]) (show 0≤2*e+b by linarith [hb.1])]

theorem cyclicColorConstant (c : ℕ→Bool) (r : ℕ)
    (h : ∀ i<r,c (i+1)=c i) (j : ℕ) (hj : j≤r) :
    c j=c 0 := by
  induction j with
  | zero => rfl
  | succ j ih =>
    exact (h j (by omega)).trans (ih (by omega))


theorem allDistinctScoreNoScalar {Ω ι : Type*} [DecidableEq (ι→Ω)]
    (S : Finset (ι→Ω)) (z : Ω) (i j : ι) (hne : i≠j)
    (hdist : ∀ w∈S,Function.Injective w) (full centered : (ι→Ω)→ℂ)
    (h : ∀ w∈S,full w=centered w+(if w=(fun _=>z) then 1 else 0)) :
    ∑ w∈S,full w=∑ w∈S,centered w := by
  rw [scalarScoreRestoration S (fun _=>z) full centered h,if_neg (allScalarExcluded S z i j hne hdist),add_zero]

#print axioms collectiveChargeLinear
#print axioms initialLaterAnchor
#print axioms singleShoreStripe
#print axioms integerNoAlias
#print axioms separatedMagnitude
#print axioms geometricWeightSeparation
#print axioms scalarBlockMultiply
#print axioms scalarBlockTrace
#print axioms scalarBlockOne
#print axioms scalarBlockWord
#print axioms scalarRestoredCyclicTrace
#print axioms scalarScoreRestoration
#print axioms allScalarExcluded
#print axioms collectiveChordTriangle
#print axioms twoCollectiveChords
#print axioms weightedSpanAbsorb
#print axioms finiteAverageNearSurvivor
#print axioms squareEntryL1
#print axioms complexSquareStochasticDominates
#print axioms affineOutsidePreimage
#print axioms originalOutsideUnderQuotient
#print axioms finiteAffineProductBound
#print axioms conditionalTowerBound
#print axioms phaseTransportPoint
#print axioms phaseTransportL2
#print axioms productBoundedTelescoping
#print axioms schurSquareBound
#print axioms coarseLossFromTwoTails
#print axioms cyclicColorConstant
#print axioms allDistinctScoreNoScalar

end Bgs.CollectiveScalarConstituents

import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.GroupTheory.Index
import Mathlib.Algebra.BigOperators.Ring.Finset

open Finset BigOperators
/-! Exact constituent formalization of TRACE1907/1908. Actual rational phase
coefficient geometry and robust unit-circle separation, finite weighted
entry transfers, real Hilbert two-step loss and conservative arithmetic;
finite subgroup preimage/cardinality, exact affine fibres, residual coset
intersection, hidden representation bounds. No claim of the native Weyl
coefficient extraction, full operator norm gap or analytic W6 asymptotic. -/
namespace Bgs.StripeQuotientConstituents

noncomputable def r₁ : ℂ := ⟨99/101,20/101⟩
noncomputable def z₀ : ℂ := ⟨99/101,-20/101⟩
noncomputable def rm : ℂ := ⟨-7/25,-24/25⟩

theorem coefficientNorms :
    ‖r₁‖=1 ∧ ‖z₀‖=1 ∧ r₁*z₀=1 := by
  have h1 : ‖r₁‖^2=1 := by rw [← Complex.normSq_eq_norm_sq]; norm_num [r₁,Complex.normSq_apply]
  have h2 : ‖z₀‖^2=1 := by rw [← Complex.normSq_eq_norm_sq]; norm_num [z₀,Complex.normSq_apply]
  refine ⟨by nlinarith [norm_nonneg r₁],by nlinarith [norm_nonneg z₀],?_⟩
  apply Complex.ext <;> norm_num [r₁,z₀,Complex.mul_re,Complex.mul_im]

theorem mixedCoefficientSeparation : ‖1-rm‖=8/5 := by
  have h : ‖1-rm‖^2=(8/5:ℝ)^2 := by
    rw [← Complex.normSq_eq_norm_sq]
    norm_num [rm,Complex.normSq_apply,Complex.sub_re,Complex.sub_im]
  nlinarith [norm_nonneg (1-rm)]

theorem exactMixedSolve (x y u v : ℂ) (h₁ : u=x+rm*y) (h₂ : v=x+y) :
    y=(v-u)/(1-rm) := by
  have hn : (1-rm:ℂ)≠0 := by
    intro he
    have h := mixedCoefficientSeparation
    rw [he,norm_zero] at h
    norm_num at h
  apply (eq_div_iff hn).2
  rw [h₁,h₂]
  ring

theorem unitPowerLipschitz (x y : ℂ) (hx : ‖x‖=1) (hy : ‖y‖=1) (n : ℕ) :
    ‖x^n-y^n‖≤(n:ℝ)*‖x-y‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,pow_succ]
    have he : x^n*x-y^n*y=x^n*(x-y)+(x^n-y^n)*y := by ring
    rw [he]
    calc
      _ ≤ ‖x^n*(x-y)‖+‖(x^n-y^n)*y‖ := norm_add_le _ _
      _ ≤ _ := by
        simp [norm_pow,hx,hy,Nat.cast_succ]
        linarith

theorem unitProductCorrection (x y x' y' : ℂ)
    (hx' : ‖x'‖=1) :
    ‖x*y/x'-y'‖=‖x*y-x'*y'‖ := by
  have hn : x'≠0 := by intro h; simp [h] at hx'
  rw [show x*y/x'-y'=(x*y-x'*y')/x' by field_simp, norm_div,hx',div_one]

theorem matchedToRobust (x y x' y' : ℂ) (r : ℕ→ℂ)
    (hx : ‖x‖=1) (hy : ‖y‖=1) (hx' : ‖x'‖=1) (hy' : ‖y'‖=1)
    (hR : ∀ b∈({1,2,7}:Finset ℕ), ‖r b‖=1)
    (A : ℝ) (_hA : 0≤A)
    (hobs : ∀ b∈({1,2,7}:Finset ℕ),
      ‖(x^b+r b*y^b)-(x'^b+r b*y'^b)‖≤A)
    (hmatched : ∀ t : ℂ, ‖t‖=1 → x*y=x'*t →
      ∀ B : ℝ, (∀ b∈({1,2,7}:Finset ℕ),
        ‖(x^b+r b*y^b)-(x'^b+r b*t^b)‖≤B) →
        ‖x-x'‖≤100*B ∧ ‖y-t‖≤100*B) :
    max ‖x-x'‖ ‖y-y'‖ ≤ 100*A+701*‖x*y-x'*y'‖ := by
  let t := x*y/x'
  have hn : x'≠0 := by intro h; simp [h] at hx'
  have ht : ‖t‖=1 := by simp [t,hx,hy,hx']
  have hprod : x*y=x'*t := by dsimp [t]; field_simp
  have hc : ‖t-y'‖=‖x*y-x'*y'‖ := unitProductCorrection x y x' y' hx'
  have hb : ∀ b∈({1,2,7}:Finset ℕ),
      ‖(x^b+r b*y^b)-(x'^b+r b*t^b)‖≤A+7*‖x*y-x'*y'‖ := by
    intro b hbi
    have hb7 : b≤7 := by simp at hbi; omega
    rw [show (x^b+r b*y^b)-(x'^b+r b*t^b)=
      (x^b+r b*y^b)-(x'^b+r b*y'^b)+r b*(y'^b-t^b) by ring]
    have hc2 : ‖y'^b-t^b‖≤(b:ℝ)*‖x*y-x'*y'‖ := by
      simpa [norm_sub_rev y' t,hc] using unitPowerLipschitz y' t hy' ht b
    calc
      _ ≤ ‖(x^b+r b*y^b)-(x'^b+r b*y'^b)‖+‖r b*(y'^b-t^b)‖ := norm_add_le _ _
      _ ≤ _ := by
        rw [norm_mul,hR b hbi,one_mul]
        nlinarith [hobs b hbi,mul_le_mul_of_nonneg_right (show (b:ℝ)≤7 by exact_mod_cast hb7) (norm_nonneg (x*y-x'*y'))]
  obtain ⟨h1,h2⟩ := hmatched t ht hprod _ hb
  have h3 : ‖y-y'‖≤‖y-t‖+‖t-y'‖ := by
    have hh := norm_add_le (y-t) (t-y')
    rwa [show (y-t)+(t-y')=y-y' by ring] at hh
  apply max_le
  · linarith [norm_nonneg (x*y-x'*y')]
  · linarith

theorem stripeErrorAbsorption (M e X N : ℝ) (hM : 0≤M) (hN : 0<N)
    (h : M≤10^4*(10^87*e+10^(-31:ℤ)*M))
    (hp : 2*X/N≤M) : 10^(-91:ℤ)*X/N≤e := by
  norm_num at h ⊢
  have he : M≤2*10^91*e := by linarith
  rw [div_le_iff₀ hN] at hp ⊢
  nlinarith [mul_le_mul_of_nonneg_right he hN.le]

theorem twoStepLossArithmetic (N X L e ell₁ ell₂ : ℝ)
    (hN : 0<N) (hX : X=1) (hL : L=ell₁^2+ell₂^2)
    (h1 : 0≤ell₁) (h2 : 0≤ell₂) (he : e≤2*(ell₁+ell₂))
    (hcoerc : 10^(-91:ℤ)*X/N≤e) :
    (10^(-182:ℤ))/(8*N^2)≤L := by
  rw [hX] at hcoerc
  have hp : 0≤10^(-91:ℤ)/N := by positivity
  have hb : (10^(-91:ℤ)/N)^2≤(2*(ell₁+ell₂))^2 := by nlinarith [hcoerc.trans he]
  rw [div_pow] at hb
  have hh : (10^(-182:ℤ))/(N^2)≤8*L := by
    calc
      _ = (10^(-91:ℤ))^2/N^2 := by norm_num
      _ ≤ _ := by nlinarith [sq_nonneg (ell₁-ell₂)]
  rw [mul_comm 8,← div_le_iff₀ (by norm_num : (0:ℝ)<8)] at hh
  rw [div_div] at hh
  simpa [mul_comm] using hh


theorem z0SquareSeparation : ‖1+z₀^2‖=198/101 := by
  have h : ‖1+z₀^2‖^2=(198/101:ℝ)^2 := by
    rw [← Complex.normSq_eq_norm_sq]
    norm_num [z₀,Complex.normSq_apply,pow_two,Complex.add_re,Complex.add_im,Complex.mul_re,Complex.mul_im]
  nlinarith [norm_nonneg (1+z₀^2)]

theorem z0SeventhSeparation : 1<‖1-z₀^7‖ := by
  have h : 1<‖1-z₀^7‖^2 := by
    rw [← Complex.normSq_eq_norm_sq]
    norm_num [z₀,Complex.normSq_apply,pow_succ,Complex.sub_re,Complex.sub_im,Complex.mul_re,Complex.mul_im]
  nlinarith [norm_nonneg (1-z₀^7)]

theorem normReverseDifference (a b : ℂ) :
    ‖a‖-‖a-b‖≤‖b‖ := by
  have h := norm_add_le (a-b) b
  rw [sub_add_cancel] at h
  linarith

noncomputable def geom7 (u : ℂ) : ℂ := ∑ j∈range 7,u^j

theorem geom7AtNegOne : geom7 (-1)=1 := by
  norm_num [geom7,sum_range_succ]

theorem geom7NearNegOne (u : ℂ) (hu : ‖u‖=1) (h : ‖1+u‖<1/100) :
    79/100≤‖geom7 u‖ := by
  have hn : ‖(-1:ℂ)‖=1 := by norm_num
  have he : ‖geom7 (-1)-geom7 u‖≤21*‖1+u‖ := by
    unfold geom7
    rw [← sum_sub_distrib]
    calc
      _ ≤ ∑ j∈range 7, ‖(-1:ℂ)^j-u^j‖ := norm_sum_le _ _
      _ ≤ ∑ j∈range 7,(j:ℝ)*‖1+u‖ := by
        apply sum_le_sum
        intro j _
        have ht := unitPowerLipschitz (-1) u hn hu j
        rwa [show (-1:ℂ)-u=-(1+u) by ring,norm_neg] at ht
      _ = _ := by rw [← sum_mul]; norm_num [sum_range_succ]
  have hd := normReverseDifference (geom7 (-1)) (geom7 u)
  rw [geom7AtNegOne,norm_one] at hd
  rw [geom7AtNegOne] at he
  linarith

theorem matchedPhaseDetection (u z : ℂ) (hu : ‖u‖=1) (hz : ‖z‖=1) :
    (1/100:ℝ)≤‖1-r₁*z‖ ∨
      (1/100:ℝ)≤‖1+u‖*‖1+z^2‖ ∨
      (1/100:ℝ)≤‖geom7 u‖*‖1-z^7‖ := by
  by_cases h : (1/100:ℝ)≤‖1-r₁*z‖
  · exact Or.inl h
  · right
    have hr := coefficientNorms
    have hclose : ‖z-z₀‖<1/100 := by
      have he : r₁*(z-z₀)=-(1-r₁*z) := by rw [mul_sub,hr.2.2]; ring
      have he' := congrArg norm he
      rw [norm_mul,hr.1,one_mul,norm_neg] at he'
      rw [he']; exact lt_of_not_ge h
    have h2 : 1<‖1+z^2‖ := by
      have hp := unitPowerLipschitz z₀ z hr.2.1 hz 2
      have hd := normReverseDifference (1+z₀^2) (1+z^2)
      rw [z0SquareSeparation,show (1+z₀^2)-(1+z^2)=z₀^2-z^2 by ring] at hd
      rw [norm_sub_rev z₀ z] at hp
      norm_num at hp
      linarith
    by_cases hU : (1/100:ℝ)≤‖1+u‖
    · exact Or.inl (by nlinarith [mul_nonneg (norm_nonneg (1+u)) (show 0≤‖1+z^2‖-1 by linarith)])
    · right
      have hG := geom7NearNegOne u hu (lt_of_not_ge hU)
      have h7 := unitPowerLipschitz z₀ z hr.2.1 hz 7
      have hd := normReverseDifference (1-z₀^7) (1-z^7)
      rw [show (1-z₀^7)-(1-z^7)=-(z₀^7-z^7) by ring,norm_neg] at hd
      rw [norm_sub_rev z₀ z] at h7
      norm_num at h7
      have hZ : 93/100≤‖1-z^7‖ := by linarith [z0SeventhSeparation]
      nlinarith [mul_le_mul hG hZ (by norm_num : (0:ℝ)≤93/100) (norm_nonneg (geom7 u))]


theorem matchedDifferenceFactor (x x' z r : ℂ) (b : ℕ) :
    (x^b+r*(z*x')^b)-(x'^b+r*(z*x)^b)=(x^b-x'^b)*(1-r*z^b) := by
  simp only [mul_pow]
  ring

theorem normalizedDifferenceTwo (x u : ℂ) (hx : ‖x‖=1) :
    ‖x^2-(u*x)^2‖=‖x-u*x‖*‖1+u‖ := by
  rw [show x^2-(u*x)^2=(x-u*x)*x*(1+u) by ring]
  simp [hx]

theorem normalizedDifferenceSeven (x u : ℂ) (hx : ‖x‖=1) :
    ‖x^7-(u*x)^7‖=‖x-u*x‖*‖geom7 u‖ := by
  rw [show x^7-(u*x)^7=(x-u*x)*x^6*geom7 u by simp [geom7,sum_range_succ]; ring]
  simp [hx,norm_pow]

theorem matchedPositionSeparation (x y x' y' : ℂ)
    (hx : ‖x‖=1) (hy : ‖y‖=1) (hx' : ‖x'‖=1) (_hy' : ‖y'‖=1)
    (hp : x*y=x'*y') (B : ℝ)
    (h1 : ‖(x+r₁*y)-(x'+r₁*y')‖≤B)
    (h2 : ‖(x^2-y^2)-(x'^2-y'^2)‖≤B)
    (h7 : ‖(x^7+y^7)-(x'^7+y'^7)‖≤B) :
    ‖x-x'‖≤100*B ∧ ‖y-y'‖≤100*B := by
  have hxn : x≠0 := by intro h; simp [h] at hx
  have hxn' : x'≠0 := by intro h; simp [h] at hx'
  let u := x'/x
  let z := y/x'
  have hu : ‖u‖=1 := by simp [u,hx,hx']
  have hz : ‖z‖=1 := by simp [z,hy,hx']
  have heX : u*x=x' := by dsimp [u]; field_simp
  have heY : z*x'=y := by dsimp [z]; field_simp
  have heY' : z*x=y' := by dsimp [z]; apply (div_mul_eq_mul_div _ _ _).trans; exact (div_eq_iff hxn').2 (by rw [mul_comm y x,hp]; ring)
  have h1' : ‖x-x'‖*‖1-r₁*z‖≤B := by
    rw [← norm_mul]
    have hh := matchedDifferenceFactor x x' z r₁ 1
    simp only [pow_one] at hh
    rw [← hh]
    simpa [heY,heY'] using h1
  have h2' : ‖x-x'‖*(‖1+u‖*‖1+z^2‖)≤B := by
    rw [← mul_assoc,← heX,← normalizedDifferenceTwo x u hx,heX,← norm_mul,
      show (1+z^2:ℂ)=1-(-1)*z^2 by ring,
      ← matchedDifferenceFactor x x' z (-1) 2]
    simpa [heY,heY',sub_eq_add_neg] using h2
  have h7' : ‖x-x'‖*(‖geom7 u‖*‖1-z^7‖)≤B := by
    rw [← mul_assoc,← heX,← normalizedDifferenceSeven x u hx,heX,← norm_mul,
      show (1-z^7:ℂ)=1-1*z^7 by ring,
      ← matchedDifferenceFactor x x' z 1 7]
    simpa [heY,heY'] using h7
  have hxB : ‖x-x'‖≤100*B := by
    rcases matchedPhaseDetection u z hu hz with h|h|h
    · nlinarith [mul_le_mul_of_nonneg_left h (norm_nonneg (x-x'))]
    · nlinarith [mul_le_mul_of_nonneg_left h (norm_nonneg (x-x'))]
    · nlinarith [mul_le_mul_of_nonneg_left h (norm_nonneg (x-x'))]
  refine ⟨hxB,?_⟩
  rw [← heY,← heY',← mul_sub,norm_mul,hz,one_mul,norm_sub_rev]
  exact hxB

theorem quotientKernelIntersectionCard {G H : Type*} [Group G] [Group H]
    (f : G→*H) (K : Subgroup H) :
    Nat.card (K.comap f) = Nat.card f.ker * Nat.card ↥(K ⊓ f.range) := by
  have hk : f.ker≤K.comap f := by
    intro x hx
    change f x=1 at hx
    change f x∈K
    rw [hx]
    exact K.one_mem
  calc
    _ = Nat.card ↥(f.ker.subgroupOf (K.comap f)) * (f.ker.subgroupOf (K.comap f)).index :=
      (Subgroup.card_mul_index _).symm
    _ = _ := by
      rw [Nat.card_congr (Subgroup.subgroupOfEquivOfLe hk).toEquiv, ← Subgroup.relIndex,
        Subgroup.relIndex_ker,Subgroup.map_comap_eq,inf_comm]


theorem residualCosetIntersection {G : Type*} [Group G] (K J : Subgroup G)
    (eta anchor x : G) (ha : eta⁻¹*anchor∈K) (haJ : anchor∈J) :
    (eta⁻¹*x∈K ∧ x∈J) ↔ anchor⁻¹*x∈K ⊓ J := by
  constructor
  · rintro ⟨hx,hJ⟩
    constructor
    · have h := K.mul_mem (K.inv_mem ha) hx
      simpa [mul_assoc] using h
    · exact J.mul_mem (J.inv_mem haJ) hJ
  · intro hx
    constructor
    · have h := K.mul_mem ha hx.1
      simpa [mul_assoc] using h
    · have h := J.mul_mem haJ hx.2
      simpa [mul_assoc] using h

theorem subgroupIntersectionExponent {G : Type*} [Group G] (K J : Subgroup G)
    (R : ℕ) (hR : ∀ x∈K,x^R=1) :
    ∀ x∈K ⊓ J,x^R=1 := by
  exact fun x hx=>hR x hx.1

theorem affineFiberCard {G H : Type*} [Group G] [Group H]
    (f : G→*H) (y : H) (anchor : G) (ha : f anchor=y) :
    Nat.card {x : G // f x=y}=Nat.card f.ker := by
  let e : {x : G // f x=y} ≃ f.ker :=
    { toFun := fun x=>⟨anchor⁻¹*x,by
        change f (anchor⁻¹*x)=1
        rw [map_mul,map_inv,ha,x.property,inv_mul_cancel]⟩
      invFun := fun k=>⟨anchor*k,by
        rw [map_mul,ha,show f k=1 from k.property,mul_one]⟩
      left_inv := by intro x; apply Subtype.ext; simp
      right_inv := by intro k; apply Subtype.ext; simp }
  exact Nat.card_congr e

theorem affineFiberEmpty {G H : Type*} [Group G] [Group H]
    (f : G→*H) (y : H) (hy : y∉f.range) :
    Nat.card {x : G // f x=y}=0 := by
  have : IsEmpty {x : G // f x=y} := ⟨fun x=>hy ⟨x.val,x.property⟩⟩
  simp

theorem lowExponentKill {G : Type*} [CommGroup G] (K : Subgroup G) (R : ℕ)
    (hR : ∀ x∈K,x^R=1) (eta value : G) (h : eta⁻¹*value∈K) :
    value^R=eta^R := by
  have hh := hR _ h
  rw [mul_pow,inv_pow] at hh
  exact (inv_mul_eq_one.mp hh).symm

theorem hiddenRepresentationBound {G : Type*} [Fintype G] {ι : Type*} [Fintype ι]
    [DecidableEq ι] (S : Finset G) (T : ι→Type*) [∀ i,Fintype (T i)]
    (f : (∀ i,T i)→G) (hs : ∀ y∈S, ∃ x,f x=y) :
    S.card≤∏ i,Fintype.card (T i) := by
  classical
  have hcard : S.card≤(univ.image f).card := card_le_card (fun y hy=>by
    obtain ⟨x,hx⟩:=hs y hy
    exact mem_image.mpr ⟨x,mem_univ _,hx⟩)
  calc
    _ ≤ (univ.image f).card := hcard
    _ ≤ (univ : Finset (∀ i,T i)).card := card_image_le
    _ = _ := by simp [Fintype.card_pi]


theorem robustPositionSeparation (x y x' y' : ℂ) (hx : ‖x‖=1) (hy : ‖y‖=1)
    (hx' : ‖x'‖=1) (hy' : ‖y'‖=1) (A : ℝ) (hA : 0≤A)
    (h1 : ‖(x+r₁*y)-(x'+r₁*y')‖≤A)
    (h2 : ‖(x^2-y^2)-(x'^2-y'^2)‖≤A)
    (h7 : ‖(x^7+y^7)-(x'^7+y'^7)‖≤A) :
    max ‖x-x'‖ ‖y-y'‖≤100*A+701*‖x*y-x'*y'‖ := by
  let r : ℕ→ℂ := fun b=>if b=1 then r₁ else if b=2 then -1 else 1
  apply matchedToRobust x y x' y' r hx hy hx' hy'
  · intro b hb
    dsimp [r]; split_ifs <;> simp [coefficientNorms.1]
  · exact hA
  · intro b hb
    simp only [mem_insert,mem_singleton] at hb
    rcases hb with h|h|h <;> subst b
    · simpa [r] using h1
    · simpa [r,sub_eq_add_neg] using h2
    · simpa [r] using h7
  · intro t ht hp B hobs
    have h1' := hobs 1 (by simp)
    have h2' := hobs 2 (by simp)
    have h7' := hobs 7 (by simp)
    exact matchedPositionSeparation x y x' t hx hy hx' ht hp B
      (by simpa [r] using h1') (by simpa [r,sub_eq_add_neg] using h2')
      (by simpa [r] using h7')

theorem twoStepActualLoss {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (V : E→ₗᵢ[ℝ] E) (X AX AAX a b : E)
    (h1 : V X=AX+a) (h2 : V AX=AAX+b)
    (ha : inner ℝ AX a = 0) (hb : inner ℝ AAX b = 0) :
    ‖X‖^2-‖AAX‖^2=‖a‖^2+‖b‖^2 ∧
      ‖V (V X)-AAX‖≤‖a‖+‖b‖ := by
  have he1 : ‖X‖^2=‖AX‖^2+‖a‖^2 := by
    rw [← V.norm_map X,h1,norm_add_sq_real,ha]
    ring
  have he2 : ‖AX‖^2=‖AAX‖^2+‖b‖^2 := by
    rw [← V.norm_map AX,h2,norm_add_sq_real,hb]
    ring
  constructor
  · linarith
  · rw [h1,V.map_add,h2,show AAX+b+V a-AAX=b+V a by abel]
    simpa [add_comm] using norm_add_le b (V a)


theorem squaredLossToNormGap (a δ : ℝ) (ha : 0≤a) (hδ : 0≤δ) (_hδ1 : δ≤1)
    (h : a^2≤1-2*δ) : a≤1-δ := by
  nlinarith [sq_nonneg δ]

theorem actualConservativeGap (a N : ℝ) (ha : 0≤a) (hN : 1≤N)
    (h : 10^(-182:ℤ)/(8*N^2)≤1-a^2) :
    a≤1-10^(-200:ℤ)/N^2 := by
  have hN0 : 0<N^2 := by nlinarith
  apply squaredLossToNormGap a _ ha
  · positivity
  · apply (div_le_iff₀ hN0).2
    norm_num
    nlinarith
  · have hh : 2*(10^(-200:ℤ)/N^2)≤10^(-182:ℤ)/(8*N^2) := by
      rw [show 10^(-182:ℤ)/(8*N^2)=(10^(-182:ℤ)/8)/N^2 by ring, ← mul_div_assoc]
      apply div_le_div_of_nonneg_right _ hN0.le
      norm_num
    linarith

theorem exactPrimitiveReconstruct {G : Type*} [AddCommGroup G] (p q : G) :
    5 • ((-4:ℤ) • p+3 • q)+3 • (7 • p+(-5:ℤ) • q)=p ∧
      7 • ((-4:ℤ) • p+3 • q)+4 • (7 • p+(-5:ℤ) • q)=q := by
  constructor <;> abel


theorem finiteEntryL2 (S : Finset ℕ) (a b c : ℕ→ℝ)
    (ha : ∀ i∈S,0≤a i) (hb : ∀ i∈S,0≤b i) (hc : ∀ i∈S,0≤c i)
    (h : ∀ i∈S,c i≤100*a i+701*b i) :
    Real.sqrt (∑ i∈S,c i^2) ≤
      100*Real.sqrt (∑ i∈S,a i^2)+701*Real.sqrt (∑ i∈S,b i^2) := by
  let A := Real.sqrt (∑ i∈S,a i^2)
  let B := Real.sqrt (∑ i∈S,b i^2)
  have hA : A^2=∑ i∈S,a i^2 := Real.sq_sqrt (sum_nonneg fun _ _=>sq_nonneg _)
  have hB : B^2=∑ i∈S,b i^2 := Real.sq_sqrt (sum_nonneg fun _ _=>sq_nonneg _)
  have hC : (Real.sqrt (∑ i∈S,c i^2))^2=∑ i∈S,c i^2 := Real.sq_sqrt (sum_nonneg fun _ _=>sq_nonneg _)
  have hAp : 0≤A := Real.sqrt_nonneg _
  have hBp : 0≤B := Real.sqrt_nonneg _
  have hCS := Finset.sum_mul_sq_le_sq_mul_sq S a b
  rw [← hA,← hB] at hCS
  have hab : ∑ i∈S,a i*b i≤A*B := by nlinarith [mul_nonneg hAp hBp]
  have hsum : ∑ i∈S,c i^2≤∑ i∈S,(100*a i+701*b i)^2 :=
    sum_le_sum fun i hi=>by nlinarith [mul_nonneg (show 0≤100*a i+701*b i-c i by linarith [h i hi]) (show 0≤100*a i+701*b i+c i by linarith [ha i hi,hb i hi,hc i hi])]
  have he : (∑ i∈S,(100*a i+701*b i)^2)=
      100^2*A^2+701^2*B^2+2*100*701*(∑ i∈S,a i*b i) := by
    simp_rw [show ∀ u v:ℝ,(100*u+701*v)^2=100^2*u^2+701^2*v^2+2*100*701*(u*v) by intro u v; ring,
      sum_add_distrib,← mul_sum]
    rw [hA,hB]
  rw [he,← hC] at hsum
  nlinarith [mul_nonneg (show 0≤100*A+701*B by positivity) (Real.sqrt_nonneg (∑ i∈S,c i^2))]

#print axioms coefficientNorms
#print axioms mixedCoefficientSeparation
#print axioms exactMixedSolve
#print axioms unitPowerLipschitz
#print axioms unitProductCorrection
#print axioms matchedToRobust
#print axioms stripeErrorAbsorption
#print axioms twoStepLossArithmetic
#print axioms z0SquareSeparation
#print axioms z0SeventhSeparation
#print axioms normReverseDifference
#print axioms geom7AtNegOne
#print axioms geom7NearNegOne
#print axioms matchedPhaseDetection
#print axioms matchedDifferenceFactor
#print axioms normalizedDifferenceTwo
#print axioms normalizedDifferenceSeven
#print axioms matchedPositionSeparation
#print axioms quotientKernelIntersectionCard
#print axioms residualCosetIntersection
#print axioms subgroupIntersectionExponent
#print axioms affineFiberCard
#print axioms affineFiberEmpty
#print axioms lowExponentKill
#print axioms hiddenRepresentationBound
#print axioms robustPositionSeparation
#print axioms twoStepActualLoss
#print axioms squaredLossToNormGap
#print axioms actualConservativeGap
#print axioms exactPrimitiveReconstruct
#print axioms finiteEntryL2

end Bgs.StripeQuotientConstituents

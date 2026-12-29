import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.ZMod.Basic

/-! Exact finite coset gauge, correlated Fourier plateau, and transport
constituents. No native analytic gap or asymptotic law is established. -/
namespace Bgs.CosetPlateauTransportConstituents
open scoped BigOperators

section Gauge
variable {A : Type*} [AddCommGroup A]

/-- Exact high-coordinate gauge recurrence before quotient reduction,
with arbitrary additive gauge map. -/
theorem high_gauge_recurrence (C : A→+A) (a c v : A) (b u h : ℤ) :
    C (a+h•c)+(b+h*u)•v=(C a+b•v)+h•(C c+u•v) := by
  simp [map_add,map_zsmul,add_zsmul,mul_zsmul ]
  abel

/-- Exact cancellation of nonzero subgroup stride in an integer congruence,
not inversion of h in the full modular ring. -/
theorem high_modular_division (h K x y : ℤ) (hh : h≠0) :
    h*K∣h*(x-y) ↔ K∣x-y := by
  constructor
  · rintro ⟨z,hz⟩
    refine ⟨z,?_⟩
    apply mul_left_cancel₀ hh
    simpa [mul_assoc] using hz
  · rintro ⟨z,hz⟩
    refine ⟨z,?_⟩
    rw [hz,mul_assoc]

/-- A prescribed low coset interval of length L occupies at most
one additional high point beyond the quotient length. -/
theorem arithmetic_interval_span (h L x y : ℕ) (hh : 0<h)
    (_hxy : x≤y) (hspan : h*y-h*x<L) : y-x≤L/h := by
  rw [← Nat.mul_sub_left_distrib] at hspan
  exact (Nat.le_div_iff_mul_le hh).2 (by simpa [Nat.mul_comm] using hspan.le)

/-- Exact independent sampled two-point bridge cardinality when each
coordinate set is arbitrary; the independent uniform law is an input. -/
theorem rectangular_sample_count {I J : Type*} [Fintype I] [Fintype J]
    (S : Finset I) (T : Finset J) : (S×ˢT).card=S.card*T.card :=
  Finset.card_product _ _

end Gauge

section CosetCocycle
variable {I : Type*} [Fintype I] {R : Type*} [CommRing R]

/-- Exact nearest-neighbor quadratic chain on a cycle. Boundary-fixed
positions can be included with zero high increment. -/
def chainQuadratic (p : Equiv.Perm I) (y : I→R) : R :=
  ∑ i,(y i*y (p i)-3*(y i)^2)

/-- Exact whole-chain expansion under low/high coset shifts. Includes
the adjacent terms twice through the two actual neighbors. -/
theorem coset_chain_expansion (p : Equiv.Perm I) (y z : I→R) (h : R) :
    chainQuadratic p (fun i=>y i+h*z i)=
      chainQuadratic p y+h*(∑ i,(y (p.symm i)+y (p i)-6*y i)*z i)+h^2*chainQuadratic p z := by
  have hback : (∑ i,y i*z (p i))=∑ i,y (p.symm i)*z i := by
    simpa using Equiv.sum_comp p (fun i=>y (p.symm i)*z i)
  unfold chainQuadratic
  calc
    _ = (∑ i,(y i*y (p i)-3*(y i)^2))+
      h*((∑ i,y i*z (p i))+(∑ i,y (p i)*z i)-(∑ i,6*y i*z i))+
      h^2*(∑ i,(z i*z (p i)-3*(z i)^2)) := by
      simp only [Finset.mul_sum,← Finset.sum_add_distrib,← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by
      rw [hback]
      congr 3
      simp only [←Finset.sum_add_distrib,←Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro i _
      ring

/-- Every modular coset polynomial belongs to the gcd subgroup whenever
all its linear coefficients and its common quadratic multiplier do. -/
theorem coset_polynomial_support (a z : I→ℤ) (g h Q : ℤ)
    (hg : g∣h) (ha : ∀ i,g∣a i) : g∣(∑ i,a i*z i)+h*Q := by
  apply dvd_add
  · exact Finset.dvd_sum (fun i _=>dvd_mul_of_dvd_left (ha i) _)
  · exact dvd_mul_of_dvd_left hg _

/-- Exact linear character factorization across independent free high
coordinates. No quadratic term is omitted unless it vanishes modulo K. -/
theorem independent_linear_harmonic [DecidableEq I] {X : Type*} [Fintype X]
    (f : I→X→ℂ) : (∑ x:I→X,∏ i,f i (x i))=∏ i,∑ x,f i x := by
  classical
  rw [Fintype.prod_sum]

/-- Exact loss of nontrivial Fourier harmonic when any independent
linear factor vanishes. -/
theorem independent_harmonic_zero (f : I→ℂ) (i : I) (h : f i=0) : (∏ j,f j)=0 := by
  exact Finset.prod_eq_zero (Finset.mem_univ i) h

end CosetCocycle

section Plateau
variable {I : Type*} [Fintype I]

/-- Unit-modulus defect identity, exact over complex values rather than
only real positive cutoff coefficients. -/
theorem unit_phase_defect (z : ℂ) (h : ‖z‖=1) :
    ‖z-1‖^2=2*(1-z.re) := by
  have hn : Complex.normSq z=1 := by rw [Complex.normSq_eq_norm_sq,h]; norm_num
  rw [← Complex.normSq_eq_norm_sq]
  simp only [Complex.normSq_apply,Complex.sub_re,Complex.sub_im,Complex.one_re,Complex.one_im,sub_zero] at hn ⊢
  nlinarith

/-- Weighted phase dispersion is exact and retains complex phases of
the Fourier coefficients, with the norm mass supplied explicitly. -/
theorem weighted_phase_defect (w : I→ℝ) (z : I→ℂ)
    (h : ∀ i,‖z i‖=1) :
    (∑ i,w i*‖z i-1‖^2)=2*((∑ i,w i)-(∑ i,w i*(z i).re)) := by
  simp_rw [unit_phase_defect _ (h _)]
  rw [mul_sub,Finset.mul_sum,Finset.mul_sum,←Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- Triangle/Cauchy conversion from the two plateau phases, with no
positivity or reality assumption on the original cutoff values. -/
theorem plateau_single_defect (η χ : ℂ) (hη : ‖η‖=1) :
    ‖χ-1‖^2≤2*(‖η*χ-1‖^2+‖η-1‖^2) := by
  have h1 : ‖χ-1‖=‖η*χ-η‖ := by rw [← mul_sub_one, norm_mul,hη,one_mul]
  have h2 : ‖η*χ-η‖≤‖η*χ-1‖+‖η-1‖ := by
    have hh : η*χ-η=(η*χ-1)-(η-1) := by ring
    rw [hh]
    exact norm_sub_le _ _
  have h3 := pow_le_pow_left₀ (norm_nonneg (χ-1)) (h1 ▸ h2) 2
  nlinarith [sq_nonneg (‖η*χ-1‖-‖η-1‖)]

/-- Telescoping character product bound for a list of arbitrary length. -/
theorem unit_product_defect (zs : List ℂ) (h : ∀ z∈zs,‖z‖=1) :
    ‖zs.prod-1‖≤(zs.map fun z=>‖z-1‖).sum := by
  induction zs with
  | nil => simp
  | cons z zs ih =>
    rw [List.prod_cons,List.map_cons,List.sum_cons]
    have hz := h z (by simp)
    have hh : ∀ u∈zs,‖u‖=1 := fun u hu=>h u (by simp [hu])
    calc
      _ = ‖z*(zs.prod-1)+(z-1)‖ := by congr 1; ring
      _ ≤ _ := (norm_add_le _ _).trans (by rw [norm_mul,hz,one_mul]; exact (add_comm _ _).le.trans (add_le_add_right (ih hh) _))

/-- Exact universal product dual evaluation on the complete independent
inner grid, with all outer-containing terms killed. Uses Boolean choices
between 0 and v, with equal half weights. -/
theorem universal_inner_dual {J : Type*} [Fintype J] [DecidableEq J]
    (F : (J→Bool)→ℂ) (h : ∀ x,F x=1) :
    (∑ x,F x*(∏ _j:J,(1/2:ℂ)))=1 := by
  simp [h]

/-- Full correlated ternary calendar dual evaluation: outer symbol
None contributes no value, with an arbitrary negative (or complex) weight.
The mask itself may be arbitrary subject only to universal inner/outer rules. -/
theorem correlated_universal_dual_eval {J : Type*} [Fintype J] [DecidableEq J]
    (F : (J→Option Bool)→ℂ) (t : ℂ)
    (hIn : ∀ x,(∀ j,x j≠none)→F x=1)
    (hOut : ∀ x,(∃ j,x j=none)→F x=0) :
    (∑ x,F x*(∏ j,if x j=none then -t else (1/2:ℂ)))=1 := by
  classical
  calc
    _ = ∑ x:J→Option Bool,∏ j,if x j=none then (0:ℂ) else 1/2 := by
      apply Finset.sum_congr rfl
      intro x _
      by_cases h : ∃ j,x j=none
      · obtain ⟨j,hj⟩ := h
        rw [hOut _ ⟨j,hj⟩,zero_mul]
        symm
        apply Finset.prod_eq_zero (Finset.mem_univ j)
        simp [hj]
      · have hall : ∀ j,x j≠none := fun j hj=>h ⟨j,hj⟩
        simp [hIn _ hall,hall]
    _ = (∏ _j:J,∑ x:Option Bool,if x=none then (0:ℂ) else 1/2) := by
      rw [Fintype.prod_sum]
    _ = _ := by simp [Fintype.sum_option]

/-- Weighted summation of the one-step plateau defect, with actual
complex phases and the exact 8 constant when both plateau values are one. -/
theorem weighted_plateau_step (w : I→ℝ) (η χ : I→ℂ)
    (hw : ∀ i,0≤w i) (hη : ∀ i,‖η i‖=1) (hχ : ∀ i,‖χ i‖=1)
    (hz : ∑ i,w i*(η i).re=1) (hv : ∑ i,w i*(η i*χ i).re=1) :
    (∑ i,w i*‖χ i-1‖^2)≤8*((∑ i,w i)-1) := by
  have hu : ∀ i,‖η i*χ i‖=1 := by intro i; simp [hη,hχ]
  have hp : (∑ i,w i*‖η i*χ i-1‖^2)=2*((∑ i,w i)-1) := by rw [weighted_phase_defect w (fun i=>η i*χ i) hu,hv]
  have h0 : (∑ i,w i*‖η i-1‖^2)=2*((∑ i,w i)-1) := by rw [weighted_phase_defect w η hη,hz]
  calc
    _ ≤ ∑ i,w i*(2*(‖η i*χ i-1‖^2+‖η i-1‖^2)) := Finset.sum_le_sum
      (fun i _=>mul_le_mul_of_nonneg_left (plateau_single_defect (η i) (χ i) (hη i)) (hw i))
    _ = 2*((∑ i,w i*‖η i*χ i-1‖^2)+(∑ i,w i*‖η i-1‖^2)) := by
      rw [← Finset.sum_add_distrib,Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by rw [hp,h0]; ring

/-- Exact weighted Cauchy-Schwarz for complex coefficient recovery;
the plateau's final Fourier norm step without assuming equal weights. -/
theorem weighted_fourier_recovery (w : I→ℝ) (z : I→ℂ) (hw : ∀ i,0≤w i) :
    ‖∑ i,(w i:ℂ)*z i‖^2≤(∑ i,w i)*(∑ i,w i*‖z i‖^2) := by
  have h1 : ‖∑ i,(w i:ℂ)*z i‖≤∑ i,w i*‖z i‖ := (norm_sum_le _ _).trans (by simp [Real.norm_eq_abs,abs_of_nonneg,hw])
  have h2 := pow_le_pow_left₀ (norm_nonneg _) h1 2
  have hh := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ
    (fun i=>Real.sqrt (w i)) (fun i=>Real.sqrt (w i)*‖z i‖)
  have h3 (i : I) : Real.sqrt (w i)*(Real.sqrt (w i)*‖z i‖)=w i*‖z i‖ := by
    rw [←mul_assoc,←pow_two,Real.sq_sqrt (hw i)]
  have h4 (i : I) : (Real.sqrt (w i)*‖z i‖)^2=w i*‖z i‖^2 := by
    rw [mul_pow,Real.sq_sqrt (hw i)]
  exact h2.trans (by simpa [h3,h4,Real.sq_sqrt,hw] using hh)

/-- Finite product telescope for arbitrary unit character increments;
the index order is irrelevant because coefficients are scalar. -/
theorem finite_unit_product_defect {J : Type*} (S : Finset J) (z : J→ℂ)
    (h : ∀ j∈S,‖z j‖=1) :
    ‖(∏ j∈S,z j)-1‖≤∑ j∈S,‖z j-1‖ := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | insert a S ha ih =>
    rw [Finset.prod_insert ha,Finset.sum_insert ha]
    have hz := h a (Finset.mem_insert_self _ _)
    have hs : ∀ j∈S,‖z j‖=1 := fun j hj=>h j (Finset.mem_insert_of_mem hj)
    calc
      _ = ‖z a*((∏ j∈S,z j)-1)+(z a-1)‖ := by congr 1; ring
      _ ≤ _ := (norm_add_le _ _).trans (by
        rw [norm_mul,hz,one_mul,add_comm]
        exact add_le_add_right (ih hs) _)

 /-- The full finite exact plateau inequality with the source's constant 8.
No native gap or product cutoff assumption is needed. -/
theorem finite_wiener_plateau {J : Type*} [Fintype J]
    (w : I→ℝ) (η : I→ℂ) (χ : I→J→ℂ)
    (hw : ∀ i,0≤w i) (hη : ∀ i,‖η i‖=1) (hχ : ∀ i j,‖χ i j‖=1)
    (hz : ∑ i,w i*(η i).re=1) (hv : ∀ j,∑ i,w i*(η i*χ i j).re=1) :
    ‖∑ i,(w i:ℂ)*η i*((∏ j,χ i j)-1)‖^2 ≤
      8*(Fintype.card J:ℝ)^2*(∑ i,w i)*((∑ i,w i)-1) := by
  have hstep (j : J) := weighted_plateau_step w η (fun i=>χ i j) hw hη (fun i=>hχ i j) hz (hv j)
  have hprod (i : I) : ‖(∏ j,χ i j)-1‖^2≤(Fintype.card J:ℝ)*∑ j,‖χ i j-1‖^2 := by
    have h := finite_unit_product_defect Finset.univ (χ i) (fun j _=>hχ i j)
    exact (pow_le_pow_left₀ (norm_nonneg _) h 2).trans (by
      have hc := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun j=>‖χ i j-1‖) (fun _=>(1:ℝ))
      simpa [mul_comm] using hc)
  have hmass : (∑ i,w i*‖(∏ j,χ i j)-1‖^2) ≤
      8*(Fintype.card J:ℝ)^2*((∑ i,w i)-1) := by
    calc
      _ ≤ ∑ i,w i*((Fintype.card J:ℝ)*∑ j,‖χ i j-1‖^2) :=
        Finset.sum_le_sum (fun i _=>mul_le_mul_of_nonneg_left (hprod i) (hw i))
      _ = ∑ i,∑ j,(Fintype.card J:ℝ)*w i*‖χ i j-1‖^2 := by
        simp only [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro i _
        apply Finset.sum_congr rfl
        intro j _
        ring
      _ = (Fintype.card J:ℝ)*∑ j,∑ i,w i*‖χ i j-1‖^2 := by
        rw [Finset.sum_comm]
        simp only [Finset.mul_sum,mul_assoc]
      _ ≤ (Fintype.card J:ℝ)*∑ _j:J,8*((∑ i,w i)-1) :=
        mul_le_mul_of_nonneg_left (Finset.sum_le_sum (fun j _=>hstep j)) (Nat.cast_nonneg _)
      _ = _ := by simp; ring
  have hrec := weighted_fourier_recovery w (fun i=>η i*((∏ j,χ i j)-1)) hw
  simp only [norm_mul,hη,one_mul] at hrec
  simp_rw [mul_assoc] at hrec ⊢
  exact hrec.trans (by
    have hnon : 0≤∑ i,w i := Finset.sum_nonneg (fun i _=>hw i)
    have hh := mul_le_mul_of_nonneg_left hmass hnon
    calc
      _ ≤ (∑ i,w i)*(8*(Fintype.card J:ℝ)^2*((∑ i,w i)-1)) := hh
      _ = _ := by ring)

/-- Exact product character budget, valid for arbitrary correlated
coefficient weights and no factorization of the mask itself. -/
theorem correlated_dual_bound {J : Type*} [Fintype J] (a : I→ℂ)
    (L : I→J→ℂ) (q : ℝ) (_hq : 0≤q) (h : ∀ i j,‖L i j‖≤q) :
    ‖∑ i,a i*(∏ j,L i j)‖≤(∑ i,‖a i‖)*q^(Fintype.card J) := by
  rw [Finset.sum_mul]
  refine (norm_sum_le _ _).trans ?_
  apply Finset.sum_le_sum
  intro i _
  rw [norm_mul,norm_prod]
  apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
  calc
    _ ≤ ∏ _j:J,q := Finset.prod_le_prod (fun _ _=>norm_nonneg _) (fun j _=>h i j)
    _ = _ := by simp

end Plateau

section Rate
/-- Exact all mixed-power monomial bound for arbitrary nonnegative bad
and good occupancies, not merely one-bad-label tuples. -/
theorem mixed_monomial_bound (B G : ℝ) (k j : ℕ) (hB : 0≤B) (hG : 0≤G)
    (hj : 1≤j) (hjk : j≤k) : B^j*G^(k-j)≤B*G^(k-1)+B^k := by
  by_cases h : B≤G
  · have hpow := pow_le_pow_left₀ hB h (j-1)
    have h' : B^j=B*B^(j-1) := by
      have hh : j=(j-1)+1 := by omega
      rw [← pow_succ']; congr 1
    have h'' : (j-1)+(k-j)=k-1 := by omega
    calc
      _ = B*(B^(j-1)*G^(k-j)) := by rw [h']; ring
      _ ≤ B*(G^(j-1)*G^(k-j)) := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hpow (pow_nonneg hG _)) hB
      _ = B*G^(k-1) := by rw [←pow_add,h'']
      _ ≤ _ := le_add_of_nonneg_right (pow_nonneg hB _)
  · have hpow := pow_le_pow_left₀ hG (le_of_lt (lt_of_not_ge h)) (k-j)
    calc
      _ ≤ B^j*B^(k-j) := mul_le_mul_of_nonneg_left hpow (pow_nonneg hB _)
      _ = B^k := by rw [←pow_add]; congr 1; omega
      _ ≤ _ := le_add_of_nonneg_left (mul_nonneg hB (pow_nonneg hG _))

/-- Exact normalized linear example change: n/k disjoint k-label clusters,
each with factorial weight and shifted common-origin interval length. -/
theorem cluster_linear_change (k blocks : ℕ) (N ε : ℝ)
    (hk : 0<k) (hN : N≠0) (h : N=(blocks:ℝ)*k) :
    ((blocks:ℝ)*(k.factorial:ℝ)*(1/2-ε))/N-
      ((blocks:ℝ)*(k.factorial:ℝ)*(1/2))/N =
      -((k-1).factorial:ℝ)*ε := by
  have hfac : (k.factorial:ℝ)=(k:ℝ)*((k-1).factorial:ℝ) := by
    conv_lhs => rw [← Nat.sub_add_cancel hk]
    simp [Nat.factorial_succ,Nat.cast_sub (by omega : 1≤k)]
  rw [hfac]
  field_simp
  rw [h]
  ring

/-- Pointwise tent partition on one sampling interval: this is the
correct continuous-representative identity underlying the finite
second-difference variation estimate, not a.e. resampling. -/
theorem tent_two_neighbor_sum (h t : ℝ) (ht : 0≤t) (hth : t≤h) :
    max (h-|t|) 0+max (h-|h-t|) 0=h := by
  rw [abs_of_nonneg ht,abs_of_nonneg (sub_nonneg.mpr hth),max_eq_left (sub_nonneg.mpr hth)]
  rw [max_eq_left]
  · ring
  · linarith

end Rate
end Bgs.CosetPlateauTransportConstituents

#print axioms Bgs.CosetPlateauTransportConstituents.high_gauge_recurrence
#print axioms Bgs.CosetPlateauTransportConstituents.high_modular_division
#print axioms Bgs.CosetPlateauTransportConstituents.arithmetic_interval_span
#print axioms Bgs.CosetPlateauTransportConstituents.rectangular_sample_count
#print axioms Bgs.CosetPlateauTransportConstituents.coset_chain_expansion
#print axioms Bgs.CosetPlateauTransportConstituents.coset_polynomial_support
#print axioms Bgs.CosetPlateauTransportConstituents.independent_linear_harmonic
#print axioms Bgs.CosetPlateauTransportConstituents.independent_harmonic_zero
#print axioms Bgs.CosetPlateauTransportConstituents.unit_phase_defect
#print axioms Bgs.CosetPlateauTransportConstituents.weighted_phase_defect
#print axioms Bgs.CosetPlateauTransportConstituents.plateau_single_defect
#print axioms Bgs.CosetPlateauTransportConstituents.unit_product_defect
#print axioms Bgs.CosetPlateauTransportConstituents.universal_inner_dual
#print axioms Bgs.CosetPlateauTransportConstituents.correlated_universal_dual_eval
#print axioms Bgs.CosetPlateauTransportConstituents.weighted_plateau_step
#print axioms Bgs.CosetPlateauTransportConstituents.weighted_fourier_recovery
#print axioms Bgs.CosetPlateauTransportConstituents.finite_unit_product_defect
#print axioms Bgs.CosetPlateauTransportConstituents.finite_wiener_plateau
#print axioms Bgs.CosetPlateauTransportConstituents.correlated_dual_bound
#print axioms Bgs.CosetPlateauTransportConstituents.mixed_monomial_bound
#print axioms Bgs.CosetPlateauTransportConstituents.cluster_linear_change
#print axioms Bgs.CosetPlateauTransportConstituents.tent_two_neighbor_sum

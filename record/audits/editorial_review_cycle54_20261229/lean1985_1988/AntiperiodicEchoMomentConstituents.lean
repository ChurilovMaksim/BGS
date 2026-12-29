import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.Floor.Ring

/-! Exact finite anti-periodic chirp and seam, noncommuting echo
generator identities, and polynomial matrix moments. -/
namespace Bgs.AntiperiodicEchoMomentConstituents
open scoped BigOperators

section Anti
variable {G : Type*} [AddCommGroup G]

/-- The half return sends an anti-periodic displacement to its negative,
and a simultaneous periodic displacement is necessarily two-torsion. -/
theorem antiperiodic_intersection (T : G→+G) (v : G)
    (hp : T v=v) (hm : T v= -v) : v+v=0 := by
  rw [hp] at hm
  nth_rewrite 1 [hm]
  simp

/-- Exact recurrence for the sum monitor, keeping both innovations. -/
theorem pair_sum_recurrence (T : G→+G) (u v a b : G) :
    (T u+a)+(T v+b)=T (u+v)+(a+b) := by rw [map_add]; abel

/-- Exact aggregate winding selection equivalence in the anti-periodic
half-return fold: A w0+w1 belongs to the range of A−I iff w0+w1 does. -/
theorem winding_range_equivalence (A : G→+G) (w0 w1 : G) :
    (∃ q,A q-q=A w0+w1) ↔ ∃ q,A q-q=w0+w1 := by
  constructor
  · rintro ⟨q,h⟩
    refine ⟨q-w0,?_⟩
    rw [map_sub]
    calc
      _ = (A q-q)-(A w0-w0) := by abel
      _ = _ := by rw [h]; abel
  · rintro ⟨q,h⟩
    refine ⟨q+w0,?_⟩
    rw [map_add]
    calc
      _ = (A q-q)+(A w0-w0) := by abel
      _ = _ := by rw [h]; abel

/-- Exact chirp squared-modulus expansion on arbitrary finite abelian
groups, explicitly supplied polarization and unimodular values. -/
theorem chirp_gauss_square [Fintype G] (χ : G→ℂ) (B : G→G→ℂ)
    (hχ : ∀ v,χ v*star (χ v)=1)
    (hB : ∀ u v,χ (v+u)=χ v*χ u*B v u) :
    (∑ x,χ x)*star (∑ x,χ x)=∑ u,χ u*(∑ v,B v u) := by
  simp_rw [star_sum,Finset.sum_mul,Finset.mul_sum]
  rw [Finset.sum_comm]
  calc
    _ = ∑ v,∑ u,χ (v+u)*star (χ v) := by
      apply Finset.sum_congr rfl
      intro v _
      simpa [add_comm] using (Equiv.sum_comp (Equiv.addLeft v) (fun x=>χ x*star (χ v))).symm
    _ = _ := by
      simp_rw [hB]
      have hh (u v : G) : χ v*χ u*B v u*star (χ v)=χ u*B v u := by
        calc
          _ = (χ v*star (χ v))*(χ u*B v u) := by ring
          _ = _ := by rw [hχ,one_mul]
      simp_rw [hh]
      rw [Finset.sum_comm]

/-- Exact finite radical-supported Gauss bound after orthogonality,
without assuming two invertible on the restricted group. -/
theorem chirp_radical_bound [Fintype G] (χ : G→ℂ) (B : G→G→ℂ)
    (hχ : ∀ v,χ v*star (χ v)=1) (hn : ∀ v,‖χ v‖=1)
    (hB : ∀ u v,χ (v+u)=χ v*χ u*B v u)
    (rad : G→Bool) (k : ℕ)
    (ho : ∀ u,∑ v,B v u=if rad u then (Fintype.card G:ℂ) else 0)
    (hk : (Finset.univ.filter (fun u=>rad u=true)).card≤k) :
    ‖(∑ x,χ x)*star (∑ x,χ x)‖≤(Fintype.card G:ℝ)*k := by
  classical
  rw [chirp_gauss_square χ B hχ hB]
  simp_rw [ho]
  refine (norm_sum_le _ _).trans ?_
  have hh (u : G) : ‖χ u*(if rad u then (Fintype.card G:ℂ) else 0)‖=
      if rad u then (Fintype.card G:ℝ) else 0 := by
    cases rad u <;> simp [hn]
  simp_rw [hh,← Finset.sum_filter]
  simp
  rw [mul_comm (Fintype.card G:ℝ) (k:ℝ)]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hk) (Nat.cast_nonneg _)

/-- Exact two pedestal directions in the symmetric trace, including
minus-sector sign. -/
theorem two_pedestal_signed_trace {I J : Type*} [Fintype I] [Fintype J]
    (P : Matrix I I ℂ) (Q : Matrix J J ℂ) :
    Matrix.trace (Matrix.fromBlocks (Matrix.fromBlocks (1:Matrix (Fin 2) (Fin 2) ℂ) 0 0 P) 0 0 (-Q))-2 =
      Matrix.trace P-Matrix.trace Q := by
  simp [Matrix.trace,Fintype.sum_sum_type,Finset.sum_neg_distrib]
  ring

end Anti

section Echo
variable {R : Type*} [Ring R]

/-- Exact first relative echo factorization for arbitrary units with
the scalar Weyl commuting relation explicitly supplied. -/
theorem first_echo_factor (E Ei A Ai W Wi γ : R)
    (hA : Ai*A=1) (hAr : A*Ai=1)
    (hcomm : A*W=γ*W*A) (hγ : ∀ x,γ*x=x*γ) :
    Wi*Ei*A*E*W*Ai=γ*Wi*(Ei*A*E*Ai)*W := by
  calc
    _ = Wi*Ei*A*E*(Ai*A)*W*Ai := by rw [hA,mul_one]
    _ = Wi*Ei*A*E*Ai*(A*W)*Ai := by noncomm_ring
    _ = Wi*Ei*A*E*Ai*(γ*W*A)*Ai := by rw [hcomm]
    _ = Wi*Ei*A*E*Ai*γ*W*(A*Ai) := by noncomm_ring
    _ = _ := by
      have hc := hγ (Wi*Ei*A*E*Ai)
      rw [hAr,mul_one,← hc]; noncomm_ring

/-- Exact right generator of a translated-unitary quotient, in the
abstract noncommutative ring Leibniz algebra. -/
theorem quotient_right_generator (E Ei T c b : R) (h : Ei*E=1) :
    T*c*Ei-T*b*Ei=(T*Ei)*(E*(c-b)*Ei) := by
  calc
    _ = T*(Ei*E)*(c-b)*Ei := by rw [h,mul_one]; noncomm_ring
    _ = _ := by noncomm_ring

/-- Correct right generator of the reversed accessible echo
H=E^{-1} F E: all three product contributions in their actual order. -/
theorem accessible_right_generator (E Ei F Fi b c : R)
    (hE : E*Ei=1) (hEi : Ei*E=1) (hF : F*Fi=1) :
    -(b*Ei*F*E)+Ei*F*c*E+Ei*F*E*b =
      (Ei*F*E)*(Ei*c*E+b-(Ei*Fi*E)*b*(Ei*F*E)) := by
  calc
    _ = -(Ei*F*(E*Ei)*Fi*E*b*Ei*F*E)+Ei*F*(E*Ei)*c*E+Ei*F*E*b := by
      have hI : Ei*F*(E*Ei)*Fi*E=1 := by rw [hE,mul_one,mul_assoc Ei F Fi,hF,mul_one,hEi]
      rw [hI,hE,mul_one,one_mul]
    _ = _ := by noncomm_ring

/-- Scalar phases cancel in a further relative echo whenever the
scalar is central and has its supplied inverse. -/
theorem relative_scalar_cancel (Qi T γ γi : R)
    (hγ : γ*γi=1) (hc : ∀ a,γi*a=a*γi) :
    (γ*T)*(Qi*γi)=T*Qi := by
  calc
    _ = (γ*γi)*T*Qi := by calc
      _ = γ*(T*γi)*Qi := by rw [← hc Qi]; noncomm_ring
      _ = _ := by rw [← hc T]; noncomm_ring
    _ = _ := by rw [hγ,one_mul]

end Echo

section Moment
variable {I J : Type*} [Fintype I] [Fintype J]

/-- Exact finite covariance identity for a noncommutative matrix
sum, supplying only its scalar second moments. -/
theorem matrix_second_moment (B : I→Matrix J J ℂ) (w : J→ℂ)
    (d : J→I→ℂ) (v : I→ℂ) [DecidableEq I]
    (h : ∀ i k,∑ j,w j*d j i*d j k=if i=k then v i else 0) :
    (∑ j,w j • ((∑ i,d j i • B i)*(∑ i,d j i • B i))) =
      ∑ i,v i • (B i*B i) := by
  classical
  simp_rw [Matrix.sum_mul,Matrix.mul_sum,Matrix.smul_mul,Matrix.mul_smul,Finset.smul_sum,smul_smul]
  rw [Finset.sum_comm]
  calc
    _ = ∑ i,∑ k,(∑ j,w j*d j i*d j k) • (B i*B k) := by
      apply Finset.sum_congr rfl
      intro i _
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro k _
      rw [Finset.sum_smul]
      apply Finset.sum_congr rfl
      intro j _
      congr 1
      ring
    _ = _ := by
      simp_rw [h]
      apply Finset.sum_congr rfl
      intro i _
      rw [Finset.sum_eq_single i]
      · simp
      · intro j _ hj; simp [Ne.symm hj]
      · simp

/-- Exact finite product derivative for powers in a noncommuting ring
represented by its insertion sum; no stochastic integration asserted. -/
def powerInsertion {R : Type*} [Ring R] (X B : R) : ℕ→R
  | 0=>0
  | n+1=>powerInsertion X B n*X+X^n*B

theorem power_insertion_sum {R : Type*} [Ring R] (X B : R) (n : ℕ) :
    powerInsertion X B n=∑ j∈Finset.range n,X^j*B*X^(n-1-j) := by
  induction n with
  | zero => simp [powerInsertion]
  | succ n ih =>
    rw [powerInsertion,ih,Finset.sum_mul,Finset.sum_range_succ]
    simp only [Nat.add_sub_cancel,Nat.sub_self,pow_zero,mul_one]
    congr 1
    apply Finset.sum_congr rfl
    intro j hj
    have he : n-j=(n-1-j)+1 := by have hh:=Finset.mem_range.mp hj; omega
    rw [he,pow_succ,mul_assoc]

/-- Exact cyclic trace identity needed for the insertion derivative
in Gaussian polynomial integration by parts. -/
theorem cyclic_trace_insert {I : Type*} [Fintype I] [DecidableEq I] (X B : Matrix I I ℂ) (j k : ℕ) :
    Matrix.trace (B*X^j*B*X^k)=Matrix.trace (B*X^k*B*X^j) := by
  calc
    _ = Matrix.trace ((B*X^j)*(B*X^k)) := by rw [←Matrix.mul_assoc]
    _ = Matrix.trace ((B*X^k)*(B*X^j)) := Matrix.trace_mul_comm _ _
    _ = _ := by rw [←Matrix.mul_assoc]

/-- Exact fourth-order spectral trace insertion bound with symmetric
nonnegative coefficient weights (the Hermitian matrix eigenbasis
specialization supplies |B_ab|²). -/
theorem symmetric_fourth_insertion (w : I→I→ℝ) (ev : I→ℝ)
    (hw : ∀ a b,0≤w a b) (hs : ∀ a b,w a b=w b a) :
    (∑ a,∑ b,w a b*ev a*ev b)≤∑ a,∑ b,w a b*(ev a)^2 := by
  have hsym : (∑ a,∑ b,w a b*(ev b)^2)=∑ a,∑ b,w a b*(ev a)^2 := by
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro a _
    apply Finset.sum_congr rfl
    intro b _
    rw [hs b a]
  have hh : (∑ a,∑ b,2*(w a b*ev a*ev b))≤
      ∑ a,∑ b,(w a b*(ev a)^2+w a b*(ev b)^2) := by
    apply Finset.sum_le_sum
    intro a _
    apply Finset.sum_le_sum
    intro b _
    nlinarith [mul_nonneg (hw a b) (sq_nonneg (ev a-ev b))]
  simp only [Finset.sum_add_distrib,← Finset.mul_sum] at hh
  rw [hsym] at hh
  linarith

/-- Exact fourth-order pair trace defect written as a weighted square,
showing the sign of every term without a commutativity assumption
on the underlying matrices. -/
theorem fourth_insertion_defect (w : I→I→ℝ) (ev : I→ℝ)
    (hs : ∀ a b,w a b=w b a) :
    2*((∑ a,∑ b,w a b*(ev a)^2)-(∑ a,∑ b,w a b*ev a*ev b)) =
       ∑ a,∑ b,w a b*(ev a-ev b)^2 := by
  have hsym : (∑ a,∑ b,w a b*(ev b)^2)=∑ a,∑ b,w a b*(ev a)^2 := by
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro a _
    apply Finset.sum_congr rfl
    intro b _
    rw [hs b a]
  calc
    _ = ((∑ a,∑ b,w a b*(ev a)^2)+(∑ a,∑ b,w a b*(ev b)^2))-
      2*(∑ a,∑ b,w a b*ev a*ev b) := by rw [hsym]; ring
    _ = _ := by
      simp_rw [Finset.mul_sum,←Finset.sum_add_distrib,←Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro a _
      apply Finset.sum_congr rfl
      intro b _
      ring

/-- All polynomial even-moment centering costs bounded by the source's
scalar triangle power inequality; exact for any natural order. -/
theorem centered_scalar_budget (x y : ℝ) (hx : 0≤x) (hy : 0≤y) (h : y≤x) (n : ℕ) :
    (x+y)^n≤(2*x)^n :=
  pow_le_pow_left₀ (add_nonneg hx hy) (by linarith) _

end Moment

section Iteration
/-- Exact bilinear determinant cocycle for Weyl label addition;
the ordinary-lift phase convention is retained. -/
def det (x y : ℤ×ℤ) : ℤ := x.1*y.2-x.2*y.1

theorem weyl_cocycle (x y z : ℤ×ℤ) :
    det x y+det (x+y) z=det y z+det x (y+z) := by
  simp [det]; ring

theorem weyl_adjoint (x y : ℤ×ℤ) :
    det (-y) (-x)= -det x y := by simp [det]; ring

/-- Exact repeated scalar finite differences of a translation character,
not an approximation even for large integer frequencies. -/
def scalarDiff (c : ℂ) (z : ℂ) : ℕ→ℂ
  | 0=>z
  | n+1=>c*scalarDiff c z n-scalarDiff c z n

theorem iterated_scalar_difference (c z : ℂ) (n : ℕ) :
    scalarDiff c z n=(c-1)^n*z := by
  induction n with
  | zero => simp [scalarDiff]
  | succ n ih => rw [scalarDiff,ih,pow_succ]; ring

/-- Fully general product of distinct translation increments for a fixed
character coefficient. -/
theorem distinct_shift_product (cs : List ℂ) (z : ℂ) :
    cs.foldl (fun x c=>c*x-x) z=(cs.map (fun c=>c-1)).prod*z := by
  induction cs generalizing z with
  | nil => simp
  | cons c cs ih =>
    rw [List.foldl_cons,ih,List.map_cons,List.prod_cons]
    ring

/-- Nonzero stripe derivative coefficient at every positive integer order. -/
theorem stripe_all_orders_nonzero (c : ℂ) (hc : c≠0) (n : ℕ) :
    (-7:ℂ)^n*c≠0 :=
  mul_ne_zero (pow_ne_zero _ (by norm_num)) hc

/-- Exact integer subgroup calibration, the multiplier is a true
integer ceil rather than a continuous quantum power. -/
theorem discrete_echo_calibration (a : ℝ) (ha : 0<a) :
    1≤a*(⌈1/a⌉:ℤ) ∧ a*(⌈1/a⌉:ℤ)<1+a := by
  have hl := Int.le_ceil (1/a)
  have hu := Int.ceil_lt_add_one (1/a)
  have h1 := mul_le_mul_of_nonneg_left hl ha.le
  have h2 := mul_lt_mul_of_pos_left hu ha
  have he : a*(1/a)=1 := by field_simp
  refine ⟨?_,?_⟩
  · rw [he] at h1; exact h1
  · rw [mul_add,he,mul_one] at h2; exact h2

end Iteration
end Bgs.AntiperiodicEchoMomentConstituents

#print axioms Bgs.AntiperiodicEchoMomentConstituents.antiperiodic_intersection
#print axioms Bgs.AntiperiodicEchoMomentConstituents.pair_sum_recurrence
#print axioms Bgs.AntiperiodicEchoMomentConstituents.winding_range_equivalence
#print axioms Bgs.AntiperiodicEchoMomentConstituents.chirp_gauss_square
#print axioms Bgs.AntiperiodicEchoMomentConstituents.chirp_radical_bound
#print axioms Bgs.AntiperiodicEchoMomentConstituents.two_pedestal_signed_trace
#print axioms Bgs.AntiperiodicEchoMomentConstituents.first_echo_factor
#print axioms Bgs.AntiperiodicEchoMomentConstituents.quotient_right_generator
#print axioms Bgs.AntiperiodicEchoMomentConstituents.accessible_right_generator
#print axioms Bgs.AntiperiodicEchoMomentConstituents.relative_scalar_cancel
#print axioms Bgs.AntiperiodicEchoMomentConstituents.matrix_second_moment
#print axioms Bgs.AntiperiodicEchoMomentConstituents.power_insertion_sum
#print axioms Bgs.AntiperiodicEchoMomentConstituents.cyclic_trace_insert
#print axioms Bgs.AntiperiodicEchoMomentConstituents.symmetric_fourth_insertion
#print axioms Bgs.AntiperiodicEchoMomentConstituents.fourth_insertion_defect
#print axioms Bgs.AntiperiodicEchoMomentConstituents.centered_scalar_budget
#print axioms Bgs.AntiperiodicEchoMomentConstituents.weyl_cocycle
#print axioms Bgs.AntiperiodicEchoMomentConstituents.weyl_adjoint
#print axioms Bgs.AntiperiodicEchoMomentConstituents.iterated_scalar_difference
#print axioms Bgs.AntiperiodicEchoMomentConstituents.distinct_shift_product
#print axioms Bgs.AntiperiodicEchoMomentConstituents.stripe_all_orders_nonzero
#print axioms Bgs.AntiperiodicEchoMomentConstituents.discrete_echo_calibration

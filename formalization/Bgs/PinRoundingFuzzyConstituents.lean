import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Kronecker
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Algebra.Order.Round
import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Complex.Basic
import Mathlib.Analysis.InnerProductSpace.Basic

/-! Finite synthetic scalar overwrite, nearby root-grid comparator,
and actual pure fuzzy-monitor algebra. No literal BGS inference. -/
namespace Bgs.PinRoundingFuzzyConstituents
open scoped BigOperators
open Matrix

section Overwrite
variable {X Y : Type*} [Fintype X] [DecidableEq X]

omit [DecidableEq X] in
/-- Scalar update at one carrier value changes any weighted sum by
exactly that point's contribution. -/
theorem single_point_weighted_delta {R : Type*} [CommRing R]
    (f g w : X → R) (x₀ : X) (h : ∀ x, x ≠ x₀ → g x = f x) :
    (∑ x, w x * g x) - (∑ x, w x * f x) =
     w x₀ * (g x₀ - f x₀) := by
  rw [← Finset.sum_sub_distrib]
  simp_rw [← mul_sub]
  rw [Finset.sum_eq_single x₀]
  · intro x _ hx; rw [h x hx, sub_self, mul_zero]
  · simp

omit [DecidableEq X] in
/-- At the zero mark the character is one at every frequency; hence
the exact synthetic Fourier overwrite is a constant coefficient shift. -/
theorem zero_mark_fourier_shift (f g : X → ℂ) (χ : X → Y → ℂ)
    (x₀ : X) (q : ℂ) (h : ∀ x, x ≠ x₀ → g x = f x) (hχ : ∀ y, χ x₀ y = 1)
    (y : Y) :
    q * (∑ x, χ x y * g x) - q * (∑ x, χ x y * f x) =
      q * (g x₀ - f x₀) := by
  rw [← mul_sub, single_point_weighted_delta f g _ x₀ h, hχ, one_mul]

/-- Two exchanged carrier values preserve every finite observable sum
exactly, through an arbitrary test of their complex values. -/
theorem swap_preserves_distribution {R : Type*} [AddCommMonoid R]
    (f : X → Y) (test : Y → R) (a b : X) :
    (∑ x, test (f (Equiv.swap a b x))) = ∑ x, test (f x) :=
  Equiv.sum_comp (Equiv.swap a b) (fun x => test (f x))

/-- Exact two-point Fourier shift from a distribution-preserving swap. -/
theorem swap_fourier_shift {R : Type*} [CommRing R]
    (f w : X → R) (a b : X) (hab : a ≠ b) :
    (∑ x, w x * f (Equiv.swap a b x)) - (∑ x, w x * f x) =
     (f b-f a)*(w a-w b) := by
  rw [← Finset.sum_sub_distrib]
  rw [← Finset.sum_erase_add _ _ (Finset.mem_univ a)]
  rw [← Finset.sum_erase_add _ _ (Finset.mem_erase.mpr ⟨Ne.symm hab, Finset.mem_univ b⟩)]
  have hzero : ∑ x ∈ (Finset.univ.erase a).erase b,
      (w x * f (Equiv.swap a b x) - w x * f x) = 0 := by
    apply Finset.sum_eq_zero
    intro x hx
    have hb := Finset.ne_of_mem_erase hx
    have ha := Finset.ne_of_mem_erase (Finset.mem_of_mem_erase hx)
    rw [Equiv.swap_apply_of_ne_of_ne ha hb, sub_self]
  rw [hzero, zero_add, Equiv.swap_apply_left, Equiv.swap_apply_right]
  ring

omit [DecidableEq X] in
/-- Uniform Fourier shift has exact change in total squared coefficient mass
of the perturbation itself (not total energy of the original vector). -/
theorem constant_shift_mass (δ : ℂ) :
    (∑ _x : X, ‖δ‖^2) = (Fintype.card X : ℝ)*‖δ‖^2 := by simp

omit [DecidableEq X] in
/-- Exact mixed scalar moment perturbation for arbitrary measure weights,
no conditional independence. -/
theorem scalar_point_moment_bound (f g : X → ℂ) (μ : X → ℝ)
    (χ : X → ℂ) (p q : ℕ) (x₀ : X) (N : ℝ)
    (_hN : 0 ≤ N) (hf : ∀ x, ‖f x‖ ≤ N) (hg : ∀ x, ‖g x‖ ≤ N)
    (h : ∀ x, x ≠ x₀ → g x = f x) (hμ : 0 ≤ μ x₀) (hχ : ‖χ x₀‖ ≤ 1) :
    ‖(∑ x, (μ x : ℂ)*χ x*(g x^p*(star (g x))^q)) -
      (∑ x, (μ x : ℂ)*χ x*(f x^p*(star (f x))^q))‖ ≤ 2*N^(p+q)*μ x₀ := by
  rw [single_point_weighted_delta (fun x => f x^p*(star (f x))^q)
    (fun x => g x^p*(star (g x))^q) (fun x => (μ x : ℂ)*χ x) x₀
    (fun x hx => by rw [h x hx])]
  have hm (v : X → ℂ) (hv : ∀ x, ‖v x‖ ≤ N) :
      ‖v x₀^p*(star (v x₀))^q‖ ≤ N^(p+q) := by
    rw [norm_mul, norm_pow, norm_pow, norm_star, ← pow_add]
    exact pow_le_pow_left₀ (norm_nonneg _) (hv x₀) _
  rw [norm_mul, norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg hμ]
  calc
    _ ≤ (μ x₀*1)*(‖g x₀^p*(star (g x₀))^q‖+‖f x₀^p*(star (f x₀))^q‖) := by
      exact mul_le_mul (mul_le_mul_of_nonneg_left hχ hμ) (norm_sub_le _ _) (norm_nonneg _) (by positivity)
    _ ≤ (μ x₀*1)*(N^(p+q)+N^(p+q)) := mul_le_mul_of_nonneg_left (add_le_add (hm g hg) (hm f hf)) (by positivity)
    _ = _ := by ring

end Overwrite

section Rounding
variable {I : Type*} [Fintype I] [DecidableEq I]

/-- The exact grid eigenvalues are roots of unity at the chosen clock. -/
theorem rounded_root (d : ℕ) (hd : d ≠ 0) (h : ℤ) :
    (Complex.exp ((h : ℂ)*(2*Real.pi*Complex.I)/(d : ℂ)))^d = 1 := by
  rw [← Complex.exp_nat_mul]
  have hd' : (d : ℂ) ≠ 0 := by exact_mod_cast hd
  have harg : (d:ℂ)*((h:ℂ)*(2*Real.pi*Complex.I)/(d:ℂ)) = (h:ℂ)*(2*Real.pi*Complex.I) := by
    field_simp
  rw [harg, Complex.exp_int_mul_two_pi_mul_I]

/-- Root-grid eigenvalues have exactly unit modulus at any positive clock. -/
theorem rounded_root_norm (d : ℕ) (hd : d ≠ 0) (h : ℤ) :
    ‖Complex.exp ((h : ℂ)*(2*Real.pi*Complex.I)/(d : ℂ))‖ = 1 := by
  have hp := congrArg norm (rounded_root d hd h)
  rw [norm_pow,norm_one] at hp
  exact (pow_eq_one_iff_of_nonneg (norm_nonneg _) hd).1 hp

/-- Simultaneous root-grid rounding in any invertible spectral basis
has exact periodic matrix power. -/
theorem spectral_grid_power (S T : Matrix I I ℂ) (hST : S*T=1) (hTS : T*S=1)
    (d : ℕ) (eig : I → ℂ) (heig : ∀ i, eig i^d=1) :
    (S * diagonal eig * T)^d = 1 := by
  have hpow (k : ℕ) : (S * diagonal eig * T)^k = S * (diagonal eig)^k * T := by
    induction k with
    | zero => simpa using hST.symm
    | succ k ih =>
      rw [pow_succ, ih, pow_succ]
      simp only [Matrix.mul_assoc]
      rw [← Matrix.mul_assoc T S, hTS, Matrix.one_mul]
  rw [hpow, Matrix.diagonal_pow]
  have he : eig^d = 1 := by funext i; simpa using heig i
  rw [he]
  change S * diagonal (fun _ : I => (1 : ℂ)) * T = 1
  rw [Matrix.diagonal_one, Matrix.mul_one, hST]

/-- Diagonal unit-modulus spectrum conjugated by an orthonormal spectral
basis gives a genuine unitary finite comparator. -/
theorem spectral_grid_unitary (S : Matrix I I ℂ) (hS : S*Sᴴ=1) (hT : Sᴴ*S=1)
    (eig : I → ℂ) (heig : ∀ i, ‖eig i‖=1) :
    (S*diagonal eig*Sᴴ)*(S*diagonal eig*Sᴴ)ᴴ=1 := by
  rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose,
    Matrix.diagonal_conjTranspose]
  have hD : diagonal eig * diagonal (star eig) = (1 : Matrix I I ℂ) := by
    rw [Matrix.diagonal_mul_diagonal]
    have h : (fun i => eig i * star (eig i)) = (fun _ : I => (1:ℂ)) := by
      funext i
      change eig i * (starRingEnd ℂ) (eig i) = 1
      rw [Complex.mul_conj', heig]
      norm_num
    change diagonal (fun i => eig i * star (eig i)) = 1
    rw [h,Matrix.diagonal_one]
  calc
    _ = S*diagonal eig*(Sᴴ*S)*diagonal (star eig)*Sᴴ := by simp only [Matrix.mul_assoc]
    _ = S*(diagonal eig*diagonal (star eig))*Sᴴ := by rw [hT,Matrix.mul_one,Matrix.mul_assoc S]
    _ = _ := by rw [hD,Matrix.mul_one,hS]

/-- Exact resonance at the grid clock gives trace equal to dimension. -/
theorem spectral_grid_resonance (S T : Matrix I I ℂ) (hST : S*T=1) (hTS : T*S=1)
    (d : ℕ) (h : I → ℤ) (hd : d ≠ 0) :
    trace ((S * diagonal (fun i => Complex.exp ((h i : ℂ)*(2*Real.pi*Complex.I)/(d : ℂ))) * T)^d) =
      (Fintype.card I : ℂ) := by
  rw [spectral_grid_power S T hST hTS d _ (fun i => rounded_root d hd (h i))]
  simp

/-- Positive weighted sum has at least the contribution of a chosen
exact resonance. -/
theorem nonnegative_resonance_lower {M : Type*} [Fintype M] [DecidableEq M]
    (w : M → ℝ) (F : M → ℂ) (m : M) (D : ℝ) (hD : 0 < D)
    (hw : ∀ x, 0 ≤ w x) (hm : ‖F m‖=D) :
    w m ≤ (∑ x, w x*‖F x‖^2)/D^2 := by
  apply (le_div_iff₀ (sq_pos_of_pos hD)).2
  rw [← hm]
  exact Finset.single_le_sum (f := fun x => w x*‖F x‖^2) (fun x _ => mul_nonneg (hw x) (sq_nonneg _)) (Finset.mem_univ m)

/-- The actual forbidden interval is missed by every positive grid difference
at any common origin, for spacing at least 2/3. -/
theorem rounded_lattice_forbidden (a x y : ℝ) (k : ℤ) (ha : 2/3 ≤ a)
    (hx : -1/24 < x ∧ x < 1/24) (hy : 7/24 < y ∧ y < 9/24) :
    y-x ≠ (k:ℝ)*a := by
  intro h
  by_cases hk : 1 ≤ k
  · have hk' : (1:ℝ) ≤ k := by exact_mod_cast hk
    have hh := mul_le_mul_of_nonneg_right hk' (by linarith : 0 ≤ a)
    linarith
  · have hk' : (k:ℝ) ≤ 0 := by exact_mod_cast (by omega : k ≤ 0)
    have hh := mul_nonpos_of_nonpos_of_nonneg hk' (by linarith : 0 ≤ a)
    linarith

/-- Explicit nearest grid angle, before any spectral basis is chosen. -/
theorem nearest_grid_angle (θ : ℝ) (d : ℕ) (hd : 0<d) :
    ∃ h : ℤ, |θ-(h:ℝ)*(2*Real.pi)/(d:ℝ)| ≤ Real.pi/(d:ℝ) := by
  let x : ℝ := θ*(d:ℝ)/(2*Real.pi)
  refine ⟨round x, ?_⟩
  have hd' : 0 < (d:ℝ) := by exact_mod_cast hd
  have hp := Real.pi_pos
  have hx : θ-(round x : ℝ)*(2*Real.pi)/(d:ℝ) =
      (x-(round x:ℝ))*(2*Real.pi/(d:ℝ)) := by
    dsimp [x]
    field_simp
  rw [hx,abs_mul,abs_of_pos (by positivity : 0 < 2*Real.pi/(d:ℝ))]
  calc
    _ ≤ (1/2)*(2*Real.pi/(d:ℝ)) :=
      mul_le_mul_of_nonneg_right (abs_sub_round x) (by positivity)
    _ = _ := by ring

end Rounding

section Sparse
/-- Actual finite independent no-mark pin probability exponential cap
for arbitrary background probabilities. -/
theorem sparse_pin_product {I : Type*} [Fintype I]
    (ε ν : I → ℝ) (u : ℝ) (hu : 0 ≤ u) (_hu' : u ≤ 1)
    (he : ∀ i, 0 ≤ ε i ∧ ε i ≤ 1) (hv : ∀ i, 0 ≤ ν i ∧ ν i ≤ 1) :
    (∏ j, ((1-ε j)*ν j+ε j*u)) ≤ Real.exp (-(1-u)*∑ j, ε j) := by
  rw [Finset.mul_sum, Real.exp_sum]
  apply Finset.prod_le_prod (s := Finset.univ)
  · intro j _
    exact add_nonneg (mul_nonneg (sub_nonneg.mpr (he j).2) (hv j).1) (mul_nonneg (he j).1 hu)
  · intro j _
    have h := mul_le_mul_of_nonneg_left (hv j).2 (sub_nonneg.mpr (he j).2)
    have hh := Real.add_one_le_exp (-(1-u)*ε j)
    linarith

/-- Conditional pin event may be entangled with latent selectors; only
its intersection mass is used, not independence after conditioning. -/
theorem conditioned_pin_cap {X : Type*} [Fintype X] [DecidableEq X]
    (μ : X → ℝ) (hμ : ∀ x, 0 ≤ μ x) (pin event : X → Bool)
    (p : ℝ) (hp : 0 < p) :
    (∑ x, if pin x && event x then μ x else 0)/p ≤
      (∑ x, if pin x then μ x else 0)/p := by
  apply (div_le_div_iff_of_pos_right hp).2
  apply Finset.sum_le_sum
  intro x _
  cases pin x <;> cases event x <;> simp [hμ x]

end Sparse

section Fuzzy
variable {R : Type*} [Ring R]

/-- Same-date commuting filters resolve into three disjoint idempotent
pieces, without imposing cross-date commutativity. -/
theorem commuting_filter_resolution (E P : R) (hE : E*E=E) (hP : P*P=P)
    (h : E*P=P*E) :
    let B := E*P
    let C := E-B
    let D := 1-E
    B+C+D=1 ∧ B*B=B ∧ C*C=C ∧ D*D=D ∧ B*C=0 ∧ C*B=0 ∧
      B*D=0 ∧ D*B=0 ∧ C*D=0 ∧ D*C=0 := by
  dsimp
  have hBB : (E*P)*(E*P)=E*P := by
    calc
      _ = E*(P*E)*P := by noncomm_ring
      _ = E*(E*P)*P := by rw [← h]
      _ = (E*E)*(P*P) := by noncomm_ring
      _ = _ := by rw [hE,hP]
  have hBE : E*P*E=E*P := by
    rw [mul_assoc, ← h, ← mul_assoc, hE]
  have hEB : E*(E*P)=E*P := by rw [← mul_assoc,hE]
  refine ⟨by abel,hBB,?_,?_,?_,?_,?_,?_,?_,?_⟩ <;>
    simp only [mul_sub,sub_mul,one_mul,mul_one,hBB,hBE,hEB,hE] <;> abel

/-- Soft factor acts exactly as prescribed on the invariant projection.
The same formula treats zero/nonzero affine residue and free dates. -/
theorem invariant_soft_factor {S : Type*} [CommSemiring S] [Algebra S R]
    (P V proj : R) (z : S) (b : Bool)
    (hv : V*proj=proj) (hp : P*proj=if b then 0 else proj) :
    (P+z • (1-P))*V*proj = (if b then z else 1) • proj := by
  rw [mul_assoc,hv,add_mul,Algebra.smul_mul_assoc,sub_mul,one_mul,hp]
  cases b <;> simp

/-- Actual invariant monomial for an arbitrary chronological sequence of
operators with the specified invariant actions, not requiring commutation
away from proj. -/
theorem invariant_calendar_monomial {S : Type*} [CommSemiring S] [Algebra S R]
    (proj : R) (z : S) {I : Type*} (T : I → R) (b : I → Bool)
    (h : ∀ i, T i * proj = (if b i then z else 1) • proj) (xs : List I) :
    (xs.map T).prod*proj = z^(xs.filter b).length • proj := by
  induction xs with
  | nil => simp
  | cons i xs ih =>
    simp only [List.map_cons,List.prod_cons,mul_assoc,ih,Algebra.mul_smul_comm,h,smul_smul]
    cases hb : b i <;> simp [hb, pow_succ]

/-- Trace decomposition with an arbitrary (not reducing) terminal seam
operator, after splitting by the invariant projection. -/
theorem invariant_trace_split {I : Type*} [Fintype I] [DecidableEq I]
    (C A proj : Matrix I I ℂ) (z : ℂ) (h : A*proj=z • proj) :
    trace (C*A) = z*trace (C*proj)+trace (C*A*(1-proj)) := by
  have hd : C*A = C*(A*proj)+C*A*(1-proj) := by
    rw [Matrix.mul_sub, Matrix.mul_one]
    simp only [Matrix.mul_assoc]
    abel
  conv_lhs => rw [hd,h,Matrix.mul_smul,trace_add,trace_smul]
  rfl

/-- Exact Gram projector idempotence for actual rectangular column map.
The inverse Gram condition is explicit. -/
theorem gram_projector_idempotent {I J : Type*} [Fintype I] [Fintype J]
    [DecidableEq I] [DecidableEq J] (U : Matrix I J ℂ) (Ginv : Matrix J J ℂ)
    (h : Ginv*(Uᴴ*U)=1) :
    (U*Ginv*Uᴴ)*(U*Ginv*Uᴴ) = U*Ginv*Uᴴ := by
  calc
    _ = U*(Ginv*(Uᴴ*U))*Ginv*Uᴴ := by simp only [Matrix.mul_assoc]
    _ = _ := by rw [h, Matrix.mul_one]

/-- Finite trace of arbitrary terminal seam times the Gram projector. -/
theorem gram_trace_coefficient {I J : Type*} [Fintype I] [Fintype J]
    [DecidableEq I] [DecidableEq J] (U : Matrix I J ℂ) (Ginv : Matrix J J ℂ)
    (C : Matrix I I ℂ) :
    trace (C*(U*Ginv*Uᴴ)) = trace (Ginv*(Uᴴ*C*U)) := by
  calc
    _ = trace ((C*U)*(Ginv*Uᴴ)) := by simp only [Matrix.mul_assoc]
    _ = trace ((Ginv*Uᴴ)*(C*U)) := Matrix.trace_mul_comm _ _
    _ = _ := by simp only [Matrix.mul_assoc]

end Fuzzy

section Hilbert
open scoped InnerProductSpace
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

private theorem orthogonal_pow_two (x y : H) (h : ⟪x,y⟫_ℂ=0) :
    ‖x+y‖^2=‖x‖^2+‖y‖^2 := by
  simpa only [pow_two] using norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero x y h

/-- True Hilbert-space soft loss: keep one orthogonal component, attenuate
the second by arbitrary complex phase, discard the third. -/
theorem orthogonal_soft_loss (b c d : H) (z : ℂ) (r : ℝ)
    (hbc : ⟪b,c⟫_ℂ=0) (hbd : ⟪b,d⟫_ℂ=0) (hcd : ⟪c,d⟫_ℂ=0)
    (_hr : 0 ≤ r) (_hr1 : r ≤ 1) (hz : ‖z‖ ≤ r) :
    (1-r^2)*‖c+d‖^2 ≤ ‖b+c+d‖^2-‖b+z • c‖^2 := by
  have h₁ : ⟪b+c,d⟫_ℂ=0 := by simp [inner_add_left,hbd,hcd]
  have h₂ : ⟪b,z • c⟫_ℂ=0 := by simp [inner_smul_right,hbc]
  rw [orthogonal_pow_two _ _ hcd,
      orthogonal_pow_two _ _ h₁,
      orthogonal_pow_two _ _ hbc,
      orthogonal_pow_two _ _ h₂,
      norm_smul, mul_pow]
  have hs : ‖z‖^2 ≤ r^2 := pow_le_pow_left₀ (norm_nonneg _) hz _
  nlinarith [mul_nonneg (sub_nonneg.mpr hs) (sq_nonneg ‖c‖),
    mul_nonneg (sq_nonneg r) (sq_nonneg ‖d‖)]

/-- True hard-versus-soft displacement bound for two orthogonal remaining
components. No dimension factor appears. -/
theorem orthogonal_hard_soft_distance (p c : H) (z : ℂ)
    (hpc : ⟪p,c⟫_ℂ=0) (hz : ‖z‖ ≤ 1) :
    ‖-p+z • c‖^2 ≤ ‖p+c‖^2 := by
  have h : ⟪-p,z • c⟫_ℂ=0 := by simp [inner_neg_left,inner_smul_right,hpc]
  rw [orthogonal_pow_two _ _ h,
    orthogonal_pow_two _ _ hpc, norm_neg, norm_smul, mul_pow]
  have hs : ‖z‖^2 ≤ 1 := by simpa using pow_le_pow_left₀ (norm_nonneg _) hz 2
  nlinarith [mul_nonneg (sub_nonneg.mpr hs) (sq_nonneg ‖c‖)]

end Hilbert
end Bgs.PinRoundingFuzzyConstituents

#print axioms Bgs.PinRoundingFuzzyConstituents.single_point_weighted_delta
#print axioms Bgs.PinRoundingFuzzyConstituents.zero_mark_fourier_shift
#print axioms Bgs.PinRoundingFuzzyConstituents.swap_preserves_distribution
#print axioms Bgs.PinRoundingFuzzyConstituents.swap_fourier_shift
#print axioms Bgs.PinRoundingFuzzyConstituents.constant_shift_mass
#print axioms Bgs.PinRoundingFuzzyConstituents.scalar_point_moment_bound
#print axioms Bgs.PinRoundingFuzzyConstituents.rounded_root
#print axioms Bgs.PinRoundingFuzzyConstituents.rounded_root_norm
#print axioms Bgs.PinRoundingFuzzyConstituents.spectral_grid_power
#print axioms Bgs.PinRoundingFuzzyConstituents.spectral_grid_unitary
#print axioms Bgs.PinRoundingFuzzyConstituents.spectral_grid_resonance
#print axioms Bgs.PinRoundingFuzzyConstituents.nonnegative_resonance_lower
#print axioms Bgs.PinRoundingFuzzyConstituents.rounded_lattice_forbidden
#print axioms Bgs.PinRoundingFuzzyConstituents.nearest_grid_angle
#print axioms Bgs.PinRoundingFuzzyConstituents.sparse_pin_product
#print axioms Bgs.PinRoundingFuzzyConstituents.conditioned_pin_cap
#print axioms Bgs.PinRoundingFuzzyConstituents.commuting_filter_resolution
#print axioms Bgs.PinRoundingFuzzyConstituents.invariant_soft_factor
#print axioms Bgs.PinRoundingFuzzyConstituents.invariant_calendar_monomial
#print axioms Bgs.PinRoundingFuzzyConstituents.invariant_trace_split
#print axioms Bgs.PinRoundingFuzzyConstituents.gram_projector_idempotent
#print axioms Bgs.PinRoundingFuzzyConstituents.gram_trace_coefficient
#print axioms Bgs.PinRoundingFuzzyConstituents.orthogonal_soft_loss
#print axioms Bgs.PinRoundingFuzzyConstituents.orthogonal_hard_soft_distance

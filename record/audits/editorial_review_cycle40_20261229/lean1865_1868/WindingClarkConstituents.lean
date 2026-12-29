import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Finite general constituents of TRACE1865–1868: exact cyclic
stair-graph endpoint algebra, centered moments, finite inverse-branch covariance,
winding interpolation, bounded mass transport, harmonic repeat convolution,
and the exact complex Clark half-plane identity. No native or asymptotic BGS
conclusion is claimed, and continuum Fourier/measure-theoretic passage is separate. -/
open scoped BigOperators
open Finset
namespace Bgs.WindingClarkConstituents

/-- Finite cyclic telescope, without a restriction on repeated endpoints. -/
theorem cyclic_telescope (f : ℕ → ℝ) (n : ℕ) :
    ∑ j ∈ range n, (f (j+1)-f j) = f n-f 0 := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ,ih]; ring

/-- Exact signed staircase graph law at the level of primitive endpoint evaluations.
Its hypotheses are the cyclic graph closure; analytic integration of the given
test primitive is outside this finite algebraic statement. -/
theorem staircase_graph_primitive (a b : ℕ → ℝ) (G : ℝ → ℝ) (n : ℕ)
    (h : a n=a 0) :
    ∑ j ∈ range n, (G (b j)-G (a (j+1))) =
      ∑ j ∈ range n, (G (b j)-G (a j)) := by
  have hh := cyclic_telescope (fun j => G (a j)) n
  simp only [h,sub_self] at hh
  rw [sum_sub_distrib] at hh
  rw [sum_sub_distrib,sum_sub_distrib]
  linarith

/-- Actual native finite stair-graph coordinates for sorted labels x_j,
including repeated atoms and a seam. Every vertical segment has exactly unit length,
and every following downward segment has its actual interparticle length. -/
theorem staircase_actual_segments (n : ℕ) (x : ℕ → ℝ) (c : ℝ)
    (hper : x n=x 0+n) (hsort : ∀ j < n, x j ≤ x (j+1)) :
    let a := fun j : ℕ => (j:ℝ)-x j-c
    let b := fun j : ℕ => (j:ℝ)+1-x j-c
    a n=a 0 ∧ ∀ j < n, b j-a j=1 ∧ b j-a (j+1)=x (j+1)-x j ∧ a (j+1)≤b j := by
  dsimp only
  constructor
  · rw [hper, Nat.cast_zero]
    ring
  · intro j hj
    push_cast
    refine ⟨by ring,by ring,?_⟩
    linarith [hsort j hj]

/-- The exact algebraic graph law for actual ordered lifts. Neither positivity
of gaps nor distinct labels are needed for this endpoint identity. -/
theorem staircase_actual_graph (n : ℕ) (x : ℕ → ℝ) (c : ℝ) (G : ℝ → ℝ)
    (hper : x n=x 0+n) :
    ∑ j ∈ range n, (G ((j:ℝ)+1-x j-c)-G (((j+1:ℕ):ℝ)-x (j+1)-c)) =
      ∑ j ∈ range n, (G ((j:ℝ)+1-x j-c)-G ((j:ℝ)-x j-c)) := by
  exact staircase_graph_primitive (fun j => (j:ℝ)-x j-c) (fun j => (j:ℝ)+1-x j-c) G n (by simp only [hper,Nat.cast_zero]; ring)

/-- Exact finite sum of unfolded label midpoints. -/
theorem midpoint_sum (n : ℕ) : ∑ j ∈ range n, ((j:ℝ)+1/2) = (n:ℝ)^2/2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, Nat.cast_succ]
    ring

/-- Mean of actual staircase from the finite label formula. -/
noncomputable def staircaseCenter (n : ℕ) (x : ℕ → ℝ) : ℝ :=
  (n:ℝ)/2-(∑ j ∈ range n, x j)/n

noncomputable def centeredOffset (n : ℕ) (x : ℕ → ℝ) (j : ℕ) : ℝ :=
  (j:ℝ)+1/2-x j-staircaseCenter n x

theorem centeredOffset_sum (n : ℕ) (x : ℕ → ℝ) (hn : 0 < n) :
    ∑ j ∈ range n, centeredOffset n x j=0 := by
  have hn' : (n:ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hn)
  unfold centeredOffset staircaseCenter
  rw [sum_sub_distrib,sum_sub_distrib,sum_const,nsmul_eq_mul,card_range,midpoint_sum]
  field_simp
  ring

/-- Exact primitive endpoint for the second power on each unit jump. -/
theorem jump_second (d : ℝ) : ((d+1/2)^3-(d-1/2)^3)/3=d^2+1/12 := by ring

/-- Exact primitive endpoint for the first power on each unit jump. -/
theorem jump_first (d : ℝ) : ((d+1/2)^2-(d-1/2)^2)/2=d := by ring

/-- Finite exact centered sawtooth first-moment law: graph integral primitive
evaluation (for G(v)=v²/2) gives identically zero after the actual center is used. -/
theorem staircase_centered_first (n : ℕ) (x : ℕ → ℝ) (hn : 0 < n)
    (hper : x n=x 0+n) :
    ∑ j ∈ range n, (((j:ℝ)+1-x j-staircaseCenter n x)^2-
      (((j+1:ℕ):ℝ)-x (j+1)-staircaseCenter n x)^2)/2 = 0 := by
  have h := staircase_actual_graph n x (staircaseCenter n x) (fun v => v^2/2) hper
  have he₁ : ∑ j ∈ range n, (((j:ℝ)+1-x j-staircaseCenter n x)^2-
      (((j+1:ℕ):ℝ)-x (j+1)-staircaseCenter n x)^2)/2 =
      ∑ j ∈ range n, (((j:ℝ)+1-x j-staircaseCenter n x)^2/2-
      (((j+1:ℕ):ℝ)-x (j+1)-staircaseCenter n x)^2/2) := by
    apply sum_congr rfl; intro j hj; ring
  rw [he₁,h]
  calc
    ∑ j ∈ range n, (((j:ℝ)+1-x j-staircaseCenter n x)^2/2-
      ((j:ℝ)-x j-staircaseCenter n x)^2/2) = ∑ j ∈ range n, centeredOffset n x j := by
      apply sum_congr rfl
      intro j hj
      unfold centeredOffset
      ring
    _ = 0 := centeredOffset_sum n x hn

/-- Actual finite cyclic second-moment law, with the exact 1/12 shift from the
unit jumps. This is the primitive evaluation identity; passage to continuous
distribution and Fourier Parseval remains a separate analytic step. -/
theorem staircase_centered_second (n : ℕ) (x : ℕ → ℝ) (hn : 0 < n)
    (hper : x n=x 0+n) :
    (∑ j ∈ range n, (((j:ℝ)+1-x j-staircaseCenter n x)^3-
      (((j+1:ℕ):ℝ)-x (j+1)-staircaseCenter n x)^3)/3)/n =
      (∑ j ∈ range n, (centeredOffset n x j)^2)/n+1/12 := by
  have hn' : (n:ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hn)
  have h := staircase_actual_graph n x (staircaseCenter n x) (fun v => v^3/3) hper
  have he₁ : ∑ j ∈ range n, (((j:ℝ)+1-x j-staircaseCenter n x)^3-
      (((j+1:ℕ):ℝ)-x (j+1)-staircaseCenter n x)^3)/3 =
      ∑ j ∈ range n, (((j:ℝ)+1-x j-staircaseCenter n x)^3/3-
      (((j+1:ℕ):ℝ)-x (j+1)-staircaseCenter n x)^3/3) := by
    apply sum_congr rfl; intro j hj; ring
  rw [he₁,h]
  have he₂ : ∑ j ∈ range n, (((j:ℝ)+1-x j-staircaseCenter n x)^3/3-
      ((j:ℝ)-x j-staircaseCenter n x)^3/3) =
      ∑ j ∈ range n, ((centeredOffset n x j)^2+1/12) := by
    apply sum_congr rfl
    intro j hj
    unfold centeredOffset
    ring
  rw [he₂,sum_add_distrib,sum_const,nsmul_eq_mul,card_range]
  field_simp

/-- Vanishing centered squared displacement forces every label to lie on
the corresponding shifted clock in the chosen real lift. -/
theorem centered_clock_rigidity (n : ℕ) (x : ℕ → ℝ)
    (h : ∑ j ∈ range n, (centeredOffset n x j)^2=0) :
    ∀ j < n, x j=(j:ℝ)+1/2-staircaseCenter n x := by
  intro j hj
  have hh : (centeredOffset n x j)^2 ≤ ∑ i ∈ range n, (centeredOffset n x i)^2 :=
    single_le_sum (fun i _ => sq_nonneg _) (mem_range.mpr hj)
  rw [h] at hh
  have hz : centeredOffset n x j=0 := by nlinarith [sq_nonneg (centeredOffset n x j)]
  unfold centeredOffset at hz
  linarith

/-- Exact pointwise tangent inequality for the logarithmic interpolation. -/
theorem log_tangent (s u : ℝ) (hs : 0 ≤ s) (hu : 0 ≤ u) :
    Real.log (2+s) ≤ Real.log (2+u)+s/(2+u)-u/(2+u) := by
  have hs' : 0 < 2+s := by positivity
  have hu' : 0 < 2+u := by positivity
  have h := Real.log_le_sub_one_of_pos (div_pos hs' hu')
  rw [Real.log_div (ne_of_gt hs') (ne_of_gt hu')] at h
  have he : (2+s)/(2+u)-1=s/(2+u)-u/(2+u) := by field_simp; ring
  rw [he] at h
  linarith

/-- Finite mean of nonnegative matched distances controlled by their genuine
second moment. No uniform maximum displacement hypothesis. -/
theorem rms_first (n : ℕ) (s : ℕ → ℝ) (u : ℝ) (hu : 0 ≤ u)
    (hs : ∀ j ∈ range n, 0 ≤ s j)
    (hS : ∑ j ∈ range n, (s j)^2 ≤ (n:ℝ)*u^2) :
    ∑ j ∈ range n, s j ≤ (n:ℝ)*u := by
  have hC := Finset.sum_mul_sq_le_sq_mul_sq (range n) (fun _ => (1:ℝ)) s
  simp only [one_mul,one_pow,sum_const,card_range,nsmul_eq_mul,mul_one] at hC
  have hn : 0 ≤ (n:ℝ) := Nat.cast_nonneg _
  have hC' := le_trans hC (mul_le_mul_of_nonneg_left hS hn)
  have hpos := sum_nonneg hs
  have hpos' := mul_nonneg hn hu
  nlinarith

/-- Finite interpolation at second moment control. The common tangent point u
yields a bound of exactly u(2+log(2+u)); the quadratic branch remains available. -/
theorem finite_winding_interpolation (n : ℕ) (s : ℕ → ℝ) (u : ℝ) (hu : 0 ≤ u)
    (hs : ∀ j ∈ range n, 0 ≤ s j)
    (hS : ∑ j ∈ range n, (s j)^2 ≤ (n:ℝ)*u^2) :
    ∑ j ∈ range n, min ((s j)^2) (s j*(1+Real.log (2+s j))) ≤
      min ((n:ℝ)*u^2) ((n:ℝ)*u*(2+Real.log (2+u))) := by
  have hs1 := rms_first n s u hu hs hS
  have hlog : 0 ≤ Real.log (2+u) := Real.log_nonneg (by linarith)
  have hden : 0 < 2+u := by positivity
  have hquad : ∑ j ∈ range n, min ((s j)^2) (s j*(1+Real.log (2+s j))) ≤ (n:ℝ)*u^2 :=
    le_trans (sum_le_sum (fun j _ => min_le_left _ _)) hS
  apply le_min hquad
  calc
    ∑ j ∈ range n, min ((s j)^2) (s j*(1+Real.log (2+s j))) ≤
      ∑ j ∈ range n, s j*(1+Real.log (2+s j)) := sum_le_sum (fun j _ => min_le_right _ _)
    _ ≤ ∑ j ∈ range n, (s j*(1+Real.log (2+u)) + (s j)^2/(2+u)) := by
      apply sum_le_sum
      intro j hj
      have ht := log_tangent (s j) u (hs j hj) hu
      have ht' : Real.log (2+s j) ≤ Real.log (2+u)+s j/(2+u) := by
        linarith [div_nonneg hu hden.le]
      have hm := mul_le_mul_of_nonneg_left (add_le_add_left ht' 1) (hs j hj)
      calc
        s j*(1+Real.log (2+s j)) ≤ s j*(1+(Real.log (2+u)+s j/(2+u))) := by simpa [add_comm] using hm
        _ = s j*(1+Real.log (2+u))+(s j)^2/(2+u) := by ring
    _ = (∑ j ∈ range n, s j)*(1+Real.log (2+u)) +
      (∑ j ∈ range n, (s j)^2)/(2+u) := by rw [sum_add_distrib, ← sum_mul, sum_div]
    _ ≤ ((n:ℝ)*u)*(1+Real.log (2+u)) + ((n:ℝ)*u^2)/(2+u) :=
      add_le_add (mul_le_mul_of_nonneg_right hs1 (by linarith))
        (div_le_div_of_nonneg_right hS hden.le)
    _ ≤ (n:ℝ)*u*(2+Real.log (2+u)) := by
      have hn : 0 ≤ (n:ℝ) := Nat.cast_nonneg _
      have hb : (n:ℝ)*u^2/(2+u) ≤ (n:ℝ)*u := by
        apply (div_le_iff₀ hden).mpr
        nlinarith [mul_nonneg hn hu]
      linarith

/-- Exact weighted inverse-clock moment transfer after centering and distance
bounds supplied by a positive monotone change of clock. -/
theorem inverse_clock_moment {ι : Type*} (S : Finset ι) (s d : ι → ℝ)
    (c C T : ℝ) (hc : 0 < c)
    (hs : ∀ j ∈ S, 0 ≤ s j)
    (hd : ∀ j ∈ S, c*s j ≤ |d j|)
    (hT : ∑ j ∈ S, (d j)^2 ≤ C*T) :
    ∑ j ∈ S, (s j)^2 ≤ C*T/c^2 := by
  apply (le_div_iff₀ (sq_pos_of_pos hc)).mpr
  calc
    (∑ j ∈ S, (s j)^2)*c^2 = ∑ j ∈ S, (c*s j)^2 := by rw [sum_mul]; apply sum_congr rfl; intro j hj; ring
    _ ≤ ∑ j ∈ S, (d j)^2 := sum_le_sum (fun j hj => by
      have hcd : 0 ≤ c*s j := mul_nonneg hc.le (hs j hj)
      have h := hd j hj
      nlinarith [sq_abs (d j),mul_nonneg (sub_nonneg.mpr h) (add_nonneg (abs_nonneg (d j)) hcd)])
    _ ≤ C*T := hT

/-- Positive finite bandlimited density from the actual complex triangle cap.
The finite modes may be arbitrary phase factors of modulus at most one. -/
theorem positive_bandlimited_density {ι : Type*} (S : Finset ι) (p χ : ι → ℂ)
    (N c : ℝ) (hN : 0 < N) (_hc : 0 < c)
    (hχ : ∀ i ∈ S, ‖χ i‖ ≤ 1)
    (hcap : 2*∑ i ∈ S, ‖p i‖ ≤ (1-c)*N) :
    c ≤ 1+(2/N)*(∑ i ∈ S, p i*χ i).re ∧
    1+(2/N)*(∑ i ∈ S, p i*χ i).re ≤ 2-c := by
  have hsum : ‖∑ i ∈ S, p i*χ i‖ ≤ ∑ i ∈ S, ‖p i‖ := by
    calc
      ‖∑ i ∈ S, p i*χ i‖ ≤ ∑ i ∈ S, ‖p i*χ i‖ := norm_sum_le _ _
      _ ≤ ∑ i ∈ S, ‖p i‖ := sum_le_sum (fun i hi => by rw [norm_mul]; nlinarith [norm_nonneg (p i),hχ i hi,mul_nonneg (norm_nonneg (p i)) (sub_nonneg.mpr (hχ i hi))])
  have hre := Complex.abs_re_le_norm (∑ i ∈ S, p i*χ i)
  have hneg : -(∑ i ∈ S, ‖p i‖) ≤ (∑ i ∈ S, p i*χ i).re := by linarith [neg_abs_le (∑ i ∈ S, p i*χ i).re]
  have hpos : (∑ i ∈ S, p i*χ i).re ≤ ∑ i ∈ S, ‖p i‖ := le_trans (le_abs_self _) (le_trans hre hsum)
  have h1 : (2/N)*(∑ i ∈ S, ‖p i‖) ≤ 1-c := by
    rw [show (2/N)*(∑ i ∈ S, ‖p i‖) = (2*∑ i ∈ S, ‖p i‖)/N by ring]
    exact (div_le_iff₀ hN).mpr hcap
  have h2 := mul_le_mul_of_nonneg_left hpos (show 0 ≤ 2/N by positivity)
  have h3 := mul_le_mul_of_nonneg_left hneg (show 0 ≤ 2/N by positivity)
  exact ⟨by linarith,by linarith⟩

/-- Exact finite average over q inverse branches of the nested clock, retaining
the shared-origin covariance rather than treating two clocks independently. -/
theorem inverse_branch_mean (q : ℕ) (hq : 0 < q) (v : ℝ) :
    (∑ j ∈ range q, (((j:ℝ)+v)/q-1/2))/q = (v-1/2)/q := by
  have hq' : (q:ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hq
  have he : ∑ j ∈ range q, (j:ℝ) = (q:ℝ)^2/2-(q:ℝ)/2 := by
    have h := midpoint_sum q
    rw [sum_add_distrib,sum_const,nsmul_eq_mul,card_range] at h
    linarith
  rw [sum_sub_distrib,sum_const,nsmul_eq_mul,card_range,← sum_div,sum_add_distrib,sum_const,nsmul_eq_mul,card_range,he]
  field_simp
  ring

/-- Pointwise product average of nested sawtooth branches. The v dependence is
retained exactly; the actual continuum covariance comes from integrating this
quadratic over one full inverse-branch cell. -/
theorem inverse_branch_product (q : ℕ) (hq : 0 < q) (v : ℝ) :
    (∑ j ∈ range q, ((((j:ℝ)+v)/q-1/2)*(v-1/2)))/q = (v-1/2)^2/q := by
  rw [← sum_mul]
  have h := inverse_branch_mean q hq v
  calc
    (∑ j ∈ range q, (((j:ℝ)+v)/q-1/2))*(v-1/2)/q =
      ((∑ j ∈ range q, (((j:ℝ)+v)/q-1/2))/q)*(v-1/2) := by ring
    _ = _ := by rw [h]; ring

/-- Exact integral primitive increment of the branch covariance quadratic.
Combined with the pointwise branch identity this gives the finite covariance
constant 1/(12q), without introducing independent-clock averaging. -/
theorem covariance_primitive (q : ℕ) :
    ((1:ℝ)^3/3-(1:ℝ)^2/2+1/4-(0^3/3-(0:ℝ)^2/2+0/4))/q = 1/(12*(q:ℝ)) := by
  ring

/-- Exact reflection of lag indices on a finite row. -/
theorem reverse_lag_sum (n : ℕ) (r : ℝ) :
    ∑ i ∈ range n, r^(n-i) = ∑ i ∈ range n, r^(i+1) := by
  calc
    ∑ i ∈ range n, r^(n-i) = ∑ i ∈ range n, r^((n-1-i)+1) := by
      apply sum_congr rfl
      intro i hi
      have hi' := mem_range.mp hi
      rw [show n-i=n-1-i+1 by omega]
    _ = _ := sum_range_reflect (fun i => r^(i+1)) n

/-- A finite Toeplitz covariance sum with actual common-origin correlations.
The diagonal is included once and the two ordered off-diagonal rays explicitly. -/
theorem toeplitz_covariance_sum (n : ℕ) (r : ℝ) :
    ∑ i ∈ range n, ∑ j ∈ range n, r^(i-j+(j-i)) =
      2*∑ d ∈ range n, (((n:ℝ)-(d:ℝ))*r^d)-(n:ℝ) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hnew : (∑ i ∈ range (n+1), ∑ j ∈ range (n+1), r^(i-j+(j-i))) =
        (∑ i ∈ range n, ∑ j ∈ range n, r^(i-j+(j-i))) + 1 +
          2*(∑ i ∈ range n, r^(i+1)) := by
      rw [sum_range_succ]
      have hinner : ∀ i : ℕ, ∑ j ∈ range (n+1), r^(i-j+(j-i)) =
          (∑ j ∈ range n, r^(i-j+(j-i)))+r^(i-n+(n-i)) := fun i => sum_range_succ _ _
      simp_rw [hinner]
      rw [sum_add_distrib]
      have hleft : ∑ i ∈ range n, r^(i-n+(n-i)) = ∑ i ∈ range n, r^(n-i) := by
        apply sum_congr rfl
        intro i hi
        rw [Nat.sub_eq_zero_of_le (mem_range.mp hi).le,zero_add]
      have hright : ∑ j ∈ range n, r^(n-j+(j-n)) = ∑ j ∈ range n, r^(n-j) := by
        apply sum_congr rfl
        intro j hj
        rw [Nat.sub_eq_zero_of_le (mem_range.mp hj).le,add_zero]
      rw [hleft,hright,reverse_lag_sum]
      simp only [Nat.sub_self,add_zero,pow_zero]
      ring
    rw [hnew,ih]
    have hsum : (∑ d ∈ range (n+1), (((n+1:ℕ):ℝ)-(d:ℝ))*r^d) =
        (∑ d ∈ range n, (((n:ℝ)-(d:ℝ))*r^d)) +
        1+∑ i ∈ range n, r^(i+1) := by
      rw [sum_range_succ (fun d => (((n+1:ℕ):ℝ)-(d:ℝ))*r^d) n]
      push_cast
      have h1 : (∑ d ∈ range n, (((n:ℝ)+1)-(d:ℝ))*r^d) =
        (∑ d ∈ range n, (((n:ℝ)-(d:ℝ))*r^d)) + ∑ d ∈ range n, r^d := by
        rw [← sum_add_distrib]
        apply sum_congr rfl
        intro i hi
        ring
      rw [h1]
      have h2 : (∑ d ∈ range n, r^d)+r^n = 1+∑ d ∈ range n, r^(d+1) := by
        rw [← sum_range_succ (fun d => r^d) n, sum_range_succ' (fun d => r^d) n, pow_zero]
        ring
      linarith
    rw [hsum,Nat.cast_succ]
    ring

/-- Real tail threshold inequality, including the precise doubled cutoff.
The earlier integer guard becomes a genuine arbitrary real displacement lemma. -/
noncomputable def tailCost (L s : ℝ) : ℝ := if L<s then s else 0

theorem tail_two_legs (L a b s : ℝ) (hL : 0 ≤ L) (_ha : 0 ≤ a) (_hb : 0 ≤ b)
    (_hs : 0 ≤ s) (hab : s ≤ a+b) :
    tailCost (2*L) s ≤ 2*tailCost L a+2*tailCost L b := by
  unfold tailCost
  by_cases h : 2*L<s
  · by_cases hA : L<a <;> by_cases hB : L<b <;> simp [h,hA,hB] <;> linarith
  · by_cases hA : L<a <;> by_cases hB : L<b <;> simp [h,hA,hB] <;> linarith

theorem tail_excess (A s : ℝ) (_hs : 0 ≤ s) :
    tailCost (2*A) s ≤ 2*max 0 (s-A) := by
  unfold tailCost
  by_cases h : 2*A<s
  · rw [if_pos h]
    linarith [le_max_right 0 (s-A)]
  · rw [if_neg h]
    linarith [le_max_left 0 (s-A)]

/-- The zero-mean finite flux recentering estimate, not a phase-dependent choice.
If the excess tail of a shifted array costs at most n e, the additive constant
is bounded by 4L+e and the excess of the centered array transfers exactly. -/
theorem finite_flux_center (n : ℕ) (f : ℕ → ℝ) (c L e : ℝ) (hn : 0 < n)
    (_hL : 0 ≤ L) (_he : 0 ≤ e) (hmean : ∑ j ∈ range n, f j=0)
    (hcost : ∑ j ∈ range n, max 0 (|f j+c|-4*L) ≤ (n:ℝ)*e) :
    |c| ≤ 4*L+e ∧
      ∑ j ∈ range n, max 0 (|f j|-8*L-e) ≤ (n:ℝ)*e := by
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  have hs : ∑ j ∈ range n, (f j+c) = (n:ℝ)*c := by rw [sum_add_distrib,hmean,sum_const,nsmul_eq_mul,card_range,zero_add]
  have hA : (n:ℝ)*|c| ≤ ∑ j ∈ range n, |f j+c| := by
    have ht := abs_sum_le_sum_abs (fun j => f j+c) (range n)
    rw [hs,abs_mul,abs_of_pos hn'] at ht
    exact ht
  have hB : ∑ j ∈ range n, |f j+c| ≤ (n:ℝ)*(4*L+e) := by
    calc
      ∑ j ∈ range n, |f j+c| ≤ ∑ j ∈ range n, (4*L+max 0 (|f j+c|-4*L)) :=
        sum_le_sum (fun j hj => by linarith [le_max_right 0 (|f j+c|-4*L)])
      _ = (n:ℝ)*(4*L)+∑ j ∈ range n, max 0 (|f j+c|-4*L) := by
        rw [sum_add_distrib,sum_const,nsmul_eq_mul,card_range]
      _ ≤ _ := by linarith
  have hc : |c| ≤ 4*L+e := le_of_mul_le_mul_left (le_trans hA hB) hn'
  refine ⟨hc,?_⟩
  calc
    ∑ j ∈ range n, max 0 (|f j|-8*L-e) ≤
      ∑ j ∈ range n, max 0 (|f j+c|-4*L) := by
        apply sum_le_sum
        intro j hj
        apply max_le_max le_rfl
        have ht := abs_sub (f j+c) c
        rw [show f j+c-c=f j by ring] at ht
        linarith
    _ ≤ _ := hcost

theorem finite_flux_tail (n : ℕ) (f : ℕ → ℝ) (c L e : ℝ) (hn : 0 < n)
    (hL : 0 ≤ L) (he : 0 ≤ e) (hmean : ∑ j ∈ range n, f j=0)
    (hcost : ∑ j ∈ range n, max 0 (|f j+c|-4*L) ≤ (n:ℝ)*e) :
    ∑ j ∈ range n, tailCost (16*L+2*e) |f j| ≤ (n:ℝ)*2*e := by
  have h := (finite_flux_center n f c L e hn hL he hmean hcost).2
  calc
    ∑ j ∈ range n, tailCost (16*L+2*e) |f j| ≤
      ∑ j ∈ range n, 2*max 0 (|f j|-8*L-e) := by
        apply sum_le_sum
        intro j hj
        have ht := tail_excess (8*L+e) |f j| (abs_nonneg _)
        simpa only [show (2:ℝ)*(8*L+e)=16*L+2*e by ring,
          show ∀ x : ℝ, x-(8*L+e)=x-8*L-e by intro; ring] using ht
    _ ≤ _ := by rw [← mul_sum]; linarith

/-- Exact real part of a fourth power. -/
theorem fourth_real_part (z : ℂ) : (z^4).re=z.re^4-6*z.re^2*z.im^2+z.im^4 := by
  simp only [show (4:ℕ)=2+2 by decide,pow_add,pow_two,Complex.mul_re,Complex.mul_im]
  ring

/-- Finite complex fourth-moment relation, provided exact vanishing fourth
carrier mean; the Cauchy step and degenerate zero moments are treated. -/
theorem fourth_moment_comparison {ι : Type*} (S : Finset ι) (z : ι → ℂ)
    (h : ∑ j ∈ S, ((z j)^4).re=0) :
    (∑ j ∈ S, (z j).im^4) ≤ 36*∑ j ∈ S, (z j).re^4 := by
  let A := ∑ j ∈ S, (z j).re^4
  let B := ∑ j ∈ S, (z j).im^4
  let C := ∑ j ∈ S, (z j).re^2*(z j).im^2
  have hA : 0 ≤ A := sum_nonneg (fun j _ => by positivity)
  have hB : 0 ≤ B := sum_nonneg (fun j _ => by positivity)
  have hC : 0 ≤ C := sum_nonneg (fun j _ => by positivity)
  have hform : ∑ j ∈ S, ((z j)^4).re=A-6*C+B := by
    simp_rw [fourth_real_part, show ∀ j, (6:ℝ)*(z j).re^2*(z j).im^2=6*((z j).re^2*(z j).im^2) by intro; ring]
    rw [sum_add_distrib,sum_sub_distrib,← mul_sum]
  have hh : A-6*C+B=0 := hform.symm.trans h
  have hsq := Finset.sum_mul_sq_le_sq_mul_sq S (fun j => (z j).re^2) (fun j => (z j).im^2)
  have hsq' : C^2 ≤ A*B := by simpa [A,B,C,← pow_mul] using hsq
  have hBC : B ≤ 6*C := by linarith
  have hBB : B^2 ≤ 36*A*B := by
    have hh' : B^2 ≤ (6*C)^2 := by nlinarith [mul_nonneg (sub_nonneg.mpr hBC) (add_nonneg hB (show 0 ≤ 6*C by positivity))]
    nlinarith
  by_cases hb0 : B=0
  · change B ≤ 36*A
    rw [hb0]; positivity
  · have hb : 0 < B := lt_of_le_of_ne hB (Ne.symm hb0)
    change B ≤ 36*A
    exact le_of_mul_le_mul_right (by nlinarith : B*B ≤ (36*A)*B) hb

/-- Exact scalar Clark resolvent identity at a strict interior point. -/
theorem clark_resolvent_re (w : ℂ) (hw : Complex.normSq w < 1) :
    2*((1-w)⁻¹).re-1 = (1-Complex.normSq w)/Complex.normSq (1-w) := by
  have hne : 1-w ≠ 0 := by
    intro hh
    have hw1 : w=1 := (sub_eq_zero.mp hh).symm
    rw [hw1,Complex.normSq_one] at hw
    linarith
  have hden : 0 < Complex.normSq (1-w) := Complex.normSq_pos.mpr hne
  rw [Complex.inv_re]
  field_simp [ne_of_gt hden]
  rw [Complex.sub_re,Complex.one_re,Complex.normSq_sub,Complex.normSq_one]
  simp only [one_mul,Complex.conj_re]
  ring

/-- Interior point gives strict Clark half plane with unit spectral phase. -/
theorem clark_halfplane (z lam : ℂ) (hz : Complex.normSq z < 1) (hlam : Complex.normSq lam=1) :
    1/2 < ((1-z*lam)⁻¹).re := by
  have h : Complex.normSq (z*lam)<1 := by rw [Complex.normSq_mul,hlam,mul_one]; exact hz
  have he := clark_resolvent_re (z*lam) h
  have hpos : 0 < Complex.normSq (1-z*lam) := by
    apply Complex.normSq_pos.mpr
    intro hh
    rw [(sub_eq_zero.mp hh).symm,Complex.normSq_one] at h
    linarith
  have hp : 0 < (1-Complex.normSq (z*lam))/Complex.normSq (1-z*lam) := div_pos (sub_pos.mpr h) hpos
  linarith

/-- Exact strict positivity of any finite weighted Clark resolvent, allowing zeros
among individual weights, but using the true normalized total weight. -/
theorem weighted_clark_halfplane {ι : Type*} (S : Finset ι) (z : ℂ) (lam : ι→ℂ) (w : ι→ℝ)
    (hz : Complex.normSq z<1) (hlam : ∀ j ∈ S, Complex.normSq (lam j)=1)
    (hw : ∀ j ∈ S, 0 ≤ w j) (hn : ∑ j ∈ S, w j=1) :
    1/2 < (∑ j ∈ S, (w j:ℂ)*(1-z*lam j)⁻¹).re := by
  have hpos : ∀ j ∈ S, 0 < ((1-z*lam j)⁻¹).re-1/2 := fun j hj =>
    sub_pos.mpr (clark_halfplane z (lam j) hz (hlam j hj))
  have hsome : ∃ j ∈ S, 0 < w j := by
    by_contra! hh
    have he : (∑ j ∈ S, w j) ≤ 0 := by exact le_trans (sum_le_sum hh) (by simp)
    linarith
  obtain ⟨j,hj,hj0⟩ := hsome
  have hs : 0 < ∑ i ∈ S, w i*(((1-z*lam i)⁻¹).re-1/2) :=
    sum_pos' (fun i hi => mul_nonneg (hw i hi) (hpos i hi).le)
      ⟨j,hj,mul_pos hj0 (hpos j hj)⟩
  simp only [Complex.re_sum,Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero]
  simp_rw [mul_sub,sum_sub_distrib,← sum_mul,hn,one_mul] at hs
  linarith

/-- General finite geometric bound needed by actual proper-repeat estimates. -/
theorem geometric_cap (a : ℝ) (n : ℕ) (ha : 0 ≤ a) (ha' : a < 1) :
    ∑ j ∈ range n, a^j ≤ 1/(1-a) := by
  apply (le_div_iff₀ (sub_pos.mpr ha')).mpr
  rw [geom_sum_mul_neg]
  linarith [pow_nonneg ha n]

/-- Monotonicity of powers in the exponent for 0≤a≤1. -/
theorem power_reverse (a : ℝ) (m n : ℕ) (ha : 0 ≤ a) (ha' : a ≤ 1) (h : m ≤ n) :
    a^n ≤ a^m := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le h
  rw [pow_add]
  exact mul_le_of_le_one_right (pow_nonneg ha m) (pow_le_one₀ ha ha')

/-- Exact finite repeat budget after extending to all possible proper-period
indices. This includes the source's uniform geometric cap (without divisor sparsity). -/
theorem repeat_uniform_cap (a : ℝ) (m k : ℕ) (ha : 0 ≤ a) (ha' : a < 1)
    (hk : 2*k≤m) :
    ∑ d ∈ range (k+1), a^(m-2*d) ≤ 1/(1-a^2) := by
  calc
    ∑ d ∈ range (k+1), a^(m-2*d) ≤ ∑ d ∈ range (k+1), a^(2*(k-d)) := by
      apply sum_le_sum
      intro d hd
      exact power_reverse a (2*(k-d)) (m-2*d) ha ha'.le (by omega)
    _ = ∑ d ∈ range (k+1), (a^2)^d := by
      simp_rw [pow_mul]
      simpa only [Nat.add_sub_cancel] using sum_range_reflect (fun d => (a^2)^d) (k+1)
    _ ≤ _ := geometric_cap (a^2) (k+1) (sq_nonneg _) (by nlinarith)

theorem repeat_exponential_cap (a : ℝ) (m k : ℕ) (ha : 0 ≤ a) (ha' : a < 1)
    (hk : 2*k≤m) :
    ∑ d ∈ range (k+1), a^(2*(m-d)) ≤ a^m/(1-a^2) := by
  have hident : (∑ d ∈ range (k+1), a^(2*(m-d))) =
      a^m*(∑ d ∈ range (k+1), a^(m-2*d)) := by
    rw [mul_sum]
    apply sum_congr rfl
    intro d hd
    rw [← pow_add]
    have hd' := mem_range.mp hd
    rw [show 2*(m-d)=m+(m-2*d) by omega]
  rw [hident]
  calc
    a^m*(∑ d ∈ range (k+1), a^(m-2*d)) ≤ a^m*(1/(1-a^2)) := mul_le_mul_of_nonneg_left (repeat_uniform_cap a m k ha ha' hk) (pow_nonneg ha m)
    _ = _ := by ring

/-- Finite exact harmonic convolution identity for the L4 proper-repeat bound. -/
theorem harmonic_convolution (k : ℕ) :
    ∑ j ∈ range k, 1/(((j:ℝ)+1)*((k:ℝ)-(j:ℝ))) =
      (2/((k:ℝ)+1))*∑ j ∈ range k, 1/((j:ℝ)+1) := by
  have hsum : ∑ j ∈ range k, 1/((k:ℝ)-(j:ℝ)) =
      ∑ j ∈ range k, 1/((j:ℝ)+1) := by
    calc
      ∑ j ∈ range k, 1/((k:ℝ)-(j:ℝ)) =
        ∑ j ∈ range k, 1/(((k-1-j:ℕ):ℝ)+1) := by
          apply sum_congr rfl
          intro j hj
          have hj' : j<k := mem_range.mp hj
          have he : k-1-j+1=k-j := by omega
          have hle : 1+j≤k := by omega
          have hle' : j≤k := by omega
          have hcast : ((k-1-j:ℕ):ℝ)+1=(k:ℝ)-(j:ℝ) := by
            rw [← Nat.cast_one (R:=ℝ),← Nat.cast_add,he,Nat.cast_sub hle']
          rw [hcast]
      _ = _ := sum_range_reflect (fun j => 1/((j:ℝ)+1)) k
  calc
    ∑ j ∈ range k, 1/(((j:ℝ)+1)*((k:ℝ)-(j:ℝ))) =
      ∑ j ∈ range k, (1/((j:ℝ)+1)+1/((k:ℝ)-(j:ℝ)))/((k:ℝ)+1) := by
        apply sum_congr rfl
        intro j hj
        have h1 : 0 < (j:ℝ)+1 := by positivity
        have h2 : 0 < (k:ℝ)-(j:ℝ) := sub_pos.mpr (by exact_mod_cast mem_range.mp hj)
        have h3 : 0 < (k:ℝ)+1 := by positivity
        field_simp
        ring
    _ = _ := by rw [← sum_div,sum_add_distrib,hsum]; ring

/-- Exact pair-variance identity on any finite real label set, including
multiplicity. In particular the denominator in the cluster test is the
number of labels in that cluster, not a count of distinct angular values. -/
theorem pair_variance_identity {ι : Type*} (S : Finset ι) (d : ι→ℝ) :
    ∑ i ∈ S, ∑ j ∈ S, (d i-d j)^2 =
      2*(S.card:ℝ)*(∑ i ∈ S, (d i)^2)-2*(∑ i ∈ S, d i)^2 := by
  have hrow : ∀ i : ι, (∑ j ∈ S,(d i-d j)^2) =
      (S.card:ℝ)*(d i)^2+(∑ j ∈ S,(d j)^2)-2*d i*(∑ j ∈ S,d j) := by
    intro i
    rw [sum_congr rfl (fun j hj => show (d i-d j)^2=(d i)^2+(d j)^2-2*d i*d j by ring)]
    rw [sum_sub_distrib,sum_add_distrib,sum_const,nsmul_eq_mul,← mul_sum]
  simp_rw [hrow,sum_sub_distrib,sum_add_distrib,sum_const,nsmul_eq_mul,← mul_sum]
  rw [← sum_mul,← mul_sum]
  ring

/-- A cluster pair whose true unfolded distance is small retains its label-rank
difference in the centered clock displacement. This is independent of the seam
centering value and has no claim about a native cluster's existence. -/
theorem ordered_cluster_pair (i j : ℕ) (x y c L : ℝ)
    (h : y-x ≤ L) :
    (j:ℝ)+1/2-y-c-((i:ℝ)+1/2-x-c) ≥ (j:ℝ)-(i:ℝ)-L := by linarith

/-- Actual finite root-of-unity orthogonality for any nontrivial n-th root. -/
theorem finite_character_zero (z : ℂ) (n : ℕ) (hz : z^n=1) (hne : z≠1) :
    ∑ j ∈ range n, z^j=0 := by
  have h := geom_sum_mul z n
  rw [hz,sub_self] at h
  exact (mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr hne)

/-- Finite bandlimited coefficient projection from supplied exact character
orthogonality (the constant mode also has zero pairing). The algebra preserves
every selected complex coefficient and annihilates each absent mode. -/
theorem finite_projection_recovery {ι κ : Type*} [DecidableEq κ]
    (S : Finset ι) (I : Finset κ) (m : κ) (χ : κ→ι→ℂ) (ψ : κ→ι→ℂ)
    (p : κ→ℂ) (N : ℂ) (hN : N≠0)
    (h0 : ∑ j ∈ S, χ m j=0)
    (horth : ∀ k ∈ I, ∑ j ∈ S, χ m j*ψ k j = if m=k then N else 0) :
    ∑ j ∈ S, χ m j*(1+(∑ k ∈ I, p k*ψ k j)/N) =
      if m∈I then p m else 0 := by
  have hstart : (∑ j ∈ S, χ m j*(1+(∑ k ∈ I,p k*ψ k j)/N)) =
      (∑ j ∈ S,∑ k ∈ I,χ m j*(p k*ψ k j))/N := by
    calc
      ∑ j ∈ S, χ m j*(1+(∑ k ∈ I,p k*ψ k j)/N) =
        ∑ j ∈ S, (χ m j+(∑ k ∈ I,χ m j*(p k*ψ k j))/N) := by
          apply sum_congr rfl
          intro j hj
          rw [← mul_sum]
          ring
      _ = _ := by rw [sum_add_distrib,h0,zero_add,← sum_div]
  rw [hstart]
  have he : ∑ j ∈ S, ∑ k ∈ I, χ m j*(p k*ψ k j) =
      ∑ k ∈ I, (if m=k then N*p k else 0) := by
    rw [sum_comm]
    apply sum_congr rfl
    intro k hk
    calc
      ∑ j ∈ S, χ m j*(p k*ψ k j) = p k*(∑ j ∈ S, χ m j*ψ k j) := by
        rw [mul_sum]
        apply sum_congr rfl
        intro j hj
        ring
      _ = _ := by rw [horth k hk]; split <;> simp_all [mul_comm]
  rw [he]
  by_cases h : m∈I
  · rw [if_pos h, sum_ite_eq I m (fun k => N*p k),if_pos h,mul_comm N, mul_div_cancel_right₀ _ hN]
  · rw [if_neg h, sum_ite_eq I m (fun k => N*p k),if_neg h,zero_div]

/-- Strict half-plane immediately bounds the real logarithm below for a finite
weighted Clark resolvent, independently of any boundary branch choice. -/
theorem clark_log_floor (g : ℂ) (hg : 1/2 < g.re) :
    -Real.log 2 < Real.log ‖g‖ := by
  have h0 : 0 < g.re := by linarith
  have hnorm : 1/2 < ‖g‖ := lt_of_lt_of_le hg (le_trans (le_abs_self _) (Complex.abs_re_le_norm _))
  have h := Real.log_lt_log (by norm_num : (0:ℝ)<1/2) hnorm
  rw [Real.log_div (by norm_num : (1:ℝ)≠0) (by norm_num : (2:ℝ)≠0),Real.log_one,zero_sub] at h
  exact h

/-- For each primitive the exact modulus square of a unit-phase rephasing
is unchanged, before any matched averaging or truncation. -/
theorem phase_normsq_invariant (a η : ℂ) (hη : Complex.normSq η=1) :
    Complex.normSq (η*a)=Complex.normSq a := by rw [Complex.normSq_mul,hη,one_mul]

/-- Finite positive selected matched fourth sector in actual real amplitude
weights. The repeated-primitive correction is exact; it is not the common
carrier's generally larger matching sector. -/
theorem finite_matched_fourth {ι : Type*} [DecidableEq ι] (S : Finset ι) (w : ι→ℝ) :
    ∑ i ∈ S, ∑ j ∈ S, (if i=j then (w i)^2 else 2*w i*w j) =
      2*(∑ i ∈ S, w i)^2-∑ i ∈ S, (w i)^2 := by
  have hrow : ∀ i ∈ S, (∑ j ∈ S, (if i=j then (w i)^2 else 2*w i*w j)) =
      2*w i*(∑ j ∈ S,w j)-(w i)^2 := by
    intro i hi
    have he : (∑ j ∈ S, (if i=j then (w i)^2 else 2*w i*w j)) =
        ∑ j ∈ S, (2*w i*w j-(if i=j then (w i)^2 else 0)) := by
      apply sum_congr rfl
      intro j hj
      by_cases h : i=j
      · subst j
        simp
        ring
      · simp [h]
    rw [he,sum_sub_distrib,← mul_sum]
    rw [sum_ite_eq S i (fun _ => (w i)^2),if_pos hi]
  rw [sum_congr rfl hrow,sum_sub_distrib,← sum_mul,← mul_sum]
  ring

/-- Equality of all finite phase-marker magnitude products under unit rephasing,
without identifying independent markers with a physical carrier average. -/
theorem matched_phase_products {ι : Type*} (S : Finset ι) (a η : ι→ℂ) (e : ι→ℕ)
    (hη : ∀ i ∈ S, Complex.normSq (η i)=1) :
    ∏ i ∈ S, (Complex.normSq (η i*a i))^(e i) =
      ∏ i ∈ S, (Complex.normSq (a i))^(e i) := by
  apply prod_congr rfl
  intro i hi
  rw [phase_normsq_invariant (a i) (η i) (hη i hi)]

/-- Exact finite square expansion with the shared singleton and all weighted
clock pairs present. This allows the native bare covariance calculation to
be performed from the finite inverse-branch correlations. -/
theorem clock_square_expansion {ι : Type*} (S : Finset ι) (w f : ι→ℝ)
    (n : ℕ) (g : ℕ→ι→ℝ) :
    ∑ x ∈ S, w x*(f x+8*∑ i ∈ range n, g i x)^2 =
      (∑ x ∈ S, w x*(f x)^2) +
      16*(∑ i ∈ range n, ∑ x ∈ S, w x*f x*g i x) +
      64*(∑ i ∈ range n, ∑ j ∈ range n, ∑ x ∈ S, w x*g i x*g j x) := by
  have he : ∀ x, w x*(f x+8*∑ i ∈ range n,g i x)^2 =
      w x*(f x)^2+16*(∑ i ∈ range n,w x*f x*g i x)+
      64*(∑ i ∈ range n,∑ j ∈ range n,w x*g i x*g j x) := by
    intro x
    have hlinear : ∑ i ∈ range n,w x*f x*g i x = w x*f x*(∑ i ∈ range n,g i x) := (mul_sum ..).symm
    have hquad : ∑ i ∈ range n,∑ j ∈ range n,w x*g i x*g j x =
        w x*(∑ i ∈ range n,g i x)^2 := by
      rw [pow_two,sum_mul_sum,mul_sum]
      apply sum_congr rfl
      intro i hi
      rw [mul_sum]
      apply sum_congr rfl
      intro j hj
      ring
    rw [hlinear,hquad]
    ring
  rw [sum_congr rfl (fun x hx => he x),sum_add_distrib,sum_add_distrib,← mul_sum,← mul_sum]
  have h1 : ∑ x ∈ S, ∑ i ∈ range n, w x*f x*g i x =
      ∑ i ∈ range n, ∑ x ∈ S,w x*f x*g i x := sum_comm
  rw [h1]
  have h2 : ∑ x ∈ S,∑ i ∈ range n,∑ j ∈ range n,w x*g i x*g j x =
      ∑ i ∈ range n,∑ j ∈ range n,∑ x ∈ S,w x*g i x*g j x := by
    rw [sum_comm]
    apply sum_congr rfl
    intro i hi
    exact sum_comm
  rw [h2]

/-- Conditional exact bare variance formula from the common-origin covariance
entries in source equation (6a); no independence of clock staircases.
The finite sum interfaces model integration once those covariance entries
are supplied, not the actual native Fourier or continuum measure theorem. -/
theorem bare_covariance_variance {ι : Type*} (S : Finset ι) (w f : ι→ℝ)
    (n : ℕ) (g : ℕ→ι→ℝ)
    (h0 : ∑ x ∈ S, w x*(f x)^2=1/12)
    (h1 : ∀ i ∈ range n, ∑ x ∈ S,w x*f x*g i x=(1/60)*(1/41:ℝ)^i)
    (h2 : ∀ i ∈ range n, ∀ j ∈ range n, ∑ x ∈ S,w x*g i x*g j x=(1/12)*(1/41:ℝ)^(i-j+(j-i))) :
    ∑ x ∈ S, w x*(f x+8*∑ i ∈ range n,g i x)^2 =
      1/12+(16/60)*(∑ i ∈ range n,(1/41:ℝ)^i)+
      (64/12)*(2*∑ d ∈ range n, (((n:ℝ)-(d:ℝ))*(1/41:ℝ)^d)-(n:ℝ)) := by
  rw [clock_square_expansion S w f n g,h0]
  have h1' := sum_congr rfl h1
  have h2' : (∑ i ∈ range n,∑ j ∈ range n,∑ x ∈ S,w x*g i x*g j x) =
      ∑ i ∈ range n,∑ j ∈ range n,(1/12)*(1/41:ℝ)^(i-j+(j-i)) :=
    sum_congr rfl (fun i hi => sum_congr rfl (h2 i hi))
  rw [h1',h2']
  simp_rw [← mul_sum]
  rw [toeplitz_covariance_sum]
  ring

/-- Exact finite coefficients of the base-41 centered digit expansion. -/
noncomputable def digitCoeff (n j : ℕ) : ℝ :=
    ∑ s ∈ range (min n j), (1/41:ℝ)^(j-s)

theorem digitCoeff_short (n j : ℕ) (h : j≤n) :
    digitCoeff n j = (1-(1/41:ℝ)^j)/40 := by
  unfold digitCoeff
  rw [min_eq_right h,reverse_lag_sum]
  simp_rw [pow_succ]
  rw [← sum_mul,geom_sum_eq (by norm_num : (1/41:ℝ)≠1)]
  ring

theorem digitCoeff_long (n j : ℕ) (h : n≤j) :
    digitCoeff n j = (1/41:ℝ)^(j-n)*(1-(1/41:ℝ)^n)/40 := by
  unfold digitCoeff
  rw [min_eq_left h]
  have he : (∑ s ∈ range n, (1/41:ℝ)^(j-s)) =
      (1/41:ℝ)^(j-n)*∑ s ∈ range n,(1/41:ℝ)^(n-s) := by
    rw [mul_sum]
    apply sum_congr rfl
    intro s hs
    rw [← pow_add]
    have hs' := mem_range.mp hs
    rw [show j-s=j-n+(n-s) by omega]
  rw [he,reverse_lag_sum]
  simp_rw [pow_succ]
  rw [← sum_mul,geom_sum_eq (by norm_num : (1/41:ℝ)≠1)]
  ring

/-- All first n squared coefficients are bounded by n/1600 (no asymptotic
approximation). -/
theorem digit_short_square_budget (n : ℕ) :
    ∑ j ∈ range n, (digitCoeff n (j+1))^2 ≤ (n:ℝ)/1600 := by
  calc
    ∑ j ∈ range n, (digitCoeff n (j+1))^2 ≤ ∑ j ∈ range n, (1/1600:ℝ) := by
      apply sum_le_sum
      intro j hj
      rw [digitCoeff_short n (j+1) (Nat.succ_le_of_lt (mem_range.mp hj))]
      have hp : 0 ≤ (1/41:ℝ)^(j+1) ∧ (1/41:ℝ)^(j+1)≤1 := ⟨by positivity,pow_le_one₀ (by norm_num) (by norm_num)⟩
      nlinarith [mul_nonneg hp.1 (show 0 ≤ 2-(1/41:ℝ)^(j+1) by linarith [hp.2])]
    _ = _ := by simp [nsmul_eq_mul]; ring

/-- Every finite future-tail truncation contributes at most 1/1600,
so adding the prefix gives the exact (n+1)/1600 Chernoff budget. -/
theorem digit_tail_square_budget (n k : ℕ) :
    ∑ j ∈ range k, (digitCoeff n (n+j+1))^2 ≤ (1/1600:ℝ) := by
  have hpow : 0 ≤ (1/41:ℝ)^n ∧ (1/41:ℝ)^n≤1 :=
    ⟨by positivity,pow_le_one₀ (by norm_num) (by norm_num)⟩
  have hb : ((1-(1/41:ℝ)^n)/40)^2 ≤ 1/1600 := by
    nlinarith [mul_nonneg hpow.1 (show 0 ≤ 2-(1/41:ℝ)^n by linarith [hpow.2])]
  calc
    ∑ j ∈ range k, (digitCoeff n (n+j+1))^2 ≤ ∑ j ∈ range k, (1/1600:ℝ)*((1/41:ℝ)^2)^(j+1) := by
      apply sum_le_sum
      intro j hj
      rw [digitCoeff_long n (n+j+1) (by omega),show n+j+1-n=j+1 by omega]
      have h := mul_le_mul_of_nonneg_left hb (sq_nonneg ((1/41:ℝ)^(j+1)))
      calc
        ((1/41:ℝ)^(j+1)*(1-(1/41:ℝ)^n)/40)^2 =
          ((1/41:ℝ)^(j+1))^2*((1-(1/41:ℝ)^n)/40)^2 := by ring
        _ ≤ ((1/41:ℝ)^(j+1))^2*(1/1600) := h
        _ = _ := by rw [← pow_mul,← pow_mul]; rw [Nat.mul_comm (j+1) 2]; ring
    _ = (1/1600:ℝ)*((1/41:ℝ)^2)*(∑ j ∈ range k, ((1/41:ℝ)^2)^j) := by
      rw [mul_sum]
      apply sum_congr rfl
      intro j hj
      rw [pow_succ]
      ring
    _ ≤ (1/1600:ℝ) := by
      have h := geometric_cap ((1/41:ℝ)^2) k (by norm_num) (by norm_num)
      have h' := mul_le_mul_of_nonneg_left h (show (0:ℝ)≤(1/1600)*((1/41:ℝ)^2) by positivity)
      norm_num at h' ⊢
      linarith

end Bgs.WindingClarkConstituents

#print axioms Bgs.WindingClarkConstituents.cyclic_telescope
#print axioms Bgs.WindingClarkConstituents.staircase_graph_primitive
#print axioms Bgs.WindingClarkConstituents.staircase_actual_segments
#print axioms Bgs.WindingClarkConstituents.staircase_actual_graph
#print axioms Bgs.WindingClarkConstituents.midpoint_sum
#print axioms Bgs.WindingClarkConstituents.centeredOffset_sum
#print axioms Bgs.WindingClarkConstituents.jump_second
#print axioms Bgs.WindingClarkConstituents.jump_first
#print axioms Bgs.WindingClarkConstituents.staircase_centered_first
#print axioms Bgs.WindingClarkConstituents.staircase_centered_second
#print axioms Bgs.WindingClarkConstituents.centered_clock_rigidity
#print axioms Bgs.WindingClarkConstituents.log_tangent
#print axioms Bgs.WindingClarkConstituents.rms_first
#print axioms Bgs.WindingClarkConstituents.finite_winding_interpolation
#print axioms Bgs.WindingClarkConstituents.inverse_clock_moment
#print axioms Bgs.WindingClarkConstituents.positive_bandlimited_density
#print axioms Bgs.WindingClarkConstituents.inverse_branch_mean
#print axioms Bgs.WindingClarkConstituents.inverse_branch_product
#print axioms Bgs.WindingClarkConstituents.covariance_primitive
#print axioms Bgs.WindingClarkConstituents.reverse_lag_sum
#print axioms Bgs.WindingClarkConstituents.toeplitz_covariance_sum
#print axioms Bgs.WindingClarkConstituents.tail_two_legs
#print axioms Bgs.WindingClarkConstituents.tail_excess
#print axioms Bgs.WindingClarkConstituents.finite_flux_center
#print axioms Bgs.WindingClarkConstituents.finite_flux_tail
#print axioms Bgs.WindingClarkConstituents.fourth_real_part
#print axioms Bgs.WindingClarkConstituents.fourth_moment_comparison
#print axioms Bgs.WindingClarkConstituents.clark_resolvent_re
#print axioms Bgs.WindingClarkConstituents.clark_halfplane
#print axioms Bgs.WindingClarkConstituents.weighted_clark_halfplane
#print axioms Bgs.WindingClarkConstituents.geometric_cap
#print axioms Bgs.WindingClarkConstituents.power_reverse
#print axioms Bgs.WindingClarkConstituents.repeat_uniform_cap
#print axioms Bgs.WindingClarkConstituents.repeat_exponential_cap
#print axioms Bgs.WindingClarkConstituents.harmonic_convolution
#print axioms Bgs.WindingClarkConstituents.pair_variance_identity
#print axioms Bgs.WindingClarkConstituents.ordered_cluster_pair
#print axioms Bgs.WindingClarkConstituents.finite_character_zero
#print axioms Bgs.WindingClarkConstituents.finite_projection_recovery
#print axioms Bgs.WindingClarkConstituents.clark_log_floor
#print axioms Bgs.WindingClarkConstituents.phase_normsq_invariant
#print axioms Bgs.WindingClarkConstituents.finite_matched_fourth
#print axioms Bgs.WindingClarkConstituents.matched_phase_products
#print axioms Bgs.WindingClarkConstituents.clock_square_expansion
#print axioms Bgs.WindingClarkConstituents.bare_covariance_variance
#print axioms Bgs.WindingClarkConstituents.digitCoeff_short
#print axioms Bgs.WindingClarkConstituents.digitCoeff_long
#print axioms Bgs.WindingClarkConstituents.digit_short_square_budget
#print axioms Bgs.WindingClarkConstituents.digit_tail_square_budget

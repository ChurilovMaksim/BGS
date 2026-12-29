import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Finite analytic constituents of TRACE1861–1864.
The statements concern actual real cyclic binary carry recurrence, exact bounded-denominator
separation, a finite Fourier-error accounting interface, and matched-transport inequalities.
No native phase cancellation, full Fourier diagonalization, or asymptotic BGS theorem is claimed. -/
open scoped BigOperators
open Finset
namespace Bgs.CarryTransportConstituents

/-- Nonzero rational coordinate differences have exact reciprocal product separation. -/
theorem denominator_separation (p q : ℕ) (a b : ℤ) (hp : 0 < p) (hq : 0 < q)
    (hn : a * (q : ℤ) ≠ b * (p : ℤ)) :
    1 / ((p : ℝ) * (q : ℝ)) ≤ |(a : ℝ) / p - (b : ℝ) / q| := by
  have hpp : (0 : ℝ) < p := by exact_mod_cast hp
  have hqq : (0 : ℝ) < q := by exact_mod_cast hq
  have hz : (1 : ℤ) ≤ |a * (q : ℤ) - b * (p : ℤ)| := by
    have h : a * (q : ℤ) - b * (p : ℤ) ≠ 0 := sub_ne_zero.mpr hn
    rcases le_or_gt 0 (a * (q : ℤ) - b * (p : ℤ)) with h'|h'
    · rw [abs_of_nonneg h']; omega
    · rw [abs_of_neg h']; omega
  have hz' : (1 : ℝ) ≤ |(a : ℝ) * q - (b : ℝ) * p| := by exact_mod_cast hz
  rw [div_sub_div _ _ (ne_of_gt hpp) (ne_of_gt hqq), abs_div, abs_of_pos (mul_pos hpp hqq)]
  exact div_le_div_of_nonneg_right (by simpa [mul_comm (b : ℝ)] using hz') (le_of_lt (mul_pos hpp hqq))

/-- Finite-word midpoint separation: once the stable/unstable estimate is known, the
order bound eliminates any nonzero coordinate in a difference. -/
theorem denominator_midpoint_zero (p q Q : ℕ) (a b : ℤ)
    (hp : 0 < p) (hq : 0 < q) (hpQ : p ≤ Q) (hqQ : q ≤ Q)
    (h : |(a : ℝ) / p - (b : ℝ) / q| < 1 / (Q : ℝ)^2) :
    (a : ℝ) / p = (b : ℝ) / q := by
  have hp' : (0 : ℝ) < p := by exact_mod_cast hp
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq
  have hpQ' : (p : ℝ) ≤ Q := by exact_mod_cast hpQ
  have hqQ' : (q : ℝ) ≤ Q := by exact_mod_cast hqQ
  have hmul : (p : ℝ) * q ≤ (Q : ℝ)^2 := by
    rw [pow_two]
    exact mul_le_mul hpQ' hqQ' (le_of_lt hq') (le_trans (le_of_lt hp') hpQ')
  by_contra hne
  have hn : a * (q : ℤ) ≠ b * (p : ℤ) := by
    intro he
    apply hne
    apply (div_eq_div_iff (ne_of_gt hp') (ne_of_gt hq')).mpr
    exact_mod_cast he
  have hg := denominator_separation p q a b hp hq hn
  have hrec : 1 / (Q : ℝ)^2 ≤ 1 / ((p : ℝ) * q) :=
    one_div_le_one_div_of_le (mul_pos hp' hq') hmul
  exact (not_lt_of_ge (le_trans hrec hg)) h

/-- Exact 2D digit inequality once pointwise centered distance bounds hold; cyclic
permutation of distances is represented by equality of two finite sums. -/
theorem carry_budget_sum {ι : Type*} (s : Finset ι) (d e w : ι → ℝ)
    (hd : ∀ j ∈ s, w j ≤ e j + 7 * d j)
    (hcyc : ∑ j ∈ s, e j = ∑ j ∈ s, d j) :
    ∑ j ∈ s, w j ≤ 8 * ∑ j ∈ s, d j := by
  calc
    ∑ j ∈ s, w j ≤ ∑ j ∈ s, (e j + 7 * d j) := sum_le_sum hd
    _ = 8 * ∑ j ∈ s, d j := by rw [sum_add_distrib, ← mul_sum, hcyc]; ring

/-- Finite nonnegative weighted sum monotonicity follows from a blockwise support lower bound. -/
theorem carry_weight_bound (σ sb B CG : ℝ) (h : sb ≤ 8 * CG * B * σ)
    (hB : 0 < B) (hCG : 0 < CG) :
    sb / (8 * CG * B) ≤ σ := by
  apply (div_le_iff₀ (by positivity)).mpr
  simpa [mul_comm, mul_left_comm, mul_assoc] using h

/-- A geometric sum of the backward orbit, with no infinite-series assumptions. -/
def backSum (r : ℝ) (b : ℤ → ℝ) (j : ℤ) : ℕ → ℝ
  | 0 => 0
  | m+1 => b j + r * backSum r b (j-1) m

theorem backSum_last (r : ℝ) (b : ℤ → ℝ) (m : ℕ) (j : ℤ) :
    backSum r b j (m+1) = backSum r b j m + r^m * b (j-(m:ℤ)) := by
  induction m generalizing j with
  | zero => simp [backSum]
  | succ m ih =>
    change b j+r*backSum r b (j-1) (m+1) = _
    rw [ih (j-1)]
    change b j+r*(backSum r b (j-1) m+r^m*b (j-1-(m:ℤ))) = b j+r*backSum r b (j-1) m+r^(m+1)*b (j-((m+1:ℕ):ℤ))
    rw [pow_succ, Nat.cast_succ]
    have he : j - 1 - (m : ℤ) = j - ((m : ℤ) + 1) := by ring
    rw [he]
    ring

theorem backSum_nonneg (r : ℝ) (b : ℤ → ℝ) (hr : 0 ≤ r) (hb : ∀ j, 0 ≤ b j)
    (m : ℕ) (j : ℤ) : 0 ≤ backSum r b j m := by
  induction m generalizing j with
  | zero => simp [backSum]
  | succ m ih =>
    rw [backSum]
    exact add_nonneg (hb j) (mul_nonneg hr (ih _))

/-- Clearing the convergent geometric denominator bounds every finite binary sum. -/
theorem backSum_upper (r : ℝ) (b : ℤ → ℝ) (hr : 0 ≤ r) (hr1 : r < 1)
    (hb : ∀ j, b j ≤ 1) (m : ℕ) (j : ℤ) :
    (1-r) * backSum r b j m ≤ 1-r^m := by
  induction m generalizing j with
  | zero => simp [backSum]
  | succ m ih =>
    rw [backSum, pow_succ]
    have h1 := mul_le_mul_of_nonneg_left (hb j) (sub_nonneg.mpr hr1.le)
    have h2 := mul_le_mul_of_nonneg_left (ih (j-1)) hr
    linarith [show (1-r)*(b j+r*backSum r b (j-1) m) =
      (1-r)*b j+r*((1-r)*backSum r b (j-1) m) by ring]

/-- Exactly normalized periodic geometric pulse sums solve the stable first-order recurrence. -/
noncomputable def stableSum (r : ℝ) (b : ℤ → ℝ) (m : ℕ) (j : ℤ) : ℝ :=
  backSum r b (j-1) m / (1-r^m)

theorem stableSum_step (r : ℝ) (b : ℤ → ℝ) (m : ℕ) (j : ℤ)
    (hr : 0 ≤ r) (hr1 : r < 1) (hm : 0 < m)
    (hp : ∀ j, b (j-(m:ℤ)) = b j) :
    stableSum r b m (j+1) = r*stableSum r b m j+b j := by
  have hden : 0 < 1-r^m := sub_pos.mpr (pow_lt_one₀ hr hr1 (Nat.ne_of_gt hm))
  have h := backSum_last r b m j
  rw [backSum] at h
  rw [hp j] at h
  unfold stableSum
  have hj : j+1-1=j := by ring
  rw [hj]
  field_simp [ne_of_gt hden]
  linarith

theorem stableSum_nonneg (r : ℝ) (b : ℤ → ℝ) (m : ℕ) (j : ℤ)
    (hr : 0 ≤ r) (hr1 : r < 1) (hm : 0 < m) (hb : ∀ j, 0 ≤ b j) :
    0 ≤ stableSum r b m j := by
  unfold stableSum
  exact div_nonneg (backSum_nonneg r b hr hb m _) (sub_pos.mpr (pow_lt_one₀ hr hr1 (Nat.ne_of_gt hm))).le

theorem stableSum_upper (r : ℝ) (b : ℤ → ℝ) (m : ℕ) (j : ℤ)
    (hr : 0 ≤ r) (hr1 : r < 1) (hm : 0 < m) (hb : ∀ j, b j ≤ 1) :
    stableSum r b m j ≤ 1/(1-r) := by
  unfold stableSum
  have hden : 0 < 1-r^m := sub_pos.mpr (pow_lt_one₀ hr hr1 (Nat.ne_of_gt hm))
  have hr' : 0 < 1-r := sub_pos.mpr hr1
  apply (div_le_div_iff₀ hden hr').mpr
  calc backSum r b (j-1) m*(1-r) = (1-r)*backSum r b (j-1) m := mul_comm _ _
       _ ≤ 1-r^m := backSum_upper r b hr hr1 hb m _
       _ = 1*(1-r^m) := by ring

theorem backSum_period (r : ℝ) (b : ℤ → ℝ) (m n : ℕ) (j : ℤ)
    (hp : ∀ j, b (j+(m:ℤ)) = b j) :
    backSum r b (j+(m:ℤ)) n = backSum r b j n := by
  induction n generalizing j with
  | zero => simp [backSum]
  | succ n ih =>
    rw [backSum, backSum, hp]
    have he : j+(m:ℤ)-1=j-1+(m:ℤ) := by ring
    rw [he, ih]

theorem stableSum_period (r : ℝ) (b : ℤ → ℝ) (m : ℕ) (j : ℤ)
    (hp : ∀ j, b (j+(m:ℤ)) = b j) :
    stableSum r b m (j+(m:ℤ)) = stableSum r b m j := by
  unfold stableSum
  have he : j+(m:ℤ)-1=j-1+(m:ℤ) := by ring
  rw [he, backSum_period r b m m (j-1) hp]

/-- Future geometric sum is the reversed stable sum shifted by one. -/
noncomputable def unstableSum (r : ℝ) (b : ℤ → ℝ) (m : ℕ) (j : ℤ) : ℝ :=
  stableSum r (fun i => b (-i)) m (1-j)

theorem unstableSum_step (r : ℝ) (b : ℤ → ℝ) (m : ℕ) (j : ℤ)
    (hr : 0 ≤ r) (hr1 : r < 1) (hm : 0 < m)
    (hp : ∀ j, b (j+(m:ℤ)) = b j) :
    unstableSum r b m j = r*unstableSum r b m (j+1)+b j := by
  have hp' : ∀ i : ℤ, (fun i => b (-i)) (i-(m:ℤ)) = (fun i => b (-i)) i := by
    intro i
    simp only
    rw [show -(i-(m:ℤ)) = -i+(m:ℤ) by ring, hp]
  have h := stableSum_step r (fun i => b (-i)) m (-j) hr hr1 hm hp'
  unfold unstableSum
  rw [show 1-j=-j+1 by ring, show 1-(j+1)=-j by ring]
  simpa using h

theorem unstableSum_period (r : ℝ) (b : ℤ → ℝ) (m : ℕ) (j : ℤ)
    (hp : ∀ j, b (j+(m:ℤ)) = b j) :
    unstableSum r b m (j+(m:ℤ)) = unstableSum r b m j := by
  have hpr : ∀ i : ℤ, (fun i => b (-i)) (i+(m:ℤ)) = (fun i => b (-i)) i := by
    intro i
    simp only
    have h := hp (-i-(m:ℤ))
    rw [show -i-(m:ℤ)+(m:ℤ)=-i by ring] at h
    rw [show -(i+(m:ℤ)) = -i-(m:ℤ) by ring]
    exact h.symm
  have h := stableSum_period r (fun i => b (-i)) m (1-j-(m:ℤ)) hpr
  unfold unstableSum
  rw [show 1-(j+(m:ℤ))=1-j-(m:ℤ) by ring]
  rw [show 1-j-(m:ℤ)+(m:ℤ)=1-j by ring] at h
  exact h.symm

/-- Pulse parameters at algebraic sqrt(2), obtained without numerical approximation. -/
theorem pulse_parameters (s : ℝ) (hs : s^2=2) (hsp : 0 < s) :
    0 < 3-2*s ∧ 3-2*s < 1 ∧ 0 < (s-1)/2 ∧ 0 < (2-s)/4 ∧
      4*((s-1)/2)=1-(3-2*s) ∧ (2-s)/4 < (s-1)/2 := by
  have hslo : 1 < s := by nlinarith
  have hshi : s < 3/2 := by nlinarith
  have hslo' : 4/3 < s := by nlinarith
  constructor <;> [linarith; skip]
  constructor <;> [linarith; skip]
  constructor <;> [linarith; skip]
  constructor <;> [linarith; skip]
  constructor <;> linarith

/-- Native half-open centered chart, including the exact permitted seam. -/
theorem binary_chart (s S T : ℝ) (hs : s^2=2) (hsp : 0 < s)
    (hS : 0 ≤ S) (hT : 0 ≤ T)
    (hS' : S ≤ 1/(1-(3-2*s))) (hT' : T ≤ 1/(1-(3-2*s))) :
    -1/2 ≤ -((s-1)/2)*(S+T) ∧ -((s-1)/2)*(S+T) < 1/2 ∧
    -1/2 ≤ ((2-s)/4)*(T-S) ∧ ((2-s)/4)*(T-S) < 1/2 := by
  obtain ⟨hr,hr1,hc,hd,he,hcd⟩ := pulse_parameters s hs hsp
  have den : 0 < 1-(3-2*s) := sub_pos.mpr hr1
  have hSS : S*(1-(3-2*s)) ≤ 1 := (le_div_iff₀ den).mp hS'
  have hTT : T*(1-(3-2*s)) ≤ 1 := (le_div_iff₀ den).mp hT'
  have hcS : ((s-1)/2)*S ≤ 1/4 := by nlinarith [hSS]
  have hcT : ((s-1)/2)*T ≤ 1/4 := by nlinarith [hTT]
  have hposS := mul_nonneg hc.le hS
  have hposT := mul_nonneg hc.le hT
  have hdS : ((2-s)/4)*S ≤ 1/4 := le_trans (mul_le_mul_of_nonneg_right hcd.le hS) hcS
  have hdT : ((2-s)/4)*T ≤ 1/4 := le_trans (mul_le_mul_of_nonneg_right hcd.le hT) hcT
  have hdS0 := mul_nonneg hd.le hS
  have hdT0 := mul_nonneg hd.le hT
  refine ⟨?_,?_,?_,?_⟩ <;> nlinarith

/-- The two scalar Green recurrences imply the actual two-coordinate native recurrence,
with exact pulse (1,-1). -/
theorem native_pulse_step (s S T S' T' b : ℝ) (hs : s^2=2)
    (hS : S'=(3-2*s)*S+b) (hT : T=(3-2*s)*T'+b) :
    -((s-1)/2)*(S'+T') = 3*(-((s-1)/2)*(S+T))-4*((2-s)/4)*(T-S)+b ∧
    ((2-s)/4)*(T'-S') = -2*(-((s-1)/2)*(S+T))+3*((2-s)/4)*(T-S)-b := by
  rw [hS,hT]
  constructor <;> nlinarith [congrArg (fun z : ℝ => z*S) hs, congrArg (fun z : ℝ => z*T') hs]

/-- All binary cyclic words yield genuine centered real periodic native carry lifts.
Here b is a real-valued binary word, and no minimum pulse separation is assumed. -/
theorem binary_cyclic_lift (s : ℝ) (m : ℕ) (b : ℤ → ℝ)
    (hs : s^2=2) (hsp : 0 < s) (hm : 0 < m)
    (hb : ∀ j, b j=0 ∨ b j=1) (hp : ∀ j, b (j+(m:ℤ))=b j) :
    ∃ x y : ℤ → ℝ,
      (∀ j, x (j+(m:ℤ))=x j ∧ y (j+(m:ℤ))=y j) ∧
      (∀ j, -1/2 ≤ x j ∧ x j < 1/2 ∧ -1/2 ≤ y j ∧ y j < 1/2) ∧
      (∀ j, x (j+1)=3*x j-4*y j+b j ∧ y (j+1)= -2*x j+3*y j-b j) := by
  obtain ⟨hr,hr1,_,_,_,_⟩ := pulse_parameters s hs hsp
  let r := 3-2*s
  let S := stableSum r b m
  let T := unstableSum r b m
  have hpast : ∀ j : ℤ, b (j-(m:ℤ))=b j := by
    intro j
    have h := hp (j-(m:ℤ))
    rw [show j-(m:ℤ)+(m:ℤ)=j by ring] at h
    exact h.symm
  have hb0 : ∀ j, 0 ≤ b j := fun j => (hb j).elim (fun h => by rw [h]) (fun h => by rw [h]; norm_num)
  have hb1 : ∀ j, b j ≤ 1 := fun j => (hb j).elim (fun h => by rw [h]; norm_num) (fun h => by rw [h])
  refine ⟨fun j => -((s-1)/2)*(S j+T j), fun j => ((2-s)/4)*(T j-S j), ?_, ?_, ?_⟩
  · intro j
    have hS : S (j+(m:ℤ))=S j := stableSum_period r b m j hp
    have hT : T (j+(m:ℤ))=T j := unstableSum_period r b m j hp
    simp [hS,hT]
  · intro j
    have hS0 : 0 ≤ S j := stableSum_nonneg r b m j hr.le hr1 hm hb0
    have hS1 : S j ≤ 1/(1-r) := stableSum_upper r b m j hr.le hr1 hm hb1
    have hT0 : 0 ≤ T j := stableSum_nonneg r (fun i => b (-i)) m (1-j) hr.le hr1 hm (fun i => hb0 (-i))
    have hT1 : T j ≤ 1/(1-r) := stableSum_upper r (fun i => b (-i)) m (1-j) hr.le hr1 hm (fun i => hb1 (-i))
    exact binary_chart s (S j) (T j) hs hsp hS0 hT0 hS1 hT1
  · intro j
    have hp := native_pulse_step s (S j) (T j) (S (j+1)) (T (j+1)) (b j) hs
      (stableSum_step r b m j hr.le hr1 hm hpast) (unstableSum_step r b m j hr.le hr1 hm hp)
    constructor
    · dsimp only
      nlinarith [hp.1]
    · dsimp only
      nlinarith [hp.2]

/-- A half-open centered real representative is unique modulo integers. -/
theorem centered_rep_unique (x y : ℝ) (a : ℤ)
    (hx : -1/2 ≤ x ∧ x < 1/2) (hy : -1/2 ≤ y ∧ y < 1/2)
    (h : x-y = a) : x=y := by
  have ha : (-1 : ℝ) < (a : ℝ) ∧ (a : ℝ) < 1 := by constructor <;> linarith [hx.1,hx.2,hy.1,hy.2]
  have ha1 : (-1 : ℤ) < a := by exact_mod_cast ha.1
  have ha2 : a < (1:ℤ) := by exact_mod_cast ha.2
  have hz : a=0 := by omega
  rw [hz,Int.cast_zero] at h
  linarith

/-- If two actual centered native trajectories start at the same point, the integer
pulse at the next step is forced, as is the next trajectory point. -/
theorem centered_step_unique (x y X Y X' Y' : ℝ) (a b : ℤ)
    (hX : -1/2 ≤ X ∧ X < 1/2) (hX' : -1/2 ≤ X' ∧ X' < 1/2)
    (h1 : X=3*x-4*y+a) (h2 : X'=3*x-4*y+b)
    (h3 : Y= -2*x+3*y-a) (h4 : Y'= -2*x+3*y-b) :
    a=b ∧ X=X' ∧ Y=Y' := by
  have hd : X-X'=(a-b:ℤ) := by push_cast; linarith
  have he := centered_rep_unique X X' (a-b) hX hX' hd
  have hab : (a:ℝ)=(b:ℝ) := by linarith
  have hab' : a=b := by exact_mod_cast hab
  exact ⟨hab',he,by linarith⟩

/-- Binary pulse words cannot collide on a common centered initial point. -/
theorem binary_word_injective_forward (x y X Y : ℕ → ℝ) (a b : ℕ → ℤ)
    (hx : ∀ j, -1/2 ≤ x j ∧ x j < 1/2) (hX : ∀ j, -1/2 ≤ X j ∧ X j < 1/2)
    (ha : ∀ j, x (j+1)=3*x j-4*y j+a j ∧ y (j+1)= -2*x j+3*y j-a j)
    (hb : ∀ j, X (j+1)=3*X j-4*Y j+b j ∧ Y (j+1)= -2*X j+3*Y j-b j)
    (h0 : x 0=X 0 ∧ y 0=Y 0) :
    ∀ j, a j=b j ∧ x j=X j ∧ y j=Y j := by
  have hxy : ∀ j, x j=X j ∧ y j=Y j := by
    intro j
    induction j with
    | zero => exact h0
    | succ j ih =>
      have h1 := (hb j).1
      have h2 := (hb j).2
      rw [← ih.1, ← ih.2] at h1 h2
      obtain ⟨_,he,hf⟩ := centered_step_unique (x j) (y j) (x (j+1)) (y (j+1))
        (X (j+1)) (Y (j+1)) (a j) (b j) (hx (j+1)) (hX (j+1)) (ha j).1 h1 (ha j).2 h2
      exact ⟨he,hf⟩
  intro j
  have h1 := (hb j).1
  have h2 := (hb j).2
  rw [← (hxy j).1, ← (hxy j).2] at h1 h2
  obtain ⟨hab,_,_⟩ := centered_step_unique (x j) (y j) (x (j+1)) (y (j+1))
    (X (j+1)) (Y (j+1)) (a j) (b j) (hx (j+1)) (hX (j+1)) (ha j).1 h1 (ha j).2 h2
  exact ⟨hab,(hxy j).1,(hxy j).2⟩

/-- The square-root cardinal loss from full common-cut Parseval (given its L2 bound).
This is the real nonnegative coefficient-norm inequality before taking square roots. -/
theorem common_cut_cardinal_sq {ι : Type*} (s : Finset ι) (c : ι → ℝ) (E : ℝ)
    (h : ∑ i ∈ s, c i ^ 2 ≤ E^2) :
    (∑ i ∈ s, c i)^2 ≤ (s.card : ℝ)*E^2 := by
  have h1 := Finset.sum_mul_sq_le_sq_mul_sq (s := s) (f := fun _ => (1:ℝ)) (g := c)
  simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at h1
  exact le_trans h1 (mul_le_mul_of_nonneg_left h (Nat.cast_nonneg _))

theorem common_cut_cardinal_norm {ι : Type*} (s : Finset ι) (c : ι → ℝ) (E : ℝ)
    (hE : 0 ≤ E) (hc : ∀ i ∈ s, 0 ≤ c i) (h : ∑ i ∈ s, c i ^ 2 ≤ E^2) :
    ∑ i ∈ s, c i ≤ Real.sqrt (s.card : ℝ)*E := by
  have hs : 0 ≤ ∑ i ∈ s, c i := sum_nonneg hc
  have ht : 0 ≤ Real.sqrt (s.card : ℝ)*E := mul_nonneg (Real.sqrt_nonneg _) hE
  have hsq := common_cut_cardinal_sq s c E h
  have hm : (Real.sqrt (s.card : ℝ)*E)^2 = (s.card : ℝ)*E^2 := by
    rw [mul_pow, Real.sq_sqrt (Nat.cast_nonneg _)]
  rw [← hm] at hsq
  nlinarith

/-- Sorted distance bound used in actual destination-cell counting: the index term
gives the exact quadratic, not a pointwise maximum-occupancy assumption. -/
theorem sorted_cell_cap (q : ℕ) (t B : ℝ) (d : ℕ → ℝ)
    (h : ∀ i ∈ range q, (i:ℝ)+1 ≤ t+B+2*d i) :
    (q:ℝ)^2 ≤ 2*(t+B)*q+4*∑ i ∈ range q, d i := by
  have hind : ∀ n : ℕ, n ≤ q → 2*∑ i ∈ range n, ((i:ℝ)+1) = (n:ℝ)*((n:ℝ)+1) := by
    intro n _
    induction n with
    | zero => simp
    | succ n ih =>
      rw [sum_range_succ, Nat.cast_succ]
      have hh := ih (by omega)
      linarith [show ((n:ℝ)+1)*((n:ℝ)+1+1) =
        (n:ℝ)*((n:ℝ)+1)+2*((n:ℝ)+1) by ring]
  have hs := sum_le_sum h
  have hr : (∑ i ∈ range q, (t+B+2*d i)) = (q:ℝ)*(t+B)+2*∑ i ∈ range q, d i := by
    rw [sum_add_distrib, sum_const, nsmul_eq_mul, card_range, ← mul_sum]
  rw [hr] at hs
  have hq := hind q le_rfl
  have hqn : 0 ≤ (q:ℝ) := Nat.cast_nonneg _
  nlinarith

/-- Exact scalar mixed-leg inequality h_t(s) for a common matching, including a long tail. -/
theorem mixed_leg_h (t s a b : ℝ) (ht : 0 < t) (hs : 0 ≤ s)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : s ≤ a+b) :
    min (4*s^2/t) s ≤ 2*(4*a^2/t+b) := by
  by_cases hshort : b ≤ t/4
  · have hsq : s^2 ≤ (a+b)^2 := by nlinarith
    have hbb : 4*b^2 ≤ b*t := by nlinarith [mul_nonneg hb (show 0 ≤ t-4*b by linarith)]
    apply le_trans (min_le_left _ _)
    apply (div_le_iff₀ ht).mpr
    calc
      4*s^2 ≤ 4*(a+b)^2 := by linarith
      _ ≤ 8*a^2+8*b^2 := by nlinarith [sq_nonneg (a-b)]
      _ ≤ 8*a^2+2*b*t := by linarith
      _ = 2*(4*a^2/t+b)*t := by field_simp; ring
  · have ha' : a ≤ 4*a^2/t+t/16 := by
      have hq : a*t ≤ 4*a^2+t^2/16 := by nlinarith [sq_nonneg (2*a-t/4)]
      have hq' : a ≤ (4*a^2+t^2/16)/t := (le_div_iff₀ ht).mpr hq
      calc a ≤ (4*a^2+t^2/16)/t := hq'
           _ = 4*a^2/t+t/16 := by field_simp
    apply le_trans (min_le_right _ _)
    have ht16 : t/16 ≤ b := by linarith
    linarith

/-- Same-set block Hölder with a common row moment cap. Pointwise AM-GM of
the qth powers gives the bound without any independence hypothesis. -/
theorem same_set_block_bound {ι : Type*} (D : Finset ι) (q : ℕ)
    (hq : 0 < q) (f : ℕ → ι → ℝ) (M : ℝ)
    (hf : ∀ i ∈ range q, ∀ x ∈ D, 0 ≤ f i x)
    (hM : ∀ i ∈ range q, ∑ x ∈ D, (f i x)^q ≤ M) :
    ∑ x ∈ D, ∏ i ∈ range q, f i x ≤ M := by
  have hqr : 0 < (q:ℝ) := by exact_mod_cast hq
  have hweight : ∑ i ∈ range q, (1/(q:ℝ)) = 1 := by
    rw [sum_const, card_range, nsmul_eq_mul]
    field_simp
  have hpoint : ∀ x ∈ D, ∏ i ∈ range q, f i x ≤
      ∑ i ∈ range q, (1/(q:ℝ))*(f i x)^q := by
    intro x hx
    have h := Real.geom_mean_le_arith_mean_weighted (range q)
      (fun _ => 1/(q:ℝ)) (fun i => (f i x)^q)
      (fun i _ => by positivity) hweight (fun i hi => pow_nonneg (hf i hi x hx) _)
    have he : (∏ i ∈ range q, ((f i x)^q)^(1/(q:ℝ))) =
        ∏ i ∈ range q, f i x := by
      apply prod_congr rfl
      intro i hi
      rw [← Real.rpow_natCast, ← Real.rpow_mul (hf i hi x hx)]
      rw [show (q:ℝ)*(1/(q:ℝ)) = 1 by field_simp, Real.rpow_one]
    rw [he] at h
    exact h
  calc
    ∑ x ∈ D, ∏ i ∈ range q, f i x
      ≤ ∑ x ∈ D, ∑ i ∈ range q, (1/(q:ℝ))*(f i x)^q := sum_le_sum hpoint
    _ = ∑ i ∈ range q, (1/(q:ℝ)) * ∑ x ∈ D, (f i x)^q := by
      rw [sum_comm]
      simp_rw [mul_sum]
    _ ≤ ∑ i ∈ range q, (1/(q:ℝ))*M := sum_le_sum (fun i hi =>
      mul_le_mul_of_nonneg_left (hM i hi) (by positivity))
    _ = M := by rw [← sum_mul, hweight, one_mul]

/-- Actual exponential budget on same displacement set; omitted dates are handled
by the support lower bound, not by a fictitious independent block model. -/
theorem same_set_exp_budget {ι : Type*} (D : Finset ι) (q : ℕ)
    (hq : 0 < q) (σ : ι → ℝ) (support : ℕ → ι → ℝ) (g M : ℝ)
    (hg : 0 ≤ g) (hs : ∀ x ∈ D, ∑ i ∈ range q, support i x ≤ σ x)
    (hM : ∀ i ∈ range q, ∑ x ∈ D, Real.exp (-(g*(q:ℝ))*support i x) ≤ M) :
    ∑ x ∈ D, Real.exp (-g*σ x) ≤ M := by
  have hh := same_set_block_bound D q hq (fun i x => Real.exp (-g*support i x)) M
      (fun i hi x hx => (Real.exp_pos _).le) (fun i hi => by
        simpa only [← Real.exp_nat_mul, show ∀ z : ℝ, (q:ℝ)*(-g*z)=-(g*(q:ℝ))*z by intro; ring] using hM i hi)
  calc
    ∑ x ∈ D, Real.exp (-g*σ x)
      ≤ ∑ x ∈ D, ∏ i ∈ range q, Real.exp (-g*support i x) := by
        apply sum_le_sum
        intro x hx
        rw [← Real.exp_sum, ← mul_sum]
        exact Real.exp_le_exp.mpr (mul_le_mul_of_nonpos_left (hs x hx) (neg_nonpos.mpr hg))
    _ ≤ M := hh

/-- Geometric dyadic moment sums with the exact endpoints exploited by transport. -/
theorem dyadic_sum (J : ℕ) : ∑ j ∈ range J, (2:ℝ)^j = 2^J-1 := by
  induction J with
  | zero => simp
  | succ J ih => rw [sum_range_succ, ih, pow_succ]; ring

theorem dyadic_square_sum (J : ℕ) : 3*(∑ j ∈ range J, ((2:ℝ)^j)^2) = (2:ℝ)^(2*J)-1 := by
  induction J with
  | zero => simp
  | succ J ih =>
    rw [sum_range_succ, show 2*(J+1)=2*J+2 by omega, pow_add]
    rw [show (2:ℝ)^(2*J)=((2:ℝ)^J)^2 by rw [mul_comm, pow_mul]] at ih ⊢
    norm_num
    linarith

/-- General finite dyadic trace budget from a pointwise octave estimate. -/
theorem octave_mean_budget {ι : Type*} (A : Finset ι) (s : ι → ℝ) (N B : ℝ) (J : ℕ)
    (hN : 0 < N) (hB : 0 ≤ B) (hs : ∀ i ∈ A, 0 ≤ s i)
    (hJ : (2:ℝ)^J ≤ N/2)
    (E : ℕ → ℝ)
    (hE : ∀ j ∈ range J, E j ≤ (558+396*B*(2:ℝ)^j/N) * ∑ i ∈ A, s i) :
    ∑ j ∈ range J, E j ≤ (558*(J:ℝ)+198*B)*(∑ i ∈ A, s i) := by
  have hs' : 0 ≤ ∑ i ∈ A, s i := sum_nonneg hs
  have hcoeff : ∑ j ∈ range J, (558+396*B*(2:ℝ)^j/N) ≤ 558*(J:ℝ)+198*B := by
    rw [sum_add_distrib, sum_const, card_range, nsmul_eq_mul]
    have he : (∑ j ∈ range J, 396*B*(2:ℝ)^j/N) =
      (396*B/N)*(2^J-1) := by
      simp_rw [show ∀ j : ℕ, 396*B*(2:ℝ)^j/N=(396*B/N)*(2:ℝ)^j by intro; ring]
      rw [← mul_sum, dyadic_sum]
    rw [he]
    have h1 : (2:ℝ)^J-1 ≤ N/2 := by linarith
    have h2 := mul_le_mul_of_nonneg_left h1 (show 0 ≤ 396*B/N by positivity)
    have hf : 396*B/N*(N/2)=198*B := by field_simp; ring
    rw [hf] at h2
    linarith
  calc
    ∑ j ∈ range J, E j ≤ ∑ j ∈ range J, (558+396*B*(2:ℝ)^j/N)*∑ i ∈ A, s i := sum_le_sum hE
    _ = (∑ j ∈ range J, (558+396*B*(2:ℝ)^j/N))*(∑ i ∈ A, s i) := (sum_mul ..).symm
    _ ≤ _ := mul_le_mul_of_nonneg_right hcoeff hs'

/-- Exact cap for all nonnegative energy values once the matched W2/W1 transfer
has given the advertised squared difference and the reference bound. -/
theorem literal_transport_cap (x y : ℝ) (hx : 0 ≤ x) (_hy : 0 ≤ y)
    (h : (x-y)^2 < 8765105088/1000000) (href : y^2 < 14) : x^2 < 9500 := by
  have h₁ : x-y < 937/10 := by
    by_contra! hh
    nlinarith [sq_nonneg (x-y-937/10)]
  have h₂ : y < 15/4 := by
    by_contra! hh
    nlinarith [sq_nonneg (y-15/4)]
  have h₃ : x < 937/10+15/4 := by linarith
  nlinarith

/-- Full two-leg finite prefix summation from the proved octave interface.
Here A is the sum of squared small-leg distances, D the sum of large-leg distances. -/
theorem octave_mixed_budget (N B A D : ℝ) (J : ℕ)
    (hN : 0 < N) (hB : 0 ≤ B) (hA : 0 ≤ A) (hD : 0 ≤ D)
    (hJ : (2:ℝ)^J ≤ N/2) (E : ℕ → ℝ)
    (hE : ∀ j ∈ range J, E j ≤ (558+396*B*(2:ℝ)^j/N) *
      (8*A*(2:ℝ)^j/N+2*D)) :
    ∑ j ∈ range J, E j ≤ 8*(279+33*B)*A+2*(558*(J:ℝ)+198*B)*D := by
  have hfirst : ∑ j ∈ range J, (2:ℝ)^j ≤ N/2 := by rw [dyadic_sum]; linarith
  have hsecond : ∑ j ∈ range J, ((2:ℝ)^j)^2 ≤ N^2/12 := by
    have hs := dyadic_square_sum J
    rw [show (2:ℝ)^(2*J)=((2:ℝ)^J)^2 by rw [mul_comm 2 J, pow_mul]] at hs
    have hpow : 0 ≤ (2:ℝ)^J := by positivity
    have hsq : ((2:ℝ)^J)^2 ≤ (N/2)^2 := by nlinarith
    nlinarith
  have hexpand : (∑ j ∈ range J, (558+396*B*(2:ℝ)^j/N) *
      (8*A*(2:ℝ)^j/N+2*D)) =
      1116*D*(J:ℝ) + (4464*A+792*B*D)/N*(∑ j ∈ range J, (2:ℝ)^j)
       + (3168*B*A/N^2)*(∑ j ∈ range J, ((2:ℝ)^j)^2) := by
    simp_rw [show ∀ j : ℕ, (558+396*B*(2:ℝ)^j/N)*(8*A*(2:ℝ)^j/N+2*D) =
      1116*D+(4464*A+792*B*D)/N*(2:ℝ)^j+(3168*B*A/N^2)*((2:ℝ)^j)^2 by intro; ring]
    simp only [sum_add_distrib,sum_const,card_range,nsmul_eq_mul,← mul_sum]
    ring
  have h1 := mul_le_mul_of_nonneg_left hfirst (show 0 ≤ (4464*A+792*B*D)/N by positivity)
  have h2 := mul_le_mul_of_nonneg_left hsecond (show 0 ≤ 3168*B*A/N^2 by positivity)
  rw [show (4464*A+792*B*D)/N*(N/2) = 2232*A+396*B*D by field_simp; ring] at h1
  rw [show 3168*B*A/N^2*(N^2/12) = 264*B*A by field_simp; ring] at h2
  calc
    ∑ j ∈ range J, E j ≤ ∑ j ∈ range J, (558+396*B*(2:ℝ)^j/N)*(8*A*(2:ℝ)^j/N+2*D) := sum_le_sum hE
    _ = _ := hexpand
    _ ≤ _ := by linarith

/-- Derive the mixed common-matching octave interface directly from h_t and
finite energy weights, rather than assuming two unrelated optimal couplings. -/
theorem common_matching_octave {ι : Type*} (C : Finset ι) (s a b : ι → ℝ)
    (N B K : ℝ) (hN : 0 < N) (hB : 0 ≤ B) (hK : 0 < K)
    (hs : ∀ i ∈ C, 0 ≤ s i) (ha : ∀ i ∈ C, 0 ≤ a i) (hb : ∀ i ∈ C, 0 ≤ b i)
    (h : ∀ i ∈ C, s i ≤ a i+b i) (E : ℝ)
    (he : E ≤ (558+396*B*K/N) * ∑ i ∈ C, min (4*(s i)^2/(N/K)) (s i)) :
    E ≤ (558+396*B*K/N) * (8*(∑ i ∈ C, (a i)^2)*K/N+2*∑ i ∈ C, b i) := by
  have hp : 0 ≤ 558+396*B*K/N := by positivity
  have hh : (∑ i ∈ C, min (4*(s i)^2/(N/K)) (s i)) ≤
      8*(∑ i ∈ C, (a i)^2)*K/N+2*∑ i ∈ C, b i := by
    calc
      ∑ i ∈ C, min (4*(s i)^2/(N/K)) (s i)
        ≤ ∑ i ∈ C, 2*(4*(a i)^2/(N/K)+b i) := sum_le_sum (fun i hi =>
          mixed_leg_h (N/K) (s i) (a i) (b i) (div_pos hN hK) (hs i hi) (ha i hi) (hb i hi) (h i hi))
      _ = _ := by
        simp_rw [show ∀ i, 2*(4*(a i)^2/(N/K)+b i)=8*K/N*(a i)^2+2*b i by intro; field_simp; ring]
        rw [sum_add_distrib,← mul_sum,← mul_sum]
        ring
  exact le_trans he (mul_le_mul_of_nonneg_left hh hp)

/-- Algebraic square root provides the required pulse parameter. -/
theorem sqrt_two_parameters : (Real.sqrt 2)^2 = 2 ∧ 0 < Real.sqrt 2 := by
  exact ⟨Real.sq_sqrt (by norm_num),Real.sqrt_pos.2 (by norm_num)⟩

/-- Integer pulse prescribed cyclically by a support subset of the rooted period. -/
def periodicDigit (m : ℕ) (I : Finset ℕ) (j : ℤ) : ℤ :=
  if (j%(m:ℤ)).toNat ∈ I then 1 else 0

theorem periodicDigit_period (m : ℕ) (I : Finset ℕ) (j : ℤ) :
    periodicDigit m I (j+(m:ℤ)) = periodicDigit m I j := by
  unfold periodicDigit
  rw [Int.add_emod_right]

theorem periodicDigit_native_date (m : ℕ) (I : Finset ℕ) (j : ℕ) (hj : j < m) :
    periodicDigit m I (j:ℤ) = if j ∈ I then 1 else 0 := by
  unfold periodicDigit
  rw [Int.emod_eq_of_lt (by exact_mod_cast Nat.zero_le j) (by exact_mod_cast hj), Int.toNat_natCast]

/-- Distinct prescribed supports actually give a finite set of binomial(m,k)
different centered initial points with native cyclic lifts and exact integer pulses.
This is a constructive lower count of the binary sphere, not a count of all physical shifts. -/
theorem binary_sphere_count (m k : ℕ) (hm : 0 < m) :
    ∃ C : Finset (ℝ×ℝ), C.card = m.choose k ∧
      ∀ p ∈ C, ∃ I : Finset ℕ, I ⊆ range m ∧ I.card = k ∧
        ∃ x y : ℤ → ℝ, p=(x 0,y 0) ∧
          (∀ j, x (j+(m:ℤ))=x j ∧ y (j+(m:ℤ))=y j) ∧
          (∀ j, -1/2 ≤ x j ∧ x j < 1/2 ∧ -1/2 ≤ y j ∧ y j < 1/2) ∧
          (∀ j, x (j+1)=3*x j-4*y j+(periodicDigit m I j:ℝ) ∧
            y (j+1)= -2*x j+3*y j-(periodicDigit m I j:ℝ)) := by
  classical
  let C0 := (range m).powersetCard k
  have hex : ∀ I : Finset ℕ, ∃ x y : ℤ → ℝ,
      (∀ j, x (j+(m:ℤ))=x j ∧ y (j+(m:ℤ))=y j) ∧
      (∀ j, -1/2 ≤ x j ∧ x j < 1/2 ∧ -1/2 ≤ y j ∧ y j < 1/2) ∧
      (∀ j, x (j+1)=3*x j-4*y j+(periodicDigit m I j:ℝ) ∧
        y (j+1)= -2*x j+3*y j-(periodicDigit m I j:ℝ)) := by
    intro I
    apply binary_cyclic_lift (Real.sqrt 2) m (fun j => (periodicDigit m I j:ℝ))
      sqrt_two_parameters.1 sqrt_two_parameters.2 hm
    · intro j
      unfold periodicDigit
      split <;> simp
    · intro j
      rw [periodicDigit_period]
  choose x y h using hex
  let F := fun I : Finset ℕ => (x I 0,y I 0)
  have hinj : Set.InjOn F (↑C0 : Set (Finset ℕ)) := by
    intro I hI T hT heq
    have hI0 : I ⊆ range m := (mem_powersetCard.mp hI).1
    have hT0 : T ⊆ range m := (mem_powersetCard.mp hT).1
    have hx0 : x I 0=x T 0 := congrArg Prod.fst heq
    have hy0 : y I 0=y T 0 := congrArg Prod.snd heq
    have hi := binary_word_injective_forward
      (fun j => x I (j:ℤ)) (fun j => y I (j:ℤ)) (fun j => x T (j:ℤ)) (fun j => y T (j:ℤ))
      (fun j => periodicDigit m I (j:ℤ)) (fun j => periodicDigit m T (j:ℤ))
      (fun j => ⟨((h I).2.1 j).1, ((h I).2.1 j).2.1⟩)
      (fun j => ⟨((h T).2.1 j).1, ((h T).2.1 j).2.1⟩)
      (fun j => by simpa only [Nat.cast_add,Nat.cast_one] using (h I).2.2 (j:ℤ))
      (fun j => by simpa only [Nat.cast_add,Nat.cast_one] using (h T).2.2 (j:ℤ))
      ⟨hx0,hy0⟩
    ext j
    by_cases hj : j<m
    · have hj' := (hi j).1
      rw [periodicDigit_native_date m I j hj,periodicDigit_native_date m T j hj] at hj'
      by_cases hji : j∈I <;> by_cases hjt : j∈T <;> simp_all
    · exact ⟨fun hmem => False.elim (hj (mem_range.mp (hI0 hmem))),
        fun hmem => False.elim (hj (mem_range.mp (hT0 hmem)))⟩
  refine ⟨C0.image F, ?_, ?_⟩
  · rw [card_image_iff.mpr hinj]
    simp [C0, card_powersetCard]
  · intro p hp
    obtain ⟨I,hI,rfl⟩ := mem_image.mp hp
    exact ⟨I,(mem_powersetCard.mp hI).1,(mem_powersetCard.mp hI).2,x I,y I,rfl,h I⟩

/-- Exact support generating function for a nonzero word family (given the
combinatorial count bound on each support fibre). In particular no zero term is
accidentally charged to the detector of nonzero displacements. -/
theorem weighted_support_count {ι : Type*} (D : Finset ι) (t A : ℕ) (s : ι → ℕ)
    (z : ℝ) (hz : 0 ≤ z) (hs : ∀ b ∈ D, 0 < s b ∧ s b ≤ t)
    (hc : ∀ k ∈ range (t+1), (D.filter (fun b => s b=k)).card ≤ t.choose k * A^k) :
    ∑ b ∈ D, z^(s b) ≤ (1+(A:ℝ)*z)^t-1 := by
  classical
  have hmap : ∀ b ∈ D, s b ∈ range (t+1) := fun b hb => mem_range.mpr (Nat.lt_succ_of_le (hs b hb).2)
  rw [← sum_fiberwise_of_maps_to' hmap (fun k => z^k)]
  have hc0 : D.filter (fun b => s b=0) = ∅ := by
    apply eq_empty_iff_forall_notMem.mpr
    intro b hb
    exact (Nat.ne_of_gt (hs b (mem_filter.mp hb).1).1) (mem_filter.mp hb).2
  have hzpow := fun k : ℕ => pow_nonneg hz k
  let f := fun k : ℕ => (t.choose k : ℝ)*((A:ℝ)*z)^k
  have hf : ∑ k ∈ range (t+1), f k = (1+(A:ℝ)*z)^t := by
    rw [add_comm 1 ((A:ℝ)*z), add_pow]
    apply sum_congr rfl
    intro k hk
    simp [f, mul_comm]
  have h0 : 0 ∈ range (t+1) := by simp
  have he : ∑ k ∈ range (t+1), (if k=0 then (0:ℝ) else f k) =
      (∑ k ∈ range (t+1), f k)-1 := by
    have h : ∀ k ∈ range (t+1), (if k=0 then (0:ℝ) else f k) = f k-(if k=0 then 1 else 0) := by
      intro k hk
      split <;> simp_all [f]
    rw [sum_congr rfl h, sum_sub_distrib]
    simp [h0]
  calc
    ∑ k ∈ range (t+1), ∑ b ∈ D with s b=k, z^k ≤
      ∑ k ∈ range (t+1), (if k=0 then (0:ℝ) else f k) := by
        apply sum_le_sum
        intro k hk
        by_cases h : k=0
        · subst k
          simp [hc0]
        · rw [if_neg h, sum_const, nsmul_eq_mul]
          have hh : ((D.filter (fun b => s b=k)).card:ℝ) ≤ (t.choose k:ℝ)*(A:ℝ)^k := by
            exact_mod_cast hc k hk
          exact le_trans (mul_le_mul_of_nonneg_right hh (hzpow k)) (by simp [f,mul_pow,mul_assoc])
    _ = _ := by rw [he,hf]

/-- The homogeneous native recurrence has no nonzero real periodic initial vector.
Both diagonalized eigendirections are treated, not a determinant numerical test. -/
theorem homogeneous_periodic_zero (s : ℝ) (m : ℕ) (x y : ℕ → ℝ)
    (hs : s^2=2) (hsp : 0 < s) (hm : 0 < m)
    (hstep : ∀ j, x (j+1)=3*x j-4*y j ∧ y (j+1)= -2*x j+3*y j)
    (hper : x m=x 0 ∧ y m=y 0) :
    x 0=0 ∧ y 0=0 := by
  obtain ⟨hr,hr1,_,_,_,_⟩ := pulse_parameters s hs hsp
  have hs' : 1 < 3+2*s := by linarith
  have hstable : ∀ j, x j+s*y j=(3-2*s)^j*(x 0+s*y 0) := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      have h := hstep j
      rw [h.1,h.2, pow_succ, mul_comm ((3-2*s)^j) (3-2*s),mul_assoc,← ih]
      nlinarith [congrArg (fun z : ℝ => z*y j) hs]
  have hunstable : ∀ j, x j-s*y j=(3+2*s)^j*(x 0-s*y 0) := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      have h := hstep j
      rw [h.1,h.2,pow_succ,mul_comm ((3+2*s)^j) (3+2*s),mul_assoc,← ih]
      nlinarith [congrArg (fun z : ℝ => z*y j) hs]
  have hS := hstable m
  have hU := hunstable m
  rw [hper.1,hper.2] at hS hU
  have hSl : (3-2*s)^m < 1 := pow_lt_one₀ hr.le hr1 (Nat.ne_of_gt hm)
  have hUl : 1 < (3+2*s)^m := one_lt_pow₀ hs' (Nat.ne_of_gt hm)
  have hS0 : x 0+s*y 0=0 := by
    have h : ((3-2*s)^m-1)*(x 0+s*y 0)=0 := by nlinarith
    exact (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr (ne_of_lt hSl))
  have hU0 : x 0-s*y 0=0 := by
    have h : ((3+2*s)^m-1)*(x 0-s*y 0)=0 := by nlinarith
    exact (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr (ne_of_gt hUl))
  have hy : s*y 0=0 := by linarith
  exact ⟨by linarith,(mul_eq_zero.mp hy).resolve_left (ne_of_gt hsp)⟩

/-- Any actual prescribed cyclic two-coordinate carry word determines its initial
real centered lift uniquely, even for nonbinary and repeated words. -/
theorem cyclic_word_initial_unique (m : ℕ) (x y X Y a b : ℕ → ℝ) (hm : 0 < m)
    (hstep : ∀ j, x (j+1)=3*x j-4*y j+a j ∧ y (j+1)= -2*x j+3*y j+b j)
    (hstep' : ∀ j, X (j+1)=3*X j-4*Y j+a j ∧ Y (j+1)= -2*X j+3*Y j+b j)
    (hper : x m=x 0 ∧ y m=y 0) (hper' : X m=X 0 ∧ Y m=Y 0) :
    x 0=X 0 ∧ y 0=Y 0 := by
  have h := homogeneous_periodic_zero (Real.sqrt 2) m (fun j => x j-X j) (fun j => y j-Y j)
    sqrt_two_parameters.1 sqrt_two_parameters.2 hm
    (fun j => by
      have h1:=hstep j
      have h2:=hstep' j
      constructor <;> linarith [h1.1,h1.2,h2.1,h2.2])
    (by constructor <;> simp only [hper.1,hper.2,hper'.1,hper'.2])
  exact ⟨sub_eq_zero.mp h.1,sub_eq_zero.mp h.2⟩

/-- Full finite nonzero same-set exponential combinatorial bracket (TRACE1861).
The only inputs are support lower bound and fibre counts for each block.
No independence is assumed between blocks. -/
theorem same_set_nonzero_carry_bracket {ι : Type*} (D : Finset ι) (q t A : ℕ)
    (hq : 0 < q) (support : ℕ → ι → ℕ) (σ : ι → ℝ) (g : ℝ)
    (hg : 0 ≤ g)
    (hs : ∀ b ∈ D, ∑ i ∈ range q, (support i b : ℝ) ≤ σ b)
    (hblock : ∀ i ∈ range q, ∀ b ∈ D, 0 < support i b ∧ support i b ≤ t)
    (hc : ∀ i ∈ range q, ∀ k ∈ range (t+1),
      (D.filter (fun b => support i b=k)).card ≤ t.choose k * A^k) :
    ∑ b ∈ D, Real.exp (-g*σ b) ≤ (1+(A:ℝ)*Real.exp (-g*(q:ℝ)))^t-1 := by
  apply same_set_exp_budget D q hq σ (fun i b => (support i b:ℝ)) g _ hg hs
  intro i hi
  have h := weighted_support_count D t A (support i) (Real.exp (-g*(q:ℝ)))
    (Real.exp_pos _).le (hblock i hi) (hc i hi)
  simp_rw [← Real.exp_nat_mul] at h
  simp_rw [show ∀ k : ℕ, (k:ℝ)*(-g*(q:ℝ))=-(g*(q:ℝ))*(k:ℝ) by intro; ring] at h
  exact h

/-- Finite positive pushforward price: a genuine bounded fibre count gives the
kernel-cardinality multiplier without assuming an independent distribution. -/
theorem positive_pushforward_price {ι κ : Type*} [DecidableEq κ]
    (A : Finset ι) (D : Finset κ) (P : ι → κ) (K : ℕ)
    (w : ι → ℝ) (v : κ → ℝ)
    (hm : ∀ a ∈ A, P a ∈ D)
    (hw : ∀ a ∈ A, w a ≤ v (P a))
    (hv : ∀ b ∈ D, 0 ≤ v b)
    (hk : ∀ b ∈ D, (A.filter (fun a => P a=b)).card ≤ K) :
    ∑ a ∈ A, w a ≤ (K:ℝ)*∑ b ∈ D, v b := by
  calc
    ∑ a ∈ A, w a ≤ ∑ a ∈ A, v (P a) := sum_le_sum hw
    _ = ∑ b ∈ D, ∑ a ∈ A with P a=b, v b := (sum_fiberwise_of_maps_to' hm v).symm
    _ ≤ ∑ b ∈ D, (K:ℝ)*v b := by
      apply sum_le_sum
      intro b hb
      rw [sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast hk b hb) (hv b hb)
    _ = _ := (mul_sum ..).symm

end Bgs.CarryTransportConstituents

#print axioms Bgs.CarryTransportConstituents.denominator_separation
#print axioms Bgs.CarryTransportConstituents.denominator_midpoint_zero
#print axioms Bgs.CarryTransportConstituents.carry_budget_sum
#print axioms Bgs.CarryTransportConstituents.carry_weight_bound
#print axioms Bgs.CarryTransportConstituents.backSum_last
#print axioms Bgs.CarryTransportConstituents.backSum_nonneg
#print axioms Bgs.CarryTransportConstituents.backSum_upper
#print axioms Bgs.CarryTransportConstituents.stableSum_step
#print axioms Bgs.CarryTransportConstituents.stableSum_nonneg
#print axioms Bgs.CarryTransportConstituents.stableSum_upper
#print axioms Bgs.CarryTransportConstituents.backSum_period
#print axioms Bgs.CarryTransportConstituents.stableSum_period
#print axioms Bgs.CarryTransportConstituents.unstableSum_step
#print axioms Bgs.CarryTransportConstituents.unstableSum_period
#print axioms Bgs.CarryTransportConstituents.pulse_parameters
#print axioms Bgs.CarryTransportConstituents.binary_chart
#print axioms Bgs.CarryTransportConstituents.native_pulse_step
#print axioms Bgs.CarryTransportConstituents.binary_cyclic_lift
#print axioms Bgs.CarryTransportConstituents.centered_rep_unique
#print axioms Bgs.CarryTransportConstituents.centered_step_unique
#print axioms Bgs.CarryTransportConstituents.binary_word_injective_forward
#print axioms Bgs.CarryTransportConstituents.common_cut_cardinal_sq
#print axioms Bgs.CarryTransportConstituents.common_cut_cardinal_norm
#print axioms Bgs.CarryTransportConstituents.sorted_cell_cap
#print axioms Bgs.CarryTransportConstituents.mixed_leg_h
#print axioms Bgs.CarryTransportConstituents.same_set_block_bound
#print axioms Bgs.CarryTransportConstituents.same_set_exp_budget
#print axioms Bgs.CarryTransportConstituents.dyadic_sum
#print axioms Bgs.CarryTransportConstituents.dyadic_square_sum
#print axioms Bgs.CarryTransportConstituents.octave_mean_budget
#print axioms Bgs.CarryTransportConstituents.literal_transport_cap
#print axioms Bgs.CarryTransportConstituents.octave_mixed_budget
#print axioms Bgs.CarryTransportConstituents.common_matching_octave
#print axioms Bgs.CarryTransportConstituents.sqrt_two_parameters
#print axioms Bgs.CarryTransportConstituents.periodicDigit_period
#print axioms Bgs.CarryTransportConstituents.periodicDigit_native_date
#print axioms Bgs.CarryTransportConstituents.binary_sphere_count
#print axioms Bgs.CarryTransportConstituents.weighted_support_count
#print axioms Bgs.CarryTransportConstituents.homogeneous_periodic_zero
#print axioms Bgs.CarryTransportConstituents.cyclic_word_initial_unique
#print axioms Bgs.CarryTransportConstituents.same_set_nonzero_carry_bracket
#print axioms Bgs.CarryTransportConstituents.positive_pushforward_price

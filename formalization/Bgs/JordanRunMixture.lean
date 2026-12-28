import Bgs.HardMonitorJordanMixtureFinite
import Mathlib.MeasureTheory.Measure.Real
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Topology.Algebra.InfiniteSum.Real
import Mathlib.Topology.Algebra.InfiniteSum.NatInt
import Mathlib.Data.Int.Interval
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The measurable stationary-event algebra, convergent run-weight telescopes
and exact finite Jordan walk counts used in TRACE-1830. The exponential
survival estimate and actual native fixed-word trace limit remain
analytic premises, not conclusions of this module.
-/
namespace Bgs.JordanRunMixture
open scoped BigOperators Topology
open Set MeasureTheory Filter

/-- Event of T+1 consecutive successes starting at signed date a. -/
def runEvent {Ω : Type*} (I : ℤ → Set Ω) (a : ℤ) : ℕ → Set Ω
  | 0 => I a
  | n+1 => runEvent I a n ∩ I (a+↑(n+1))

theorem runEvent_left {Ω : Type*} (I : ℤ → Set Ω) (a : ℤ) (n : ℕ) :
    runEvent I a (n+1) = I a ∩ runEvent I (a+1) n := by
  induction n with
  | zero => simp [runEvent]
  | succ n ih =>
    rw [runEvent,ih,runEvent]
    have he : a + ↑(n+1+1) = a+1+↑(n+1) := by push_cast; ring
    rw [he,Set.inter_assoc]

theorem runEvent_measurable {Ω : Type*} [MeasurableSpace Ω] (I : ℤ → Set Ω)
    (hI : ∀ a, MeasurableSet (I a)) (a : ℤ) (n : ℕ) :
    MeasurableSet (runEvent I a n) := by
  induction n with
  | zero => exact hI a
  | succ n ih => exact ih.inter (hI _)

/-- p_T in the source, and one-step difference/length T+1 run weight. -/
noncomputable def survival {Ω : Type*} [MeasurableSpace Ω]
    (μ : Measure Ω) (I : ℤ → Set Ω) (n : ℕ) : ℝ :=
  μ.real (runEvent I 0 n)
def delta (p : ℕ → ℝ) (n : ℕ) : ℝ := p n - p (n+1)
def runWeight (p : ℕ → ℝ) (n : ℕ) : ℝ := p n - 2*p (n+1) + p (n+2)

theorem weight_difference (p : ℕ → ℝ) (n : ℕ) :
    runWeight p n = delta p n - delta p (n+1) := by
  unfold runWeight delta
  ring_nf

/-- Exact inclusion-exclusion for a stationary run: w_(n+1) is the
measure of the event with a failed site immediately before and after
the n+1 surviving sites. Stationarity is stated only as equality of
run-event probabilities under translation, which is the needed premise. -/
theorem stationary_run_weight {Ω : Type*} [MeasurableSpace Ω]
    (μ : Measure Ω) [IsFiniteMeasure μ] (I : ℤ → Set Ω)
    (hI : ∀ a, MeasurableSet (I a))
    (hstationary : ∀ a n, μ.real (runEvent I a n) = survival μ I n)
    (n : ℕ) :
    runWeight (survival μ I) n =
      μ.real (runEvent I 0 n \ (I (-1) ∪ I (↑(n+1)))) := by
  let A := runEvent I 0 n
  let B := I (-1) ∩ A
  let C := A ∩ I (↑(n+1))
  have hA : MeasurableSet A := runEvent_measurable I hI 0 n
  have hB : MeasurableSet B := (hI _).inter hA
  have hC : MeasurableSet C := hA.inter (hI _)
  have hBA : B ⊆ A := inter_subset_right
  have hCA : C ⊆ A := inter_subset_left
  have hbe : B = runEvent I (-1) (n+1) := by
    rw [runEvent_left]
    simp [B,A]
  have hce : C = runEvent I 0 (n+1) := by simp [C,A,runEvent]
  have hboth : B∩C = runEvent I (-1) (n+2) := by
    rw [show n+2=(n+1)+1 by omega,runEvent_left]
    change B ∩ C = I (-1) ∩ runEvent I 0 (n+1)
    rw [← hce]
    ext ω
    simp [B,C]
    tauto
  have hset : A \ (I (-1) ∪ I (↑(n+1))) = A \ (B∪C) := by
    ext ω
    simp [B,C]
    tauto
  have hb : μ.real B = survival μ I (n+1) := by rw [hbe,hstationary]
  have hc : μ.real C = survival μ I (n+1) := by rw [hce,hstationary]
  have hbc : μ.real (B∩C) = survival μ I (n+2) := by rw [hboth,hstationary]
  have hsum := measureReal_union_add_inter (μ:=μ) (s:=B) (t:=C) hC
  change runWeight (survival μ I) n = μ.real (A \ (I (-1) ∪ I (↑(n+1))))
  rw [hset,measureReal_sdiff (union_subset hBA hCA) (hB.union hC)]
  rw [hb,hc,hbc] at hsum
  unfold runWeight
  change μ.real A - 2*survival μ I (n+1) + survival μ I (n+2) = _
  linarith

theorem stationary_survival_nonneg {Ω : Type*} [MeasurableSpace Ω]
    (μ : Measure Ω) (I : ℤ → Set Ω) (n : ℕ) :
    0 ≤ survival μ I n := measureReal_nonneg

theorem stationary_survival_decreasing {Ω : Type*} [MeasurableSpace Ω]
    (μ : Measure Ω) [IsFiniteMeasure μ] (I : ℤ → Set Ω) (n : ℕ) :
    survival μ I (n+1) ≤ survival μ I n := by
  unfold survival
  exact measureReal_mono inter_subset_left

theorem stationary_weight_nonneg {Ω : Type*} [MeasurableSpace Ω]
    (μ : Measure Ω) [IsFiniteMeasure μ] (I : ℤ → Set Ω)
    (hI : ∀ a, MeasurableSet (I a))
    (hstationary : ∀ a n, μ.real (runEvent I a n) = survival μ I n)
    (n : ℕ) : 0 ≤ runWeight (survival μ I) n := by
  rw [stationary_run_weight μ I hI hstationary]
  exact measureReal_nonneg

/-- Finite difference telescoping, retaining the exact terminal term. -/
theorem delta_sum_range (p : ℕ → ℝ) (T N : ℕ) :
    ∑ j ∈ Finset.range N, delta p (T+j) = p T - p (T+N) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ,ih]
    simp [delta,Nat.add_assoc]

theorem weight_sum_range (p : ℕ → ℝ) (T N : ℕ) :
    ∑ j ∈ Finset.range N, runWeight p (T+j) =
      delta p T - delta p (T+N) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ,ih,weight_difference]
    simp [Nat.add_assoc]

/-- The finite weighted run-mixture sum has a boundary correction. Dropping
it at finite cutoff would be false; its vanishing is proved below. -/
theorem weighted_run_sum_range (p : ℕ → ℝ) (T N : ℕ) :
    ∑ j ∈ Finset.range N, (↑j+1 : ℝ)*runWeight p (T+j) =
      p T - p (T+N) - (N:ℝ)*delta p (T+N) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ,ih]
    simp only [runWeight,delta,Nat.cast_succ,Nat.add_assoc]
    ring

/-- Exponential decay makes both the first and length-weighted terminal
remainders vanish; this is derived by real analytic limits. -/
theorem exponential_terminal_limits (p : ℕ → ℝ) (C r : ℝ)
    (hr0 : 0 ≤ r) (hr1 : r < 1)
    (hp0 : ∀ n, 0 ≤ p n) (hmono : ∀ n, p (n+1) ≤ p n)
    (hupper : ∀ n, p n ≤ C*r^n) (T : ℕ) :
    Tendsto (fun N : ℕ => p (T+N)) atTop (𝓝 0) ∧
    Tendsto (fun N : ℕ => delta p (T+N)) atTop (𝓝 0) ∧
    Tendsto (fun N : ℕ => (N:ℝ)*delta p (T+N)) atTop (𝓝 0) := by
  have hgeom : Tendsto (fun N : ℕ => C*r^(T+N)) atTop (𝓝 0) := by
    have h := (tendsto_pow_atTop_nhds_zero_of_lt_one hr0 hr1).const_mul (C*r^T)
    simpa [pow_add,mul_assoc] using h
  have hdecay : Tendsto (fun N : ℕ => p (T+N)) atTop (𝓝 0) :=
    squeeze_zero (fun N => hp0 _) (fun N => hupper _) hgeom
  have hd0 : ∀ N, 0 ≤ delta p N := fun N => sub_nonneg.mpr (hmono N)
  have hdp : ∀ N, delta p N ≤ p N := fun N => sub_le_self _ (hp0 _)
  have hdelta : Tendsto (fun N : ℕ => delta p (T+N)) atTop (𝓝 0) :=
    squeeze_zero (fun N => hd0 _) (fun N => hdp _) hdecay
  have hgeomN : Tendsto (fun N : ℕ => (N:ℝ)*(C*r^(T+N))) atTop (𝓝 0) := by
    have h := (tendsto_self_mul_const_pow_of_lt_one hr0 hr1).const_mul (C*r^T)
    apply (show Tendsto (fun N : ℕ => (C*r^T)*((N:ℝ)*r^N)) atTop (𝓝 0) from by simpa using h).congr
    intro N
    rw [pow_add]
    ring
  refine ⟨hdecay,hdelta,squeeze_zero (fun N => mul_nonneg (Nat.cast_nonneg _) (hd0 _)) ?_ hgeomN⟩
  exact fun N => mul_le_mul_of_nonneg_left (le_trans (hdp _) (hupper _)) (Nat.cast_nonneg _)

/-- Actual infinite sum of the length-indexed tail; the finite truncation
error is removed using the proved exponential terminal limits. -/
theorem run_weight_hasSum (p : ℕ → ℝ) (C r : ℝ)
    (hr0 : 0 ≤ r) (hr1 : r < 1)
    (hp0 : ∀ n, 0 ≤ p n) (hmono : ∀ n, p (n+1) ≤ p n)
    (hw : ∀ n, 0 ≤ runWeight p n)
    (hupper : ∀ n, p n ≤ C*r^n) (T : ℕ) :
    HasSum (fun j : ℕ => runWeight p (T+j)) (delta p T) := by
  apply (hasSum_iff_tendsto_nat_of_nonneg (fun j => hw _) _).mpr
  have hd := (exponential_terminal_limits p C r hr0 hr1 hp0 hmono hupper T).2.1
  have hh := (tendsto_const_nhds (x := delta p T) (f := atTop)).sub hd
  have hh' : Tendsto (fun N : ℕ => delta p T-delta p (T+N)) atTop (𝓝 (delta p T)) := by simpa using hh
  exact hh'.congr (fun N => (weight_sum_range p T N).symm)

/-- Actual convergent length-weighted sum in the shifted indexing j≥0,
where the source run length is T+j+1. -/
theorem weighted_run_hasSum (p : ℕ → ℝ) (C r : ℝ)
    (hr0 : 0 ≤ r) (hr1 : r < 1)
    (hp0 : ∀ n, 0 ≤ p n) (hmono : ∀ n, p (n+1) ≤ p n)
    (hw : ∀ n, 0 ≤ runWeight p n)
    (hupper : ∀ n, p n ≤ C*r^n) (T : ℕ) :
    HasSum (fun j : ℕ => (↑j+1:ℝ)*runWeight p (T+j)) (p T) := by
  apply (hasSum_iff_tendsto_nat_of_nonneg (fun j => mul_nonneg (by positivity) (hw _)) _).mpr
  obtain ⟨hp,_,hN⟩ := exponential_terminal_limits p C r hr0 hr1 hp0 hmono hupper T
  have hh := ((tendsto_const_nhds (x:=p T) (f:=atTop)).sub hp).sub hN
  have hh' : Tendsto (fun N : ℕ => p T-p (T+N)-(N:ℝ)*delta p (T+N)) atTop (𝓝 (p T)) := by
    simpa using hh
  exact hh'.congr (fun N => (weighted_run_sum_range p T N).symm)

/-- Exact source (8), using source run length j+1 and the positive part
(j+1-T)_+. Prefix terms before T are proved zero. -/
theorem full_weighted_run_hasSum (p : ℕ → ℝ) (C r : ℝ)
    (hr0 : 0 ≤ r) (hr1 : r < 1)
    (hp0 : ∀ n, 0 ≤ p n) (hmono : ∀ n, p (n+1) ≤ p n)
    (hw : ∀ n, 0 ≤ runWeight p n)
    (hupper : ∀ n, p n ≤ C*r^n) (T : ℕ) :
    HasSum (fun j : ℕ => ((j+1-T : ℕ):ℝ)*runWeight p j) (p T) := by
  let f : ℕ → ℝ := fun j => ((j+1-T : ℕ):ℝ)*runWeight p j
  have htail : HasSum (fun j : ℕ => f (j+T)) (p T) := by
    convert weighted_run_hasSum p C r hr0 hr1 hp0 hmono hw hupper T using 1
    funext j
    have he : j+T+1-T=j+1 := by omega
    simp only [f,he,Nat.cast_succ]
    rw [Nat.add_comm j T]
  have hz : ∑ j ∈ Finset.range T, f j = 0 := by
    apply Finset.sum_eq_zero
    intro j hj
    have hzero : j+1-T=0 := Nat.sub_eq_zero_of_le (by have := Finset.mem_range.mp hj; omega)
    simp [f,hzero]
  have hfull := htail.sum_range_add
  simpa [hz,f] using hfull

/-- Both exact infinite telescopes for actual stationary run-event measures,
under a positive geometric survival upper bound. -/
theorem stationary_run_sums {Ω : Type*} [MeasurableSpace Ω]
    (μ : Measure Ω) [IsFiniteMeasure μ] (I : ℤ → Set Ω)
    (hI : ∀ a, MeasurableSet (I a))
    (hstationary : ∀ a n, μ.real (runEvent I a n) = survival μ I n)
    (C r : ℝ) (hr0 : 0 ≤ r) (hr1 : r < 1)
    (hupper : ∀ n, survival μ I n ≤ C*r^n) (T : ℕ) :
    HasSum (fun j : ℕ => runWeight (survival μ I) (T+j)) (delta (survival μ I) T) ∧
    HasSum (fun j : ℕ => ((j+1-T : ℕ):ℝ)*runWeight (survival μ I) j) (survival μ I T) := by
  exact ⟨run_weight_hasSum _ C r hr0 hr1 (stationary_survival_nonneg μ I)
      (stationary_survival_decreasing μ I) (stationary_weight_nonneg μ I hI hstationary) hupper T,
    full_weighted_run_hasSum _ C r hr0 hr1 (stationary_survival_nonneg μ I)
      (stationary_survival_decreasing μ I) (stationary_weight_nonneg μ I hI hstationary) hupper T⟩

/-- Exterior weight plus dimension-weighted run probabilities equals one.
The total measure is normalized explicitly, and both weights nonnegative. -/
theorem stationary_mixture_normalization {Ω : Type*} [MeasurableSpace Ω]
    (μ : Measure Ω) [IsFiniteMeasure μ] (I : ℤ → Set Ω)
    (hprob : μ.real Set.univ = 1) (hI : ∀ a, MeasurableSet (I a))
    (hstationary : ∀ a n, μ.real (runEvent I a n) = survival μ I n)
    (C r : ℝ) (hr0 : 0 ≤ r) (hr1 : r < 1)
    (hupper : ∀ n, survival μ I n ≤ C*r^n) :
    0 ≤ 1-survival μ I 0 ∧
    (∀ j, 0 ≤ runWeight (survival μ I) j) ∧
    (1-survival μ I 0)+(∑' j : ℕ, (↑j+1:ℝ)*runWeight (survival μ I) j) = 1 := by
  have hp : survival μ I 0 ≤ 1 := by
    unfold survival
    rw [← hprob]
    exact measureReal_mono (subset_univ _)
  have hs := (stationary_run_sums μ I hI hstationary C r hr0 hr1 hupper 0).2
  have hs' : HasSum (fun j : ℕ => (↑j+1:ℝ)*runWeight (survival μ I) j) (survival μ I 0) := by
    simpa using hs
  exact ⟨sub_nonneg.mpr hp,stationary_weight_nonneg μ I hI hstationary,by rw [hs'.tsum_eq]; ring⟩

/-- Monotonicity of the tail differences follows from nonnegative second
differences (not from any assumed comparability of individual run weights). -/
theorem delta_antitone (p : ℕ → ℝ) (hw : ∀ n, 0 ≤ runWeight p n) :
    Antitone (delta p) := by
  apply antitone_nat_of_succ_le
  intro n
  have hh := hw n
  rw [weight_difference] at hh
  exact sub_nonneg.mp hh

/-- Exponential upper and lower survival estimates imply two-sided
exponential comparability of the run-length tail, not individual
second differences. This formalizes the fixed-M argument in (9). -/
theorem delta_geometric_comparable (p : ℕ → ℝ) (c C r : ℝ)
    (hc : 0 < c) (hr0 : 0 < r) (hr1 : r < 1)
    (hw : ∀ n, 0 ≤ runWeight p n)
    (hlo : ∀ n, c*r^n ≤ p n) (hhi : ∀ n, p n ≤ C*r^n) :
    ∃ a : ℝ, 0<a ∧ ∀ T : ℕ, a*r^T ≤ delta p T ∧ delta p T ≤ C*r^T := by
  have hlim : Tendsto (fun n : ℕ => C*r^n) atTop (𝓝 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hr0.le hr1).const_mul C
  have hev : ∀ᶠ n : ℕ in atTop, C*r^n < c/2 :=
    hlim.eventually (eventually_lt_nhds (by linarith : (0:ℝ)<c/2))
  obtain ⟨M,hM⟩ := Filter.eventually_atTop.mp hev
  let K : ℕ := M+1
  have hK : 0 < (K:ℝ) := by positivity
  have hsmall : C*r^K ≤ c/2 := (hM K (by simp [K])).le
  have hant := delta_antitone p hw
  refine ⟨(c/2)/(K:ℝ),div_pos (by linarith) hK,?_⟩
  intro T
  constructor
  · have hnext : p (T+K) ≤ (c/2)*r^T := by
      calc
        _ ≤ C*r^(T+K) := hhi _
        _ = (C*r^K)*r^T := by rw [pow_add]; ring
        _ ≤ _ := mul_le_mul_of_nonneg_right hsmall (pow_nonneg hr0.le _)
    have hdiff : (c/2)*r^T ≤ p T-p (T+K) := by linarith [hlo T,hnext]
    have hsum : p T-p (T+K) ≤ (K:ℝ)*delta p T := by
      rw [← delta_sum_range p T K]
      simpa [nsmul_eq_mul] using
        (Finset.sum_le_sum (fun j _ => hant (show T≤T+j by omega)) :
          (∑ j ∈ Finset.range K, delta p (T+j)) ≤ ∑ _j ∈ Finset.range K, delta p T)
    calc
      _ = ((c/2)*r^T)/(K:ℝ) := by ring
      _ ≤ _ := (div_le_iff₀ hK).mpr (by rw [mul_comm (delta p T) (K:ℝ)]; exact le_trans hdiff hsum)
  · have hn : 0 ≤ p (T+1) := le_trans (by positivity : 0 ≤ c*r^(T+1)) (hlo _)
    exact le_trans (sub_le_self _ hn) (hhi _)

/-- A positive tail at source length two; no individual weight lower bound
is inferred. -/
theorem delta_two_positive (p : ℕ → ℝ) (c C r : ℝ)
    (hc : 0 < c) (hr0 : 0 < r) (hr1 : r < 1)
    (hw : ∀ n, 0 ≤ runWeight p n)
    (hlo : ∀ n, c*r^n ≤ p n) (hhi : ∀ n, p n ≤ C*r^n) :
    p 2 < p 1 := by
  obtain ⟨a,ha,h⟩ := delta_geometric_comparable p c C r hc hr0 hr1 hw hlo hhi
  have hh := (h 1).1
  have hpos : 0 < a*r^1 := by positivity
  have hd := lt_of_lt_of_le hpos hh
  simpa [delta] using sub_pos.mp hd

open HardMonitorJordanMixture

/-- The existing excursion bounds always contain the starting site 0. -/
theorem excursion_contains_zero (s : List ℤ) : lo s≤0 ∧ 0≤hi s := by
  cases s with
  | nil => simp [lo,hi]
  | cons e s => exact ⟨min_le_left _ _,le_max_left _ _⟩

/-- Explicit list of all visited translated dates, in the order of the
word's right-most-first step convention. -/
def visited : List ℤ → List ℤ
  | [] => [0]
  | e::s => 0 :: (visited s).map (e+·)

/-- Unit-nearest-neighbour words visit every integer between their two
extrema; the property would be false for arbitrary larger jumps. -/
theorem unit_walk_visits_interval (s : List ℤ)
    (h : ∀ e∈s, e=1 ∨ e= -1) (z : ℤ) :
    z∈visited s ↔ lo s≤z ∧ z≤hi s := by
  induction s generalizing z with
  | nil => simp [visited,lo,hi]; omega
  | cons e s ih =>
    have he := h e (by simp)
    have ht : ∀ a∈s, a=1 ∨ a= -1 := fun a ha => h a (by simp [ha])
    obtain ⟨hlo,hhi⟩ := excursion_contains_zero s
    simp only [visited,List.mem_cons,List.mem_map,lo,hi]
    constructor
    · rintro (rfl|⟨a,ha,rfl⟩)
      · exact ⟨min_le_left _ _,le_max_left _ _⟩
      · have hb := (ih ht a).mp ha
        omega
    · intro hz
      by_cases hz0 : z=0
      · exact Or.inl hz0
      · right
        refine ⟨z-e,(ih ht (z-e)).mpr ?_,by omega⟩
        rcases he with he|he <;> omega

/-- The excursion range as a nonnegative natural. -/
def wordRange (s : List ℤ) : ℕ := (hi s-lo s).toNat

/-- Actual diagonal starting sites of the existing finite word-action
kernel. This gives the unnormalized word count, not a normalized trace. -/
noncomputable def diagonalSites (l : ℕ) (s : List ℤ) : Finset ℤ :=
  (Finset.Ico 0 (l:ℤ)).filter (fun j => act (l:ℤ) s j=some j)

noncomputable def wordDiagonalCount (l : ℕ) (s : List ℤ) : ℕ :=
  (diagonalSites l s).card

/-- Exact finite diagonal count of the existing act/diagonalIff kernel:
zero for nonclosing words and (l−L)_+ for closing words. -/
theorem word_diagonal_count (l : ℕ) (s : List ℤ) :
    wordDiagonalCount l s = if net s=0 then l-wordRange s else 0 := by
  classical
  obtain ⟨hlo,hhi⟩ := excursion_contains_zero s
  unfold wordDiagonalCount diagonalSites
  by_cases hn : net s=0
  · have he : ((Finset.Ico 0 (l:ℤ)).filter (fun j => act (l:ℤ) s j=some j)) =
        Finset.Ico (-lo s) ((l:ℤ)-hi s) := by
      ext j
      simp only [Finset.mem_filter,Finset.mem_Ico,diagonalIff,hn,true_and]
      omega
    rw [he,Int.card_Ico,if_pos hn,wordRange,← Int.toNat_sub]
    have hs : (0:ℤ) ≤ hi s-lo s := by omega
    rw [Int.toNat_of_nonneg hs]
    congr 1
    ring
  · have he : ((Finset.Ico 0 (l:ℤ)).filter (fun j => act (l:ℤ) s j=some j)) = ∅ := by
      ext j
      simp [diagonalIff,hn]
    rw [he,if_neg hn,Finset.card_empty]

/-- Exact scalar Jordan-block mixture of the actual finite diagonal counts.
The native limiting trace rule (7) is not claimed to be proved here. -/
theorem word_mixture_hasSum (p : ℕ → ℝ) (C r : ℝ)
    (hr0 : 0 ≤ r) (hr1 : r < 1)
    (hp0 : ∀ n, 0 ≤ p n) (hmono : ∀ n, p (n+1) ≤ p n)
    (hw : ∀ n, 0 ≤ runWeight p n)
    (hupper : ∀ n, p n ≤ C*r^n) (s : List ℤ) :
    HasSum (fun j : ℕ => (wordDiagonalCount (j+1) s:ℝ)*runWeight p j)
      (if net s=0 then p (wordRange s) else 0) := by
  by_cases hn : net s=0
  · simpa only [word_diagonal_count,if_pos hn] using
      full_weighted_run_hasSum p C r hr0 hr1 hp0 hmono hw hupper (wordRange s)
  · simp [word_diagonal_count,hn]

/-- For actual stationary run-event probabilities the scalar mixture
reproduces p_L on closing words and zero on nonclosing words. -/
theorem stationary_word_mixture {Ω : Type*} [MeasurableSpace Ω]
    (μ : Measure Ω) [IsFiniteMeasure μ] (I : ℤ → Set Ω)
    (hI : ∀ a, MeasurableSet (I a))
    (hstationary : ∀ a n, μ.real (runEvent I a n) = survival μ I n)
    (C r : ℝ) (hr0 : 0 ≤ r) (hr1 : r < 1)
    (hupper : ∀ n, survival μ I n ≤ C*r^n) (s : List ℤ) :
    HasSum (fun j : ℕ => (wordDiagonalCount (j+1) s:ℝ)*runWeight (survival μ I) j)
      (if net s=0 then survival μ I (wordRange s) else 0) :=
  word_mixture_hasSum _ C r hr0 hr1 (stationary_survival_nonneg μ I)
    (stationary_survival_decreasing μ I) (stationary_weight_nonneg μ I hI hstationary) hupper s

#print axioms runEvent_left
#print axioms runEvent_measurable
#print axioms weight_difference
#print axioms stationary_survival_nonneg
#print axioms stationary_survival_decreasing
#print axioms stationary_run_weight
#print axioms stationary_weight_nonneg
#print axioms delta_sum_range
#print axioms weight_sum_range
#print axioms weighted_run_sum_range
#print axioms exponential_terminal_limits
#print axioms run_weight_hasSum
#print axioms weighted_run_hasSum
#print axioms full_weighted_run_hasSum
#print axioms stationary_run_sums
#print axioms stationary_mixture_normalization
#print axioms delta_antitone
#print axioms delta_geometric_comparable
#print axioms delta_two_positive
#print axioms excursion_contains_zero
#print axioms unit_walk_visits_interval
#print axioms word_diagonal_count
#print axioms word_mixture_hasSum
#print axioms stationary_word_mixture
end Bgs.JordanRunMixture

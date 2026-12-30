import Mathlib.Tactic

/-! Exact lacunary integer-frequency separation for all finite lengths, and the
bounded arithmetic kernels used in the probabilistic covering. The continuous
selection, concentration, Brouwer argument, spectral completions, W6 inputs and
asymptotic nonnative tower theorem are not formalized here. -/
namespace Bgs.NativeInfiniteTowerLacunaryPhaseFinite

def wordValue : List ℤ → ℤ
  | [] => 0
  | x :: xs => x + 41 * wordValue xs

theorem unique_signed_digits (a b : List ℤ)
    (hlen : a.length = b.length)
    (ha : ∀ x ∈ a, -1 ≤ x ∧ x ≤ 1)
    (hb : ∀ x ∈ b, -1 ≤ x ∧ x ≤ 1)
    (heq : wordValue a = wordValue b) : a = b := by
  induction a generalizing b with
  | nil =>
    cases b with
    | nil => rfl
    | cons y ys => simp at hlen
  | cons x xs ih =>
    cases b with
    | nil => simp at hlen
    | cons y ys =>
      have hx := ha x (by simp)
      have hy := hb y (by simp)
      simp only [wordValue] at heq
      have hxy : x = y := by omega
      have htail : wordValue xs = wordValue ys := by omega
      have hlen' : xs.length = ys.length := by simpa using hlen
      have ha' : ∀ t ∈ xs, -1 ≤ t ∧ t ≤ 1 := by
        intro t ht
        exact ha t (by simp [ht])
      have hb' : ∀ t ∈ ys, -1 ≤ t ∧ t ≤ 1 := by
        intro t ht
        exact hb t (by simp [ht])
      rw [hxy, ih ys hlen' ha' hb' htail]

theorem missing_multiples (j : ℕ) (k : ℤ)
    (hk1 : 2 ≤ k) (hk2 : k ≤ 39)
    (a : List ℤ) (ha : ∀ x ∈ a, -1 ≤ x ∧ x ≤ 1) :
    wordValue a ≠ k * (41 : ℤ)^j := by
  induction j generalizing a with
  | zero =>
    cases a with
    | nil => simp [wordValue]; omega
    | cons x xs =>
      have hx := ha x (by simp)
      simp [wordValue]
      omega
  | succ j ih =>
    cases a with
    | nil =>
      have h : 0 < k * (41 : ℤ)^(j+1) := by positivity
      simp [wordValue]
      omega
    | cons x xs =>
      have hx := ha x (by simp)
      intro heq
      simp only [wordValue, pow_succ] at heq
      have heq' : x + 41 * wordValue xs = 41 * (k * (41 : ℤ)^j) := by
        calc
          _ = k * (41 : ℤ)^j * 41 := by simpa [mul_assoc] using heq
          _ = _ := by ring
      have htail : wordValue xs = k * (41 : ℤ)^j := by omega
      have ha' : ∀ t ∈ xs, -1 ≤ t ∧ t ≤ 1 := by
        intro t ht
        exact ha t (by simp [ht])
      exact ih xs ha' htail

theorem symmetric_frequency_collisions :
    wordValue [-1,1] = 40 ∧ wordValue [0,1] = 41 ∧
    wordValue [1,-1] = -40 := by decide

theorem density_factor (x : ℚ) (hx : -(1/4 : ℚ) ≤ x ∧ x ≤ 1/4) :
    1/2 ≤ 1+2*x ∧ 1+2*x ≤ 3/2 := by constructor <;> linarith

theorem fixed_point_margin (a b e : ℚ)
    (h : |a| ≤ 1/8) (h' : |b-e| ≤ 1/16) :
    |a+(b-e)| ≤ 1/4 := by
  calc
    |a+(b-e)| ≤ |a|+|b-e| := abs_add_le _ _
    _ ≤ 1/4 := by linarith

theorem repeat_concentration_exponent (k : ℤ) (hk : k ≥ 2) :
    (2*(8-2)*(k-1)-1 : ℤ) ≥ 11 := by omega

theorem lower_digit_block (h : ℕ) :
    2*((41 : ℕ)^h-1) < 40*41^h := by
  have hp : 0 < (41 : ℕ)^h := by positivity
  omega

#print axioms unique_signed_digits
#print axioms missing_multiples
#print axioms symmetric_frequency_collisions
#print axioms density_factor
#print axioms fixed_point_margin
#print axioms repeat_concentration_exponent
#print axioms lower_digit_block
end Bgs.NativeInfiniteTowerLacunaryPhaseFinite

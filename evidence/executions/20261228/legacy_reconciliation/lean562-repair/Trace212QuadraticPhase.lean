import Mathlib
open scoped BigOperators
set_option autoImplicit false

/-! The exact finite phase-norm congruence of TRACE-212 and its
polarization/divisibility input in TRACE-254.

Coordinates are (x,y) representing x+2y√2, hence norm x²−8y².
No infinite sums, Bessel/Gauss theorem, operator or BGS limit is claimed. -/
namespace Bgs.Trace212QuadraticPhase

def pell : ℕ → ℤ × ℤ
  | 0 => (1, 0)
  | n+1 => (3*(pell n).1 + 8*(pell n).2,
             (pell n).1 + 3*(pell n).2)

def X (n : ℕ) : ℤ := (pell n).1
def Y (n : ℕ) : ℤ := (pell n).2

@[simp] theorem X_zero : X 0 = 1 := rfl
@[simp] theorem Y_zero : Y 0 = 0 := rfl
theorem X_succ (n : ℕ) : X (n+1) = 3*X n+8*Y n := rfl
theorem Y_succ (n : ℕ) : Y (n+1) = X n+3*Y n := rfl

/-- The symmetric bilinear pairing of two powers of 3+2√2.
The distance is expressed without negative powers or division. -/
theorem pell_inner (i j : ℕ) :
    X i*X j-8*Y i*Y j = X (i-j+(j-i)) := by
  induction i generalizing j with
  | zero => simp
  | succ i ih =>
      cases j with
      | zero => simp
      | succ j =>
          calc
            X (i+1)*X (j+1)-8*Y (i+1)*Y (j+1)
                = X i*X j-8*Y i*Y j := by
                    simp only [X_succ, Y_succ]
                    ring
            _ = X (i-j+(j-i)) := ih j
            _ = X ((i+1)-(j+1)+((j+1)-(i+1))) := by
                    simp only [Nat.succ_sub_succ_eq_sub]

/-- In particular each power has norm one. -/
theorem pell_norm_one (i : ℕ) : X i^2-8*Y i^2 = 1 := by
  simpa only [pow_two, Nat.sub_self, Nat.add_zero, X_zero, mul_assoc]
    using pell_inner i i

/-- Finite word coordinates for alpha_n. -/
def wordX (s : Finset ℕ) (n : ℕ → ℤ) : ℤ :=
  ∑ i ∈ s, n i*X i
def wordY (s : Finset ℕ) (n : ℕ → ℤ) : ℤ :=
  ∑ i ∈ s, n i*Y i
def wordNorm (s : Finset ℕ) (n : ℕ → ℤ) : ℤ :=
  wordX s n ^ 2 - 8*wordY s n ^ 2

/-- Quadratic lag kernel, valid for any finite set of time indices. -/
def lagForm (s : Finset ℕ) (n : ℕ → ℤ) (f : ℕ → ℤ) : ℤ :=
  ∑ i ∈ s, ∑ j ∈ s, n i*n j*f (i-j+(j-i))

/-- Exact finite norm identity: the double sum of x_|i-j| is
the algebraic norm of the word. -/
theorem word_norm_lag (s : Finset ℕ) (n : ℕ → ℤ) :
    wordNorm s n = lagForm s n X := by
  unfold wordNorm wordX wordY lagForm
  have hX : (∑ i ∈ s, n i*X i)^2 =
      ∑ i ∈ s, ∑ j ∈ s, (n i*X i)*(n j*X j) := by
    rw [pow_two, Finset.sum_mul_sum]
  have hY : (∑ i ∈ s, n i*Y i)^2 =
      ∑ i ∈ s, ∑ j ∈ s, (n i*Y i)*(n j*Y j) := by
    rw [pow_two, Finset.sum_mul_sum]
  rw [hX, hY]
  simp only [Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  apply Finset.sum_congr rfl
  intro j hj
  rw [← pell_inner i j]
  ring

/-- Linearity in lag kernel; both signs and arbitrary integer
coefficients are permitted. -/
theorem lag_linear (s : Finset ℕ) (n : ℕ → ℤ)
    (f g : ℕ → ℤ) (a b : ℤ) :
    lagForm s n (fun d => a*f d+b*g d)
      = a*lagForm s n f+b*lagForm s n g := by
  unfold lagForm
  calc
    _ = ∑ i ∈ s, ∑ j ∈ s,
      (a*(n i*n j*f (i-j+(j-i)))+b*(n i*n j*g (i-j+(j-i)))) := by
        apply Finset.sum_congr rfl
        intro i hi
        apply Finset.sum_congr rfl
        intro j hj
        ring
    _ = _ := by simp only [Finset.sum_add_distrib, Finset.mul_sum]

/-- Frozen phase polynomial, with arbitrary integer h and y' (called c).
Specializing to h_m,y'_m gives TRACE-212. -/
def phase (s : Finset ℕ) (n : ℕ → ℤ) (h c : ℤ) : ℤ :=
  lagForm s n (fun d => c*X d-2*h*Y d)

theorem phase_decomp (s : Finset ℕ) (n : ℕ → ℤ) (h c : ℤ) :
    phase s n h c = c*wordNorm s n-2*h*lagForm s n Y := by
  unfold phase
  rw [show (fun d => c*X d-2*h*Y d) =
      (fun d => c*X d+(-(2*h))*Y d) by
        funext d
        ring]
  rw [lag_linear s n X Y c (-(2*h)), ← word_norm_lag s n]
  ring

/-- TRACE-212 phase-norm congruence, as an explicit divisibility
statement with no nonzero or odd-modulus side condition. -/
theorem phase_norm_dvd (s : Finset ℕ) (n : ℕ → ℤ) (h c : ℤ) :
    2*h ∣ phase s n h c-c*wordNorm s n := by
  refine ⟨-lagForm s n Y, ?_⟩
  rw [phase_decomp]
  ring

theorem wordX_sub (s : Finset ℕ) (n v : ℕ → ℤ) :
    wordX s (fun i => n i-v i) = wordX s n-wordX s v := by
  simp only [wordX, sub_mul, Finset.sum_sub_distrib]
theorem wordY_sub (s : Finset ℕ) (n v : ℕ → ℤ) :
    wordY s (fun i => n i-v i) = wordY s n-wordY s v := by
  simp only [wordY, sub_mul, Finset.sum_sub_distrib]

/-- Exact norm polarization, with the sign used in autocorrelation. -/
theorem norm_polarization (s : Finset ℕ) (n v : ℕ → ℤ) :
    wordNorm s n-wordNorm s (fun i => n i-v i)+wordNorm s v
      = 2*(wordX s n*wordX s v-8*wordY s n*wordY s v) := by
  simp only [wordNorm, wordX_sub, wordY_sub]
  ring

/-- TRACE-254 collision phase input: alpha_v belonging to h·Z[√2]
means h divides its ordinary two coordinates Xword and 2Yword.
Then the entire polarized phase is a multiple of 2h. This is the
integer exponent identity, not the analytic autocorrelation theorem. -/
theorem collision_phase_dvd (s : Finset ℕ) (n v : ℕ → ℤ) (h c : ℤ)
    (ha : h ∣ wordX s v) (hb : h ∣ 2*wordY s v) :
    2*h ∣ phase s n h c-phase s (fun i => n i-v i) h c+phase s v h c := by
  obtain ⟨a, ha⟩ := ha
  obtain ⟨b, hb⟩ := hb
  have hcross : wordX s n*wordX s v-8*wordY s n*wordY s v
      = h*(wordX s n*a-4*wordY s n*b) := by
    calc
      _ = wordX s n*wordX s v-4*wordY s n*(2*wordY s v) := by ring
      _ = _ := by rw [ha, hb]; ring
  refine ⟨c*(wordX s n*a-4*wordY s n*b)-
    (lagForm s n Y-lagForm s (fun i => n i-v i) Y+lagForm s v Y), ?_⟩
  simp only [phase_decomp]
  calc
    _ = c*(wordNorm s n-wordNorm s (fun i => n i-v i)+wordNorm s v)-
          2*h*(lagForm s n Y-lagForm s (fun i => n i-v i) Y+lagForm s v Y) := by ring
    _ = _ := by rw [norm_polarization, hcross]; ring

/-- Per-site polarization coefficient:
half the quadratic-field trace Tr(lambda^{-j} alpha_v) is the
lag-kernel convolution, not an untracked phase simplification. -/
theorem trace_coeff_lag (s : Finset ℕ) (v : ℕ → ℤ) (j : ℕ) :
    X j*wordX s v-8*Y j*wordY s v =
      ∑ i ∈ s, v i*X (i-j+(j-i)) := by
  simp only [wordX, wordY, Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  rw [← pell_inner i j]
  ring

/-- Each per-site TRACE-254 phase coefficient theta_j is genuinely
integral on a collision modulo h: multiply any integer nu0*y'
(c here) by Tr(lambda^{-j} alpha_v), and divide by 2h when h≠0.
The theorem expresses the divisibility, including degenerate h=0. -/
theorem collision_trace_coeff_dvd (s : Finset ℕ) (v : ℕ → ℤ)
    (j : ℕ) (h c : ℤ) (ha : h ∣ wordX s v) (hb : h ∣ 2*wordY s v) :
    2*h ∣ c*(2*(X j*wordX s v-8*Y j*wordY s v)) := by
  obtain ⟨a, ha⟩ := ha
  obtain ⟨b, hb⟩ := hb
  refine ⟨c*(X j*a-4*Y j*b), ?_⟩
  calc
    _ = c*(2*(X j*wordX s v-4*Y j*(2*wordY s v))) := by ring
    _ = _ := by rw [ha, hb]; ring

#print axioms pell_inner
#print axioms pell_norm_one
#print axioms word_norm_lag
#print axioms lag_linear
#print axioms phase_decomp
#print axioms phase_norm_dvd
#print axioms norm_polarization
#print axioms collision_phase_dvd
#print axioms trace_coeff_lag
#print axioms collision_trace_coeff_dvd
end Bgs.Trace212QuadraticPhase

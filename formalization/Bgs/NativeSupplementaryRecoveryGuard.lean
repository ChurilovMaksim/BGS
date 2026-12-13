import Std

/-!
Arithmetic guards for the one-supplementary-observation theorem.
The height inequalities are used after clearing denominators; the
Wronskian criterion and the field-theoretic arguments remain on paper.
-/
set_option autoImplicit false

namespace Bgs.NativeSupplementaryRecoveryGuard

/-- Denominator exponent in the normalized logarithmic jet of row ℓ. -/
def jet : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n+2 => jet (n+1) + 2

theorem jet_positive (n : Nat) : jet (n+1) = 2*n+1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [jet,ih]
    omega

/-- One full minor of r−1 rows uses the jet budget through ℓ=r−2. -/
def jetSum : Nat → Nat
  | 0 => jet 0
  | n+1 => jetSum n + jet (n+1)

theorem jet_square (n : Nat) : jetSum n = n^2 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [jetSum,ih,jet_positive]
    simp [Nat.pow_two,Nat.mul_add,Nat.add_mul]
    omega

/-- After translating the lower extremum to 0, the sum of positive ordered
    differences is the sum of absolute differences over unordered pairs. -/
def dist (x y : Nat) : Nat := (x-y)+(y-x)

def variation : List Nat → Nat
  | [] => 0
  | x::xs => (xs.map (dist x)).sum + variation xs

theorem diameter_mass (D : Nat) (xs : List Nat) (h : ∀ x ∈ xs, x ≤ D) :
    variation (0::(xs ++ [D])) = (xs.length + 1)*D + variation xs := by
  induction xs with
  | nil => simp [variation,dist]
  | cons x xs ih =>
    have hx := h x (by simp)
    have prev := ih (fun y hy => h y (by simp [hy]))
    rw [variation] at prev
    simp only [List.cons_append,List.length_cons,variation,List.map_cons,
      List.map_append,List.sum_append,List.map_nil,List.sum_cons,List.sum_nil] at prev ⊢
    rw [Nat.add_mul (xs.length+1) 1 D, Nat.one_mul]
    simp only [dist] at prev ⊢
    omega

/-- For a nonzero zero-sum exponent difference the extreme entries differ
    by at least two; the resulting transposition bounds the ratio height. -/
theorem swap_height (width H h : Nat) (hw : 2 ≤ width)
    (hprod : width*H ≤ h+h) : H ≤ h := by
  have hh := Nat.mul_le_mul_right H hw
  omega

def budget (N r S B : Nat) : Nat := 2*N*(r-2)^2*S+r*B

theorem budget_mono (N r R S B : Nat) (hr : r ≤ R) :
    budget N r S B ≤ budget N R S B := by
  have he : r-2 ≤ R-2 := by omega
  have hs : (r-2)^2 ≤ (R-2)^2 := by
    simpa [Nat.pow_two] using Nat.mul_le_mul he he
  exact Nat.add_le_add (Nat.mul_le_mul_right S (Nat.mul_le_mul_left (2*N) hs))
    (Nat.mul_le_mul_right B hr)

/-- A circuit of r≥3 would supply a same-side pair of height h≥H.
    The Wronskian upper estimate is the hypothesis hminor. -/
theorem no_large_circuit (N r R S B m H h : Nat) (hr : r ≤ R)
    (hp : 0 < H) (hs : H ≤ h)
    (hminor : m*h ≤ (2*N*jetSum (r-2)*S+r*B)*H)
    (hm : budget N R S B < m) : False := by
  rw [jet_square] at hminor
  have b : m ≤ budget N r S B :=
    Nat.le_of_mul_le_mul_right (Nat.le_trans (Nat.mul_le_mul_left m hs) hminor) hp
  exact (Nat.not_lt_of_ge (Nat.le_trans b (budget_mono N r R S B hr))) hm

/-- Positive exponent support in the proportional-pair packet case:
    equality of the scaled supports forces the rational exponent q/n=1. -/
theorem packet_exponent (q n top : Int) (P : Int → Prop) (hn : 0 < n)
    (hp : P top) (hpos : ∀ a, P a → 0 < a) (hmax : ∀ a, P a → a ≤ top)
    (heq : ∀ t, (∃ a, P a ∧ q*a=t) ↔ (∃ a, P a ∧ n*a=t)) : q=n := by
  have ht := hpos top hp
  obtain ⟨a,ha,hq⟩ := (heq (n*top)).mpr ⟨top,hp,rfl⟩
  obtain ⟨b,hb,hbq⟩ := (heq (q*top)).mp ⟨top,hp,rfl⟩
  have hqp : 0 < q := by
    by_cases h : 0 < q
    · exact h
    · have t := Int.mul_nonpos_of_nonpos_of_nonneg (a := q) (b := a)
        (by omega) (Int.le_of_lt (hpos a ha))
      have s := Int.mul_pos hn ht
      omega
  have u := Int.mul_le_mul_of_nonneg_left (hmax a ha) (Int.le_of_lt hqp)
  have v := Int.mul_le_mul_of_nonneg_left (hmax b hb) (Int.le_of_lt hn)
  exact Int.eq_of_mul_eq_mul_right (a:=top) (by omega) (by omega)

def period : List Nat → Nat
  | [] => 0
  | x::xs => Nat.gcd x (period xs)

theorem period_iff (q : Nat) (xs : List Nat) :
    q ∣ period xs ↔ ∀ t ∈ xs, q ∣ t := by
  induction xs with
  | nil => simp [period]
  | cons a xs ih =>
    simp [period,Nat.dvd_gcd_iff,ih]

theorem consecutive_period (N : Nat) (xs : List Nat) :
    period ((N+1)::(N+2)::xs) = 1 := by
  let k := period ((N+1)::(N+2)::xs)
  have h := (period_iff k ((N+1)::(N+2)::xs)).mp (Nat.dvd_refl k)
  have d := Nat.dvd_sub (h (N+2) (by simp)) (h (N+1) (by simp))
  rw [show N+2-(N+1)=1 by omega] at d
  exact Nat.dvd_one.mp d

def clockSum (N L : Nat) : Nat := ((List.range L).map (fun j => N+1+j)).sum

theorem clock_sum (N L : Nat) : 2*clockSum N L = L*(2*N+L+1) := by
  induction L with
  | zero => simp [clockSum]
  | succ l ih =>
    have h : clockSum N (l+1) = clockSum N l + (N+1+l) := by
      simp [clockSum,List.range_succ]
    rw [h,Nat.mul_add,ih]
    simp only [Nat.add_mul,Nat.mul_add,Nat.one_mul,Nat.mul_one]
    omega

theorem strict_aperture (N R : Nat) (h : 1 ≤ N) :
    budget N R (clockSum N (N-1)) 0 = 3*N^2*(N-1)*(R-2)^2 := by
  have s := clock_sum N (N-1)
  rw [show 2*N+(N-1)+1=3*N by omega] at s
  unfold budget
  simp only [Nat.mul_zero,Nat.add_zero]
  calc
    _ = N*(R-2)^2*(2*clockSum N (N-1)) := by ac_rfl
    _ = _ := by rw [s,Nat.pow_two N]; ac_rfl

#print axioms jet_positive
#print axioms jet_square
#print axioms diameter_mass
#print axioms swap_height
#print axioms budget_mono
#print axioms no_large_circuit
#print axioms packet_exponent
#print axioms period_iff
#print axioms consecutive_period
#print axioms clock_sum
#print axioms strict_aperture

end Bgs.NativeSupplementaryRecoveryGuard

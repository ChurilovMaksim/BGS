import Lean

/-! Unsimplified finite entropy kernels. The multiplicative sandwich converts by logarithms
to the collision/triple estimate; the Bayes threshold lemma applies to arbitrary finite tables.
No assertion here formalizes the asymptotic Markov or spectral statement. -/
namespace Bgs.NativeQuenchedEulerEntropyFinite

def c2 : Nat → Nat
 | 0 => 0
 | n+1 => c2 n + n
def c3 : Nat → Nat
 | 0 => 0
 | n+1 => c3 n + c2 n
def fact : Nat → Nat
 | 0 => 1
 | n+1 => (n+1)*fact n

theorem succLePow (n : Nat) : n+1 ≤ 2^n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [Nat.pow_succ]
    omega

theorem lowerPairs (n : Nat) : n+3 ≤ c2 (n+3) := by
  induction n with
  | zero => decide
  | succ n ih =>
    change n+1+3 ≤ c2 (n+3) + (n+3)
    omega

theorem localRefund (n : Nat) : 2^n ≤ (n+1)*2^(c2 n) := by
  cases n with
  | zero => decide
  | succ n =>
    cases n with
    | zero => decide
    | succ n =>
      cases n with
      | zero => decide
      | succ n =>
        have h : 2^(n+3) ≤ 2^(c2 (n+3)) := Nat.pow_le_pow_right (by decide) (lowerPairs n)
        exact Nat.le_trans h (Nat.le_mul_of_pos_left _ (Nat.zero_lt_succ _))

theorem factorialUpper (n : Nat) : fact n ≤ 2^(c2 n) := by
  induction n with
  | zero => decide
  | succ n ih =>
    simp only [fact,c2,Nat.pow_add]
    rw [Nat.mul_comm]
    exact Nat.mul_le_mul ih (succLePow n)

theorem tripleRefund (n : Nat) : 2^(c2 n) ≤ fact n * 2^(c3 n) := by
  induction n with
  | zero => decide
  | succ n ih =>
    simp only [c2,c3,fact,Nat.pow_add]
    have h := Nat.mul_le_mul ih (localRefund n)
    simpa [Nat.mul_comm,Nat.mul_assoc,Nat.mul_left_comm] using h

-- Finite Bayes tail before normalization: weights are total counts, selected are counts
-- with one cycle, and mark filters bins whose fraction passes the upper threshold a/b.
def selected : List (Nat × Nat) → Nat
 | [] => 0
 | x :: xs => x.1 + selected xs
def mass : List (Nat × Nat) → Nat
 | [] => 0
 | x :: xs => x.2 + mass xs

theorem conditionalTail (xs : List (Nat × Nat)) (a b : Nat)
    (h : ∀ x ∈ xs, b*x.1 ≤ a*x.2) : b*selected xs ≤ a*mass xs := by
  induction xs with
  | nil => simp [selected,mass]
  | cons x xs ih =>
    simp only [selected,mass,Nat.mul_add]
    exact Nat.add_le_add (h x (by simp)) (ih (fun y hy => h y (by simp [hy])))

end Bgs.NativeQuenchedEulerEntropyFinite
#print axioms Bgs.NativeQuenchedEulerEntropyFinite.factorialUpper
#print axioms Bgs.NativeQuenchedEulerEntropyFinite.tripleRefund
#print axioms Bgs.NativeQuenchedEulerEntropyFinite.conditionalTail

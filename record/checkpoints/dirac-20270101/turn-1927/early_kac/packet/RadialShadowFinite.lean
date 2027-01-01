import Std
namespace RadialShadowFinite
/-- The diagonal of the finite moment transform cannot vanish in characteristic zero:
    ratio represented by `(N)_(2l)` and `(l!)²` separately. -/
def rising (n : Nat) : Nat → Nat
  | 0 => 1
  | l+1 => (n+l)*rising n l

theorem risingPositive (n k : Nat) (h : 0<n) : 0<rising n k := by
  induction k with
  | zero => simp [rising]
  | succ k hk =>
    simp [rising, Nat.mul_pos (by omega : 0 < n+k) hk]

def factorial : Nat → Nat
  | 0 => 1
  | k+1 => (k+1)*factorial k

theorem factorialPositive (k : Nat) : 0<factorial k := by
  induction k with
  | zero => decide
  | succ k hk => simp [factorial, Nat.mul_pos (by omega : 0<k+1) hk]

theorem transformDiagonalPositive (n k : Nat) (h : 0<n) :
  0<rising n (2*k) ∧ 0<factorial k*factorial k := by
  constructor
  · exact risingPositive n _ h
  · exact Nat.mul_pos (factorialPositive k) (factorialPositive k)

/-- A competitor with fewer distinct eigenvalues has strictly fewer possible ratio frequencies. -/
theorem distinctRatioMax (n r : Nat) (h : 1<n) (hr : r<n) : r*(r-1)+1 < n*(n-1)+1 := by
  have h1 : r*(r-1) ≤ r*(n-1) := Nat.mul_le_mul_left r (by omega)
  have h2 : r*(n-1) < n*(n-1) := Nat.mul_lt_mul_of_pos_right hr (by omega)
  omega

theorem differenceRecurrenceLength (n : Nat) : n*(n-1)+1+n*n ≤ 2*n*n+1 := by
  have h : n*(n-1) ≤ n*n := Nat.mul_le_mul_left n (by omega)
  rw [Nat.two_mul, Nat.add_mul]
  omega

theorem strictDifferenceRecurrenceLength (n : Nat) (hn: 0<n) : n*(n-1)+1+n*n ≤ 2*n*n := by
  have h : n*(n-1)+n = n*n := by
    calc
      n*(n-1)+n = n*(n-1)+n*1 := by simp
      _ = n*((n-1)+1) := by rw [Nat.mul_add]
      _ = n*n := by congr 1; omega
  rw [Nat.two_mul, Nat.add_mul]
  omega
end RadialShadowFinite

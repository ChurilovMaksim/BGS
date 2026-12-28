import Std
/-! Exact algebraic Laguerre recurrences, forcing of the opposite sign in an
adjacent degree, signed-mass accounting and finite Markov. Analytic operator
mixing, W6 identification, asymptotics and the LDP are not formalized. -/
namespace Bgs.NativeSignedStrataEntropy

/-- Cleared-denominator recurrence in the difference coordinate; works for
actual rational polynomial evaluations without approximation. -/
theorem inverse_difference (n x prev cur next : Rat)
    (h : (n+1)*next=(2*n+1-x)*cur-n*prev) :
    n*(cur-prev)=(n+1)*(next-cur)+x*cur := by grind only

/-- Alternate the sign of consecutive coefficients before using positivity. -/
theorem signed_neighbors (n x prev cur next : Rat)
    (h : (n+1)*next=(2*n+1-x)*cur-n*prev) :
    (n+1)*(-next)+n*(-prev)= -(2*n+1-x)*cur := by grind only

/-- A positive central signed coefficient forces an adjacent negative of at
least one third as soon as the true middle coefficient is at least n. All
quantities may be cleared to a common denominator. -/
theorem positive_forces_negative (n a l c r : Int) (hn : 1≤n) (ha : n≤a)
    (hc : 0<c) (h : (n+1)*r+n*l= -a*c) : 3*l≤ -c ∨ 3*r≤ -c := by
  by_cases le : 3*l≤ -c
  · exact Or.inl le
  · apply Or.inr
    apply Classical.byContradiction
    intro no
    have H₁ : 0<(n+1)*(3*r+c) := Int.mul_pos (by omega) (by omega)
    have H₂ : 0<n*(3*l+c) := Int.mul_pos (by omega) (by omega)
    have H₃ : 0≤(3*a-(2*n+1))*c := Int.mul_nonneg (by omega) (by omega)
    have id : (n+1)*(3*r+c)+n*(3*l+c)+(3*a-(2*n+1))*c=0 := by
      calc _ = 3*((n+1)*r+n*l+a*c) := by grind only
           _ = 0 := by rw [h]; grind only
    omega

theorem negative_forces_positive (n a l c r : Int) (hn : 1≤n) (ha : n≤a)
    (hc : c<0) (h : (n+1)*r+n*l= -a*c) : -c≤3*l ∨ -c≤3*r := by
  have H := positive_forces_negative n a (-l) (-c) (-r) hn ha (by omega)
       (by grind only)
  omega

/-- Absolute-error stability of either sign on a layer, without dividing
by its possible leading zero. -/
theorem sign_stability (z trueValue err : Int) (h : -err≤trueValue-z ∧ trueValue-z≤err)
    (hz : 2*err<z) : err<trueValue := by omega

theorem negative_sign_stability (z trueValue err : Int)
    (h : -err≤trueValue-z ∧ trueValue-z≤err) (hz : z< -2*err) :
    trueValue< -err := by omega

def sum : List Nat → Nat
 | [] => 0
 | x::xs => x+sum xs

def bad (T : Nat) : List Nat → Nat
 | [] => 0
 | x::xs => (if T<x then 1 else 0)+bad T xs

theorem finite_markov (T : Nat) (xs : List Nat) : T*bad T xs ≤sum xs := by
  induction xs with
  | nil => simp [bad,sum]
  | cons x xs ih =>
    simp only [bad,sum,Nat.mul_add]
    by_cases H : T<x
    · simp [H]; omega
    · simp [H]; omega

theorem block_markov (T c : Nat) (xs : List Nat) (h : sum xs≤c) :
    T*bad T xs≤c := Nat.le_trans (finite_markov T xs) h

/-- Exact bookkeeping for positive minus negative mass and their variation. -/
theorem two_sign_balance (pos neg tot TV : Int) (h1 : pos-neg=tot) (h2 : pos+neg=TV) :
   2*pos=TV+tot ∧ 2*neg=TV-tot := by omega

#print axioms inverse_difference
#print axioms signed_neighbors
#print axioms positive_forces_negative
#print axioms negative_forces_positive
#print axioms sign_stability
#print axioms negative_sign_stability
#print axioms finite_markov
#print axioms block_markov
#print axioms two_sign_balance
end Bgs.NativeSignedStrataEntropy

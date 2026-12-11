import Std
namespace NativeGaussIntegralGuard

/-- Only one- and two-block coarsenings can contribute in degree zero. -/
theorem rank_exponent_positive (k d : Nat) (hk : k ≥ 3) (hd : d ≤ k) :
    1 ≤ 2*k-d-2 := by omega

/-- Elementary arithmetic consequence of the algebraic-integer divisibility gate. -/
theorem no_divisibility_below_dimension (n c : Nat) (hc : 0 < c)
    (hlt : c*c < n) : ¬ n ∣ c*c := by
  intro hd
  have he := Nat.mod_eq_zero_of_dvd hd
  have hpos := Nat.mul_pos hc hc
  rw [Nat.mod_eq_of_lt hlt] at he
  omega

def fac : Nat → Nat
 | 0 => 1
 | n+1 => (n+1)*fac n

def cat (n : Nat) : Nat := fac (2*n) / (fac n * fac (n+1))
def netOneWeight (h : Nat) : Nat :=
  (fac h)^2 * ((List.range h).map fun j => cat j * cat (h-1-j)).sum

def weightCheck (h : Nat) : Prop :=
  netOneWeight h = (fac h)^2 * cat h ∧ fac (2*h-1) < netOneWeight h
instance (h : Nat) : Decidable (weightCheck h) :=
  inferInstanceAs (Decidable (netOneWeight h = (fac h)^2 * cat h ∧ fac (2*h-1) < netOneWeight h))

theorem net_one_strict_samples :
    weightCheck 2 ∧ weightCheck 3 ∧ weightCheck 4 ∧ weightCheck 5 ∧ weightCheck 6 := by decide

#print axioms rank_exponent_positive
#print axioms no_divisibility_below_dimension
#print axioms net_one_strict_samples
end NativeGaussIntegralGuard

import Std

/-! Exact finite Jacobi/Robin algebra only. The native microlocal proof and
transcendental double-scaling estimates are not formalized in this file. -/
namespace HardMonitorRobinClock

/-- U_n(t/2), defined with integer recurrence to avoid trigonometry. -/
def cheb (t : Int) : Nat → Int
  | 0 => 1
  | 1 => t
  | n+2 => t*cheb t (n+1)-cheb t n

theorem chebCassini (t : Int) (n : Nat) :
    (cheb t (n+1))^2-cheb t n*cheb t (n+2)=1 := by
  induction n with
  | zero => simp [cheb]; grind
  | succ n ih =>
    change (cheb t (n+2))^2-cheb t (n+1)*cheb t (n+3)=1
    have h2 : cheb t (n+2) = t*cheb t (n+1)-cheb t n := rfl
    have h3 : cheb t (n+3) = t*cheb t (n+2)-cheb t (n+1) := rfl
    grind

theorem criticalBand (n : Nat) : cheb 2 n = (n:Int) + 1 := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    cases n with
    | zero => rfl
    | succ n =>
      cases n with
      | zero => rfl
      | succ k =>
        have a := ih k (by omega)
        have b := ih (k+1) (by omega)
        change 2*cheb 2 (k+1)-cheb 2 k=_
        rw [a,b]
        simp only [Int.natCast_succ]
        omega

/-- Cross-multiplied uniform one-clock Rayleigh slope, in nonnegative
rational units B=A/E and r=p/q. The added final coefficient is 1/r. -/
theorem rayleighSlope (A E p q m : Nat) (hB : A≤m*E) (hr : p≤q) :
    (A*p^2)*(m+1) ≤ m*(A*p^2+E*q^2) := by
  have hp : p^2≤q^2 := Nat.pow_le_pow_left hr 2
  have hh : A*p^2≤m*(E*q^2) := by
    calc
      A*p^2 ≤ (m*E)*p^2 := Nat.mul_le_mul_right _ hB
      _ = m*(E*p^2) := Nat.mul_assoc _ _ _
      _ ≤ m*(E*q^2) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hp)
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.mul_comm (A*p^2) m]
  omega

#print axioms chebCassini
#print axioms criticalBand
#print axioms rayleighSlope
end HardMonitorRobinClock

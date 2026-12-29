import Lean

/-! Finite geometric convolution and recurrence arithmetic. No
formalization of the physical quantum propagator, analytic Cauchy
estimates, or arbitrary-time operator norms is claimed. -/
namespace NativeOldMovingWordRenewalStability

def geomSum (b : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => geomSum b n + b^n

theorem geom_telescope (b n : Nat) (hb : 1 ≤ b) :
    (b-1)*geomSum b n+1 = b^n := by
  induction n with
  | zero => simp [geomSum]
  | succ n ih =>
    simp only [geomSum, Nat.mul_add, Nat.pow_succ]
    have h : b-1+1=b := by omega
    have hh : (b-1)*(b^n)+b^n = b^n*b := by
      calc
        (b-1)*(b^n)+b^n = (b-1)*(b^n)+1*(b^n) := by simp
        _ = (b-1+1)*(b^n) := (Nat.add_mul _ _ _).symm
        _ = b*(b^n) := by rw [h]
        _ = (b^n)*b := Nat.mul_comm _ _
    omega

theorem weighted_recurrence_dominance (base h defect bound : Nat)
    (hd : defect ≤ bound) : base+h*defect ≤ base+h*bound := by
  have hh := Nat.mul_le_mul_left h hd
  omega

theorem excursion_length (a b c : Nat) : a+b+c=b+(a+c) := by omega

end NativeOldMovingWordRenewalStability

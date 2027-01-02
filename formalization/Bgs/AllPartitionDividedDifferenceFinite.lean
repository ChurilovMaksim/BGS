import Std
namespace Bgs.AllPartitionDividedDifferenceFinite

def dd (a b : Int) : Nat → Int
  | 0 => 0
  | n+1 => a^n + b * dd a b n

theorem dd_mul (a b : Int) (n : Nat) : (a-b)*dd a b n = a^n-b^n := by
  induction n with
  | zero => simp [dd]
  | succ n ih =>
    simp only [dd, Int.pow_succ]
    grind

theorem dd_diagonal (a : Int) (n : Nat) : dd a a (n+1)=(Int.ofNat (n+1))*a^n := by
  induction n with
  | zero => simp [dd]
  | succ n ih =>
    simp only [dd, Int.pow_succ] at *
    grind

-- Polynomial divided-difference algebra, including repeated-root specialization.
def polyDD (a b : Int) (cs : List (Int × Nat)) : Int :=
  (cs.map (fun x => x.1*dd a b x.2)).sum

def polyEval (a : Int) (cs : List (Int × Nat)) : Int :=
  (cs.map (fun x => x.1*a^x.2)).sum

theorem poly_dd_identity (a b : Int) (cs : List (Int × Nat)) :
  (a-b) * polyDD a b cs = polyEval a cs - polyEval b cs := by
  induction cs with
  | nil => simp [polyDD,polyEval]
  | cons c cs ih =>
    simp [polyDD,polyEval] at *
    have h := dd_mul a b c.2
    grind

theorem distinct_root_selector_zero (a b : Int) (cs : List (Int × Nat))
  (hab : a ≠ b) (ha : polyEval a cs = 0) (hb : polyEval b cs = 0) : polyDD a b cs = 0 := by
  have h := poly_dd_identity a b cs
  rw [ha,hb,Int.sub_self] at h
  exact (Int.mul_eq_zero.mp h).resolve_left (by omega)

end Bgs.AllPartitionDividedDifferenceFinite

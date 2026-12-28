import Std
/- Finite arithmetic controls for d77a9a9c; not an asymptotic formalization. -/
namespace BGS.NativeHolonomyHSGapLogLibraryFinite

/-- Integer-cleared form of the two useful projection caps: both directions
    are needed, not a dimension-size estimate when one input has small rank. -/
theorem unequalRankTariff (d r s err num den : Nat) (h₁ : d ≤ s*den)
    (h₂ : d ≤ num*r) (herr : err=min (s*den) (num*r)) : d≤err := by omega

def geom : Nat → Nat
  | 0 => 0
  | n+1 => 2^n+geom n

theorem geomPlusOne (n : Nat) : geom n+1=2^n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [geom,Nat.pow_succ]; omega

/-- Dyadic tariff split: after clearing the common denominator, a growing
    geometric side and a decreasing geometric side each cost ≤ twice peak. -/
theorem twoGreenSides (n m : Nat) :
  (geom n)*2^m+(geom m)*2^n ≤ 2*(2^n*2^m) := by
  have h₁ : geom n ≤ 2^n := by have a:=geomPlusOne n; omega
  have h₂ : geom m ≤ 2^m := by have a:=geomPlusOne m; omega
  have a:=Nat.mul_le_mul_right (2^m) h₁
  have b:=Nat.mul_le_mul_left (2^n) h₂
  rw [Nat.mul_comm (geom m) (2^n)]
  omega

/-- In averaging a word with an index appearing exactly once, conditioning
    on the other entries leaves these two opposite matrix-coordinate terms. -/
theorem centeredSingleton (left right value : Int) :
    left*value*right+left*(-value)*right=0 := by grind

/-- Empirical traceless channel: the certified mean and the centered
    deviation need only add; one must not assume a sample has zero mean. -/
theorem empiricalMargin (radius mean deviation e : Nat) (h : radius≤mean+deviation)
  (h₁ : 8*mean≤e) (h₂ : 4*deviation≤e) : 2*radius≤e := by omega

/-- Normalized vs complete Gram overhead once the product has a target
    Hilbert--Schmidt contraction numerator. -/
theorem productOverhead (N r d m : Nat) (h₁ : N*N*r≤d) (h₂ : N≤N*N)
    (hclock : m≤N) : N*r≤d ∧ m*r≤d := by
  have b:=Nat.le_trans (Nat.mul_le_mul_right r h₂) h₁
  exact ⟨b,Nat.le_trans (Nat.mul_le_mul_right r hclock) b⟩

/-- Native finite numerical witness: 1/sqrt(41)<4/25 strictly. -/
theorem nativeFortyOneGap : (25:Nat)^2 < 41*4^2 := by decide

end BGS.NativeHolonomyHSGapLogLibraryFinite

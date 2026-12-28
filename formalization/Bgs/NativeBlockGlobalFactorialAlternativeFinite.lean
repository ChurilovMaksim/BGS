import Lean

/-! Exact combinatorics and cumulative-mass fencing in the global block
alternative. No native design, asymptotic implication, or eigenvalue
local law is certified by these finite lemmas. -/
namespace Bgs.NativeBlockGlobalFactorialAlternativeFinite

/-- Count of ordered distinct labels among n choices. -/
def falling (n : Nat) : Nat → Nat
  | 0 => 1
  | k+1 => falling n k * (n-k)

/-- Turning a sufficiently large occupancy moment into actual distinct tuples. -/
theorem falling_lower (p n : Nat) (h : 2*p ≤ n) :
    n^p ≤ 2^p * falling n p := by
  induction p with
  | zero => simp [falling]
  | succ k ih =>
    have h1 : 2*k ≤ n := by omega
    have h2 : n ≤ 2*(n-k) := by omega
    have hm := Nat.mul_le_mul (ih h1) h2
    simp only [Nat.pow_succ, falling]
    calc
      n^k * n ≤ (2^k * falling n k) * (2*(n-k)) := hm
      _ = 2^k * 2 * (falling n k*(n-k)) := by grind

/-- A cumulative mass never exceeding the smoothed true CDF and missing
less than half a unit cannot move the half-integer quantile outside its fence. -/
theorem quantile_fence (F B : Rat → Rat) (j lo hi x : Rat)
    (mono : ∀ s t, s ≤ t → F s ≤ F t)
    (deficit : ∀ t, F t ≤ B t ∧ B t - (1:Rat)/2 < F t)
    (blo : B lo ≤ j-1) (bhi : j ≤ B hi)
    (crossing : F x = j-(1:Rat)/2) :
    lo < x ∧ x < hi := by
  have dlo := (deficit lo).1
  have dhi := (deficit hi).2
  constructor
  · by_cases hx : x ≤ lo
    · have hh := mono x lo hx
      grind
    · grind
  · by_cases hx : hi ≤ x
    · have hh := mono hi x hx
      grind
    · grind

/-- The Hölder counting exponent after both losses from the window and
rank cut; all symbols are scalar exponent parameters. -/
theorem flag_exponent (p alpha beta e rho : Rat)
    (hr : rho=p*(alpha+beta-1)-beta) :
    p*(alpha-e)-1-(p-1)*(1-beta+e)=rho-(2*p-1)*e := by grind

/-- The chosen buffer leaves a strictly positive polynomial obstruction. -/
theorem positive_slack (p e rho : Rat) (hr : rho=4*p*e)
    (hp : 0 < p) (he : 0 < e) :
    0 < rho-(2*p-1)*e := by
  have h := Rat.mul_pos hp he
  grind

/-- Dominant finite factorial reference cannot cancel a growing positive excess. -/
theorem subtract_reference (actual reference lower cap : Rat)
    (ha : lower ≤ actual) (hr : reference ≤ cap) :
    lower-cap ≤ actual-reference := by grind

end Bgs.NativeBlockGlobalFactorialAlternativeFinite

#print axioms Bgs.NativeBlockGlobalFactorialAlternativeFinite.falling_lower
#print axioms Bgs.NativeBlockGlobalFactorialAlternativeFinite.quantile_fence
#print axioms Bgs.NativeBlockGlobalFactorialAlternativeFinite.flag_exponent
#print axioms Bgs.NativeBlockGlobalFactorialAlternativeFinite.positive_slack
#print axioms Bgs.NativeBlockGlobalFactorialAlternativeFinite.subtract_reference

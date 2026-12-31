import Std

/-! Finite budget and chronology kernels for the fixed/adaptive Weyl seams.
No formal proof here of the analytic escape, RHS asymptotic or BGS. -/
namespace Bgs.NativeAnchoredCoarseSeamFinite

/-- Once an orthogonal child projection is chosen, a scalar branch has unique
color; no two different surviving scalar histories leave one prefix. -/
theorem survivingScalarUnique {α : Type} (has : α→Bool)
    (disj : ∀ i j, i ≠ j → has i = true → has j = false)
    (i j : α) (hi : has i=true) (hj : has j=true) : i=j := by
  by_cases he : i=j
  · exact he
  · have h := disj i j he hi
    simp [hj] at h

/-- Binary arbitrary-depth local budget; node weights need not come from the
same designated tape at different prefixes. -/
def descendants (p : List Bool → Nat) : Nat → List Bool → Nat
  | 0, w => p w
  | n+1, w => descendants p n (false::w) + descendants p n (true::w)

theorem prefixBudget (p : List Bool → Nat)
    (localBound : ∀ w, p (false::w) + p (true::w) ≤ p w) (h : Nat) (w : List Bool) :
    descendants p h w ≤ p w := by
  induction h generalizing w with
  | zero => simp [descendants]
  | succ h ih =>
    simp only [descendants]
    have u := ih (false::w)
    have v := ih (true::w)
    have z := localBound w
    omega

/-- Cauchy's exact (integer) two-child identity, allowing signs. -/
theorem l2TwoIdentity (a b c d : Int) :
    (a*a+b*b)*(c*c+d*d)-(a*c+b*d)*(a*c+b*d)=(a*d-b*c)*(a*d-b*c) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  simp only [Int.mul_comm, Int.mul_left_comm]
  omega

theorem squareNonnegative (x : Int) : 0≤x*x := by
  rcases Int.le_total 0 x with h|h
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos h h

theorem l2TwoBound (a b c d : Int) :
    (a*c+b*d)*(a*c+b*d)≤(a*a+b*b)*(c*c+d*d) := by
  have hz := squareNonnegative (a*d-b*c)
  have he := l2TwoIdentity a b c d
  omega

/-- Concatenating dates applies the last date on the left, exactly as in a
single cyclically sewn Weyl path. -/
def actWord {α β : Type} (step : β → α → α) : List β → α → α
  | [], x => x
  | i::s, x => actWord step s (step i x)

theorem chronologicalAppend {α β : Type} (step : β→α→α) (x : α) (s t : List β) :
    actWord step (s++t) x=actWord step t (actWord step s x) := by
  induction s generalizing x with
  | nil => simp [actWord]
  | cons i s ih => simp [actWord, ih]

/-- Without at least three simultaneous anchor tapes the fixed equal-weights
example has no positive spare exponent at k=2. -/
theorem noTwoTapeSpare (a b denom : Nat) (ha : 2*a≤denom) (hb : 2*b≤denom)
    (hcover : denom≤a+b) : 2*a=denom ∧ 2*b=denom := by omega

end Bgs.NativeAnchoredCoarseSeamFinite

import Std
import Init.Data.Int.DivMod.Lemmas

namespace NativePrimeExtremeGuard

/-- Adding a nonzero representative cannot fix a residue representative.
    This checks the arithmetic step in the nonconsecutive harmonic-zero guard. -/
theorem next_ne_of_nonzero (p h a : Int)
    (hh0 : 0 ≤ h) (hhp : h < p) (ha0 : 0 < a) (hap : a < p) :
    (h + a) % p ≠ h := by
  by_cases hs : h + a < p
  · rw [Int.emod_eq_of_lt (Int.add_nonneg hh0 (Int.le_of_lt ha0)) hs]
    exact (Int.ne_of_lt (Int.lt_add_of_pos_right h ha0)).symm
  · have hlt : h + a - p < p := Int.sub_lt_iff.mpr (Int.add_lt_add hhp hap)
    have hge : 0 ≤ h + a - p := Int.sub_nonneg.mpr (Int.le_of_not_gt hs)
    rw [← Int.sub_emod_right (h + a) p, Int.emod_eq_of_lt hge hlt]
    exact Int.ne_of_lt (Int.sub_lt_iff.mpr (Int.add_lt_add_left hap h))

def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fac n

def modPow (p a : Nat) : Nat → Nat
  | 0 => 1
  | n+1 => (a * modPow p a n) % p

def harmonicNumeratorGuard (p m c : Nat) : Prop :=
  (c / p) % p =
    ((fac (2*m-1) : Int) *
      (((List.range m).map fun j => (modPow p (j+1) (p-2) : Int)).sum - 1) %
      (p : Int)).toNat

instance (p m c : Nat) : Decidable (harmonicNumeratorGuard p m c) :=
  inferInstanceAs (Decidable ((c / p) % p =
    ((fac (2*m-1) : Int) *
      (((List.range m).map fun j => (modPow p (j+1) (p-2) : Int)).sum - 1) %
      (p : Int)).toNat))

theorem bare_count_samples :
    harmonicNumeratorGuard 5 2 40 ∧
    harmonicNumeratorGuard 7 3 504 ∧
    harmonicNumeratorGuard 11 4 633600 ∧
    harmonicNumeratorGuard 13 5 78624000 ∧
    harmonicNumeratorGuard 17 5 4136140800 := by decide

#print axioms next_ne_of_nonzero
#print axioms bare_count_samples
end NativePrimeExtremeGuard

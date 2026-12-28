import Lean

/-! Scoped finite guards: integer tariff for the two true sparse digit Weyl spans,
and the error inequality after an index-L supergroup cover. No quantum/analytic
limit, spectral arc bound, or diamond norm theorem is asserted by this file. -/
namespace Bgs.LowDigitHeisenbergTransportFinite

theorem pairSpanTariff (k : Nat) :
    (2*k*k)*(2*k*k)=4*(k*k*k*k) := by grind

theorem diamondSquareTariff (a k : Nat) :
    k*(4*(k*k*k*k)*a)=4*a*(k*k*k*k*k) := by grind

/-- Upper bounds for both true and reference masses suffice on an event contained
in the supergroup; the total variation bound need not be paid twice. -/
theorem coveredError (x u l t : Rat) (hx : 0 ≤ x) (hu : 0 ≤ u)
    (ht : 0 ≤ t) (hxl : x ≤ l+t) (hul : u ≤ l) :
    -(l+t) ≤ x-u ∧ x-u ≤ l+t := by grind

theorem centeredCoherentBlock (d c : Rat) (x : Rat) (h : x = d+c) :
    x-d=c := by grind

theorem primitiveDepth (p a : Nat) (h : 0<p) :
    (p*p-1)*a+a = p*p*a := by cases p with
    | zero => omega
    | succ p => simp [Nat.succ_mul, Nat.mul_succ, Nat.add_mul]; grind

end Bgs.LowDigitHeisenbergTransportFinite

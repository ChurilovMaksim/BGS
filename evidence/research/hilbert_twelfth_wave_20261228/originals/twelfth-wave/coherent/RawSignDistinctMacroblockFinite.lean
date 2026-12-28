import Std

/-! Finite algebraic kernels for raw sign-equivalence macroblock reduction.
The nested operator gap, dynamical inputs and full canonical trace theorem
are not formalized by these narrow constituent statements. -/
namespace Bgs.RawSignDistinctMacroblockFinite

/-- The extra nested projection loses at most a factor three of the
previous two-step loss budget (cleared nonnegative units). -/
theorem nestedLoss (l1 l2 r1 r2 : Nat)
    (h1 : r1≤l1) (h2 : r2≤2*l1+2*l2) : r1+r2≤3*(l1+l2) := by omega

/-- The same loss scale persists under nested monitoring. -/
theorem gapScale (l1 l2 r1 r2 gap : Nat)
    (h1 : r1≤l1) (h2 : r2≤2*l1+2*l2) (old : gap≤r1+r2) :
    gap≤3*(l1+l2) := by omega

/-- In an odd modular offset circle a self-opposite centered residue is zero. -/
theorem oddSelfOpposite (c N : Nat) (hc : c<N) (hodd : N%2=1)
    (h : (c+c)%N=0) : c=0 := by
  by_cases ht : c+c<N
  · rw [Nat.mod_eq_of_lt ht] at h
    omega
  · have hlt : c+c-N<N := by omega
    have he : c+c=(c+c-N)+N := by omega
    rw [he,Nat.add_mod_right,Nat.mod_eq_of_lt hlt] at h
    omega

/-- A nonzero word in an odd modular circle has unequal sign reversals,
expressed through one of its nonzero residue coordinates. -/
theorem nonzeroSignUnique (c N : Nat) (hc : c<N) (hodd : N%2=1)
    (hnz : c≠0) : (c+c)%N≠0 := by
  intro h
  exact hnz (oddSelfOpposite c N hc hodd h)

/-- A pair of equal and opposite full-record relations would force a
self-opposite coordinate (integer modular algebra shadow). -/
theorem incompatibleSigns (a b N : Nat) (ha : a<N) (hn : N%2=1)
    (h0 : a≠0) (hEq : a=b) : (a+b)%N≠0 := by
  rw [← hEq]
  exact nonzeroSignUnique a N ha hn h0

/-- A non-antipodal Bell seam graph loses at least one full D variable. -/
theorem bellBoundaryPower (D c q : Nat) (hD : 1≤D) (hc : c<q) :
    D^c * D ≤ D^q := by
  rw [← Nat.pow_succ]
  exact Nat.pow_le_pow_right hD (by omega)

/-- Whole Bell matching with c cycles costs at most D^q numerator. -/
theorem bellBoundaryCap (D c q : Nat) (hD : 1≤D) (hc : c≤q) :
    D^c ≤ D^q := Nat.pow_le_pow_right hD hc

/-- A nonzero involutive shift in a 2q-cycle is the antipodal one. -/
theorem antipodal (r t : Nat) (ht0 : 0<t) (ht : t<r)
    (inv : (t+t)%r=0) : t+t=r := by
  by_cases hlt : t+t<r
  · rw [Nat.mod_eq_of_lt hlt] at inv
    omega
  · have hlt' : t+t-r<r := by omega
    have he : t+t=(t+t-r)+r := by omega
    rw [he,Nat.add_mod_right,Nat.mod_eq_of_lt hlt'] at inv
    omega

/-- A uniformly bounded error per clock costs at most N times its cap,
prior to the canonical N² normalization. -/
theorem canonicalBudget (clockCount B N : Nat) (h : clockCount≤N) :
    clockCount*B≤N*B := Nat.mul_le_mul_right _ h

end Bgs.RawSignDistinctMacroblockFinite
#print axioms Bgs.RawSignDistinctMacroblockFinite.nestedLoss
#print axioms Bgs.RawSignDistinctMacroblockFinite.gapScale
#print axioms Bgs.RawSignDistinctMacroblockFinite.oddSelfOpposite
#print axioms Bgs.RawSignDistinctMacroblockFinite.nonzeroSignUnique
#print axioms Bgs.RawSignDistinctMacroblockFinite.incompatibleSigns
#print axioms Bgs.RawSignDistinctMacroblockFinite.bellBoundaryPower
#print axioms Bgs.RawSignDistinctMacroblockFinite.bellBoundaryCap
#print axioms Bgs.RawSignDistinctMacroblockFinite.antipodal
#print axioms Bgs.RawSignDistinctMacroblockFinite.canonicalBudget

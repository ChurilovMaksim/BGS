import Lean

/-! BGS-TRACE-2018 companion: exact finite prices, endpoints and void
separators for the 41-period passive comparator. The sine-kernel argument
and the native pulse criterion are not machine-certified here. -/
namespace Bgs.NativeCanonicalPassivePlateauFinite

/-- Pair the literal tent-square weight at the twenty strictly inner
clock positions. The numbers are the numerators of half of the profile. -/
theorem tentSquareWeightSum : ((List.range 10).map
    (fun s : Nat => (39-4*s)^2)).sum = 5730 := by decide

/-- All three integer comparisons after clearing positive denominators:
endpoint > target, geometric estimate at a=1/16 < target, and the
first admissible root has a void probability separated from sine. -/
theorem endpointSeparators :
    32*5730 = 183360 ∧ 41^2 = 1681 ∧
    8*1681 < 3*183360 ∧ 3*4*183360 < 8*169*1681 ∧ 82 < 2*75 := by decide

/-- Exact normalization of the void gap numerator. -/
theorem gapComplement (a : Rat) : (41-40*a)-1=40*(1-a) := by grind

/-- Finite clock congruences at the two consecutive positive-weight
positions cannot both be phase identities for 0<a<=1. Abstracted as
the integer linear certificate 53-52=1. -/
theorem consecutivePhaseCertificate (x : Rat) (y z : Int)
    (h52 : 52*x=41*(y:Rat)) (h53 : 53*x=41*(z:Rat)) :
    x=41*((z:Rat)-(y:Rat)) := by grind

/-- A nonnegative variable with mean one and second moment at most two
satisfies the scalar consequence of the Cauchy bound. -/
theorem voidSecondMoment (h m : Rat) (hh : 0 ≤ h) (hm : m ≤ 2)
    (hc : 1 ≤ h*m) : 1 ≤ 2*h := by
  have ht := Rat.mul_le_mul_of_nonneg_left hm hh
  grind

end Bgs.NativeCanonicalPassivePlateauFinite

#print axioms Bgs.NativeCanonicalPassivePlateauFinite.tentSquareWeightSum
#print axioms Bgs.NativeCanonicalPassivePlateauFinite.endpointSeparators
#print axioms Bgs.NativeCanonicalPassivePlateauFinite.gapComplement
#print axioms Bgs.NativeCanonicalPassivePlateauFinite.consecutivePhaseCertificate
#print axioms Bgs.NativeCanonicalPassivePlateauFinite.voidSecondMoment

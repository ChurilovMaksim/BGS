import Lean

/-! Narrow finite integer kernels. No circle transport duality, analytic Egorov,
matrix logarithm, mixing, inverse function, Baire or weak convergence formalized here. -/
namespace Bgs.NativeOrderShiftPlanckNormFinite

theorem orderedCrossingNoOpposition (i j : Nat)
    (hi : i < j) (hj : j < i) : False := by omega

theorem discrepancyMedianEquality (p c t : Int)
    (ht : t < 1) (h : max (p-c) (c-p) ≤ t) : p = c := by omega

theorem sortingRankBracket (rank below atOrBelow N : Int)
    (hlo : below ≤ rank) (_hhi : rank ≤ atOrBelow)
    (ha : N - below ≤ 1) : N-rank ≤ 1 := by omega

theorem disjointPairReservoirBound (n pairs bad good : Int)
    (hp : n-1 ≤ 2*pairs) (hb : 4*bad ≤ n)
    (hg : good=pairs-bad) : n-2 ≤ 4*good := by omega

theorem markedPairReserveRemainder (good selected error remain : Int)
    (hsel : 2*selected ≤ good+2*error)
    (hremain : remain = good-selected) : good-2*error ≤ 2*remain := by omega

theorem doubledMomentBudget (h J Hmax : Nat) (hh : h ≤ J)
    (hJ : 2*J ≤ Hmax) : 2*h ≤ Hmax := by omega

theorem finiteLagMultiplicity (H d : Nat) (hd : d≤H) : H-d≤H := by omega

theorem oppositeDirectionCount (a b : Int) (ha0 : 0≤a) (hb0 : 0≤b) (h : a=0 ∨ b=0) :
    max (a-b) (b-a)=a+b := by
  rcases h with ha|hb
  · subst a; omega
  · subst b; omega

end Bgs.NativeOrderShiftPlanckNormFinite

#print axioms Bgs.NativeOrderShiftPlanckNormFinite.orderedCrossingNoOpposition
#print axioms Bgs.NativeOrderShiftPlanckNormFinite.discrepancyMedianEquality
#print axioms Bgs.NativeOrderShiftPlanckNormFinite.sortingRankBracket
#print axioms Bgs.NativeOrderShiftPlanckNormFinite.disjointPairReservoirBound
#print axioms Bgs.NativeOrderShiftPlanckNormFinite.markedPairReserveRemainder
#print axioms Bgs.NativeOrderShiftPlanckNormFinite.doubledMomentBudget
#print axioms Bgs.NativeOrderShiftPlanckNormFinite.finiteLagMultiplicity
#print axioms Bgs.NativeOrderShiftPlanckNormFinite.oppositeDirectionCount

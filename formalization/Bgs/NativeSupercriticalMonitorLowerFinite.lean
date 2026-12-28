import Std

/-! Narrow exact constants and prefix-index guards for supercritical
collision-conditioned pressure lower bound. No Gibbs, quantum, propagation,
pressure exponent, or singular-value formalization. -/
namespace NativeSupercriticalMonitorLowerFinite

-- beta = B/D = 1/2 + 10^-160; all exact rational comparisons
-- below are cleared against their positive integer denominators.
def B : Nat := 10^160+2
def D : Nat := 2*10^160

theorem exact_margin :
    (1 : Nat)<5 ∧ D<2*B ∧ B*(10^70+1)<D*10^70 ∧
    B*10^161>25*D*(2*10^159) ∧
    12*B<100*D ∧ 8<10^160 ∧
    B*(2*10^244-1)>D*10^244 := by
  decide

theorem conditioning_forward_prefix (h n j : Int)
    (hn : h≤n) (hj : 0<j) (hh : j≤h) :
    -n≤0 ∧ 0≤j-1 ∧ j-1≤n := by omega

theorem conditioning_inverse_prefix (h n j : Int)
    (hn : h≤n) (hj : 0<j) (hh : j≤h) :
    -n≤-j ∧ -j≤-1 ∧ -1≤n ∧ -n≤-j+1 ∧ -j+1≤0 := by omega

theorem half_retained (event good total : Nat) (hg : event≤2*good)
    (he : good≤event) (ht : event≤total) :
    event≤2*good ∧ good≤total := by omega

-- A threshold weighted mass estimate, in integer finite-mass form.
theorem positive_rank_budget (cap rank mass : Nat)
    (h : mass≤cap*rank) (hpos : 0<mass) : 0<rank := by
  by_cases hz : rank=0
  · subst rank
    simp at h
    omega
  · omega

end NativeSupercriticalMonitorLowerFinite

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms NativeSupercriticalMonitorLowerFinite.exact_margin
#print axioms NativeSupercriticalMonitorLowerFinite.conditioning_forward_prefix
#print axioms NativeSupercriticalMonitorLowerFinite.conditioning_inverse_prefix
#print axioms NativeSupercriticalMonitorLowerFinite.half_retained
#print axioms NativeSupercriticalMonitorLowerFinite.positive_rank_budget

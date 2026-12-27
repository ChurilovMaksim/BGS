import Std

/-! Scoped finite/algebra kernels for balanced static signed survival. The
operator estimates, reduced-density calculation over complex Hilbert spaces,
analytic Schur pole and limiting traces remain the accompanying proof. -/
namespace Bgs.EveryBalancedStaticCalendarFinite

/-- Cycle reversal maps the second endpoint of every transformed representative
into its required class. The reversal convention here is sigma inverse=sigma. -/
theorem reversedSecond {I L : Type} (inv sigma : I → I) (x : I → L)
    (hreversal : ∀ a, inv (sigma (inv a)) = sigma a) (a : I) :
    x (inv (sigma (inv a))) = x (sigma a) := by rw [hreversal]

/-- Every variable of a deranged balanced pair appears in another replica.
Equality on other representatives forces equality on this representative. -/
theorem reducedPairDiagonal {I L : Type} (p inv : I → I) (x x' : I → L)
    (hpi : ∀ a, inv (p a)=a) (hnp : ∀ a, p a≠a)
    (hni : ∀ a, inv a≠a) (a : I)
    (hother : ∀ b, b≠a → (x b,x (inv b))=(x' b,x' (inv b))) :
    (x a,x (inv a))=(x' a,x' (inv a)) := by
  have h1 := congrArg Prod.snd (hother (p a) (hnp a))
  rw [hpi] at h1
  have h2 := congrArg Prod.fst (hother (inv a) (hni a))
  exact Prod.ext h1 h2

/-- Distinct-edge count for derangement cycles: the only repeated undirected
edges are the two-cycles, each counted twice before removing duplicates. -/
theorem collisionTypes (r pairs twocycles edges allowed : Nat)
    (h1 : edges+twocycles=r) (h2 : allowed+edges=pairs) :
    allowed+r=pairs+twocycles := by omega

/-- Rank-times-marginal estimate in cleared denominators: rank ≤ N−1,
operator norm squared ≤4, marginal uniform on N(N−1). -/
theorem rankMarginalBudget (n rk tr : Nat) (hrk : rk≤n-1)
    (htr : tr≤4*rk) : n*tr≤4*(n*(n-1)) := by
  have h1 : tr≤4*(n-1) := Nat.le_trans htr (Nat.mul_le_mul_left 4 hrk)
  calc
    n*tr≤n*(4*(n-1)) := Nat.mul_le_mul_left n h1
    _ =4*(n*(n-1)) := by ac_rfl

/-- First-order pole changes consist of one scalar shift and bounded errors
from two resolvent arguments and the centered correction. -/
theorem poleShiftBudget (observed scalarShift e1 e2 e3 bound : Int)
    (h : observed≤scalarShift+e1+e2+e3)
    (h1 : e1≤bound) (h2 : e2≤bound) (h3 : e3≤bound) :
    observed≤scalarShift+3*bound := by omega

/-- Replacing a pole argument costs the product of two small couplings and
one small shift. Formalized in common nonnegative integer units. -/
theorem resolventChangeBudget (b c shift B C E : Nat)
    (hb : b≤B) (hc : c≤C) (hs : shift≤E) :
    b*c*shift≤B*C*E := Nat.mul_le_mul (Nat.mul_le_mul hb hc) hs

/-- Two distinct opposite-sign pairings sharing a merged connected class:
a class with at least two old two-leg pairs has at least four legs. -/
theorem mergedClass (oldPairs size : Nat) (h : 2≤oldPairs)
    (hsize : size=2*oldPairs) : 4≤size := by omega

end Bgs.EveryBalancedStaticCalendarFinite
#print axioms Bgs.EveryBalancedStaticCalendarFinite.reversedSecond
#print axioms Bgs.EveryBalancedStaticCalendarFinite.reducedPairDiagonal
#print axioms Bgs.EveryBalancedStaticCalendarFinite.collisionTypes
#print axioms Bgs.EveryBalancedStaticCalendarFinite.rankMarginalBudget
#print axioms Bgs.EveryBalancedStaticCalendarFinite.poleShiftBudget
#print axioms Bgs.EveryBalancedStaticCalendarFinite.resolventChangeBudget
#print axioms Bgs.EveryBalancedStaticCalendarFinite.mergedClass

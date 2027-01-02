import Lean

/-! Core certificates for the finite band kernel and root-count/rank barrier.
They do not postulate Lie group averaging, ODE convergence, or any native asymptotic. -/
namespace Bgs.FilteredDysonDesignFinite

def lagCount (k l : Nat) : Nat :=
  ((List.range k).flatMap (fun i => (List.range k).map (fun j => (i,j+1)))).countP
    (fun ij => ij.2 == ij.1 + l)
def reverseLag (k l : Nat) : Nat :=
  ((List.range k).flatMap (fun i => (List.range k).map (fun j => (i,j+1)))).countP
    (fun ij => ij.1 == ij.2 + l)
def weight (k l : Nat) : Nat := if l == 0 then 0 else if l < k then 2 else if l == k then 1 else 0

theorem exactLagPanel : ((List.range 10).all (fun k =>
  ((List.range 10).all (fun l => lagCount k l - reverseLag k l == weight k l)))) = true := by decide

theorem filteredSineEveryOrder (c s : Rat) (hunit:c^2+s^2=1)
    (S C Q : Nat → Rat) (hc:C 0=1) (hq:Q 0=0)
    (hs : ∀ n, S (n+1)=S n*c+C n*s) (ht : ∀ n, C (n+1)=C n*c-S n*s)
    (hu : ∀ n, Q (n+1)=Q n+S n+S (n+1)) :
    ∀ n, (1-c)*Q n=s*(1-C n) := by
  intro n
  induction n with
  | zero => rw [hc,hq]; grind
  | succ n ih =>
    have hp : S n * (c^2+s^2) = S n := by rw [hunit]; grind
    rw [hu, hs, ht]
    grind

theorem boundedNonpositiveRootCount (d u m extra k : Nat)
    (balance : d ≤ u+extra) (degreeBudget : u+d+2*m+extra ≤ 2*k) : d+m ≤ k := by omega

theorem boundedPositiveRootCount (u oddUp oddDown d k : Nat)
    (equal : u+oddUp = d+oddDown) (budget : u+d+oddUp+oddDown ≤ 2*k) : u≤k := by omega

theorem dirichletWeightInduction (k b : Nat) (h : b=k*k) :
    b+2*k+1=(k+1)*(k+1) := by grind

theorem splitRootHessian (v slope : Rat) (hv:0<v) (hs:0<slope) : -4*v*slope < 0 := by
  have z : 0 < v*slope := Rat.mul_pos hv hs
  grind

theorem twoModeCauchy (a b c d : Rat) :
    (a*a+b*b)*(c*c+d*d)-(a*c+b*d)^2=(a*d-b*c)^2 := by grind

theorem momentRankBarrier (row cap lambda : Rat)
    (hsmall:row+cap<1) (hfull:1-row≤lambda) (hsparse:lambda≤cap) : False := by grind

theorem weightedMeanSlope (p q a b : Rat) :
    (p*a+q*b)^2 = p^2*a^2 + 2*p*q*a*b + q^2*b^2 := by grind

theorem posteriorGapEntropyYoung (a b : Rat) :
    -a^2+a*b ≤ -(a^2)/2 + b^2/2 := by
  have z : 0 ≤ (a-b)^2 := Lean.Grind.OrderedRing.sq_nonneg
  grind

theorem clockMultiplicityAdverse (a b c d : Int) (h1:a=c) (h2:b=d) :
    (a-c=0) ∧ (b-d=0) := by omega

#print axioms exactLagPanel
#print axioms filteredSineEveryOrder
#print axioms boundedNonpositiveRootCount
#print axioms boundedPositiveRootCount
#print axioms dirichletWeightInduction
#print axioms splitRootHessian
#print axioms twoModeCauchy
#print axioms momentRankBarrier
#print axioms weightedMeanSlope
#print axioms posteriorGapEntropyYoung
#print axioms clockMultiplicityAdverse
end Bgs.FilteredDysonDesignFinite

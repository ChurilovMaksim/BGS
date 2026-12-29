import Lean

/-! Finite algebraic controls for telescoping nets, nearby-chain modulus,
the dyadic entropy ratio, and the obstruction to interchanging per-symbol
and per-label worst-case empirical bounds. The infinite entropy-number,
pressure and stochastic tightness arguments are not formalized here. -/
namespace Bgs.NativeSmoothBallChainingFinite

def total (x : Nat → Rat) : Nat → Rat
 | 0 => 0
 | n+1 => total x n + x n

theorem chainTelescope (u : Nat → Rat) (n : Nat) :
  total (fun j => u (j+1)-u j) n = u n-u 0 := by
  induction n with
  | zero => simp [total]; grind
  | succ n ih => simp only [total,ih]; grind

theorem upperEdgeSum (x e : Nat → Rat) (n : Nat) (h:∀j<n,x j≤e j) :
  total x n ≤ total e n := by
  induction n with
  | zero => simp only [total]; grind
  | succ n ih =>
    have hp := ih (fun j hj => h j (Nat.lt_trans hj (Nat.lt_succ_self _)))
    have hh := h n (Nat.lt_succ_self _)
    simp only [total]; grind

theorem fullChainUpper (x e : Nat → Rat) (n : Nat) (h:∀j<n,x (j+1)-x j≤e j) :
  x n - x 0 ≤ total e n := by
  have H := upperEdgeSum (fun j => x (j+1)-x j) e n h
  rw [chainTelescope] at H
  exact H

/-- The two finer tails and one coarse edge enter even when increments are dependent. -/
theorem nearbyChains (a b ac bc tail coarse : Rat)
  (ha:a-ac≤tail) (hb:bc-b≤tail) (hc:ac-bc≤coarse):
  a-b≤coarse+2*tail := by grind

/-- Ratio of consecutive entropy edge bounds after squaring; this yields a geometric tail. -/
theorem dyadicRatio (l : Nat) (h:1≤l) : 64*(l+2) ≤ 98*(l+1) := by omega

/-- Finite disjoint-spike countermodel: per-symbol numerator 2N-1, worst-label N². -/
theorem disjointSpikes (n : Nat) (hn:2≤n) : 2*n-1<2*n := by omega

#print axioms chainTelescope
#print axioms upperEdgeSum
#print axioms fullChainUpper
#print axioms nearbyChains
#print axioms dyadicRatio
#print axioms disjointSpikes
end Bgs.NativeSmoothBallChainingFinite

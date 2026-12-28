import Std
/-! Scoped finite/algebra kernels for the one-copy balanced boundary theorem.
The static operator estimates, full Hilbert-space rank comparison, analytic
slow pole, open Wiener path sums and native asymptotic remain separate proofs. -/
namespace Bgs.OneCopyBalancedBlockBoundaryFinite

/-- A permutation commuting with the successor map has its value on any
iterated successor determined by its initial value. -/
theorem commuteIterates {I : Type} (p s : I → I)
    (hc : ∀ a, p (s a)=s (p a)) (a : I) (k : Nat) :
    p (Nat.rec a (fun _ z=>s z) k)=Nat.rec (p a) (fun _ z=>s z) k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    change p (s (Nat.rec a (fun _ z=>s z) k)) =
      s (Nat.rec (p a) (fun _ z=>s z) k)
    rw [hc,ih]

/-- A bipartite graph with two ends per class, with at least one cycle longer
than two edges, has at most r−1 components. Here units count edge pairs. -/
theorem nonparallelCycleBudget (r c long extra : Nat)
    (hl : 1≤long) (he : long≤extra) (h : c+extra=r) : c+1≤r := by omega

/-- Rank telescoping: a fixed rank budget per term bounds any ℓ-term sum. -/
theorem rankPowerBudget (xs : List Nat) (R : Nat)
    (h : ∀ x∈xs,x≤R) : xs.sum≤xs.length*R := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have ht : ∀ x∈as,x≤R := by intro x hx; exact h x (by simp [hx])
    have hh := ih ht
    simp only [List.sum_cons,List.length_cons,Nat.add_mul]
    omega

/-- Rank × op norm squared divided by uniform exterior marginal, in
cleared denominators. -/
theorem rankPowerMarginal (n ell rk tr : Nat)
    (hr : rk≤2*ell*(n-1)) (ht : tr≤4*rk) :
    n*tr≤8*ell*(n*(n-1)) := by
  have h1 : tr≤4*(2*ell*(n-1)) := Nat.le_trans ht (Nat.mul_le_mul_left 4 hr)
  calc
    n*tr≤n*(4*(2*ell*(n-1))) := Nat.mul_le_mul_left n h1
    _ =(4*2)*(ell*(n*(n-1))) := by ac_rfl
    _ =8*ell*(n*(n-1)) := by
      change 8*(ell*(n*(n-1))) = (8*ell)*(n*(n-1))
      exact (Nat.mul_assoc ..).symm

/-- A seam length is one extra application past the free seam. The
common extra application cancels in each difference. -/
theorem seamDifference (a b : Int) : (a+1)-(b+1)=a-b := by omega

/-- An endpoint center run has one transition coupling and h−1 interior
centered steps, with no free choice of its departure position. -/
theorem endpointRunFactors (h : Nat) (hh : 1≤h) : 1+(h-1)=h := by omega

/-- If all runs are internal, each has an entry and exit, while an endpoint
run carries at most one small coupling. Multiplication budget in common units. -/
theorem boundaryCoupling (b c G B C H : Nat)
    (hb : b≤B) (hc : c≤C) (hg : G≤H) : (b+c)*G≤(B+C)*H :=
  Nat.mul_le_mul (Nat.add_le_add hb hc) hg

end Bgs.OneCopyBalancedBlockBoundaryFinite
#print axioms Bgs.OneCopyBalancedBlockBoundaryFinite.commuteIterates
#print axioms Bgs.OneCopyBalancedBlockBoundaryFinite.nonparallelCycleBudget
#print axioms Bgs.OneCopyBalancedBlockBoundaryFinite.rankPowerBudget
#print axioms Bgs.OneCopyBalancedBlockBoundaryFinite.rankPowerMarginal
#print axioms Bgs.OneCopyBalancedBlockBoundaryFinite.seamDifference
#print axioms Bgs.OneCopyBalancedBlockBoundaryFinite.endpointRunFactors
#print axioms Bgs.OneCopyBalancedBlockBoundaryFinite.boundaryCoupling

/-
Exact finite oriented position exchange and support kernels; no assertion
of the native asymptotic spectral gap or the native pin is formalized.
-/
import Std

namespace Bgs.NativeLocalSwapPhaseFinite

/-- If (S^q-I)d lies in the homogeneous force kernel and is too sparse to be
nonzero there, any period of Ld was already a period of d. Abstract form does
not assume division in the coefficient ring. -/
theorem sparsePeriodTransfer {W : Type} (z d : W) (S L Δ : W → W)
    (mass : W → Nat) (threshold : Nat)
    (toKernel : S (L d) = L d → L (Δ d) = z)
    (detect : ∀ w, L w = z → w ≠ z → threshold ≤ mass w)
    (short : mass (Δ d) < threshold)
    (fix : Δ d = z → S d = d) : S (L d) = L d → S d = d := by
  intro h
  apply fix
  by_cases hn : Δ d = z
  · exact hn
  · have hm := detect (Δ d) (toKernel h) hn
    omega

/-- The assertion that fixed physical words have 0 average per unrestricted
genuine swap uses two cancellations, whereas selecting context phases before
summing need not preserve the first zero. Unnormalized real Hadamard example
has one fully matched site-pair, four endpoint indices and two distinct
center labels. -/
def h (u a : Nat) : Int := if u=1 ∧ a=1 then -1 else 1
def localTerm (a b u v : Nat) : Int := h u a * h u b * h a v * h b v
def weightedSwap (keep : Int → Int → Bool) : Int := Id.run do
  let mut total : Int := 0
  for a in List.range 2 do
    for b in List.range 2 do
      if a ≠ b then
        for u in List.range 2 do
          for v in List.range 2 do
            for uu in List.range 2 do
              for vv in List.range 2 do
                let t := localTerm a b u v
                let s := localTerm a b uu vv
                if keep t s then total := total+t*s
  return total

theorem phasePartition :
    weightedSwap (fun _ _ => true) = 0 ∧
    weightedSwap (fun t s => decide (t=s)) = 16 ∧
    weightedSwap (fun t s => decide (t≠s)) = -16 := by decide

/-- Exact error aggregation on independent pair packages: select a subset
of links whose local absolute cost is at most x per disturbed link. -/
def subsetCosts (x : Nat) : Nat → List Nat
 | 0 => [1]
 | n+1 => let old := subsetCosts x n; old ++ old.map (fun a => x*a)

theorem sumScale (x : Nat) (xs : List Nat) :
    (xs.map (fun a => x*a)).sum = x*xs.sum := by
  induction xs with
  | nil => simp
  | cons a xs ih => simp [ih,Nat.mul_add]

theorem completeLinkExpansion (x n : Nat) :
    (subsetCosts x n).sum = (1+x)^n := by
  induction n with
  | zero => simp [subsetCosts]
  | succ n ih =>
    rw [subsetCosts, List.sum_append, sumScale, ih, Nat.pow_succ, Nat.mul_add]
    simp [Nat.mul_comm]

end Bgs.NativeLocalSwapPhaseFinite

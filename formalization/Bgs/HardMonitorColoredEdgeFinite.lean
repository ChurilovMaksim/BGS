import Std

/-! Exact combinatorics and dimension bookkeeping behind the sharpened
unit-boundary count.  No assertion that the semiclassical proof is formalized. -/
namespace HardMonitorColoredEdge

/-- After a shift m, the buffered exit of one candidate lies within the
protected interior history of every other candidate. Both endpoints matter. -/
theorem longLagWitness (T M q m : Nat)
    (hq0 : T+1≤q) (hq1 : q≤T+M) (hm0 : M≤m) (hm1 : m≤T+1) :
    m+(q-m)=q ∧ q-m≤T := by omega

/-- The only unseparated mixed dates in the sine test have early index
strictly below M, so their weights are O(M/T). -/
theorem omittedMixedIndex (T M p j : Nat)
    (hj : j<T+M) (h : T+1<j-p) : p<M ∧ p+2<M := by omega

/-- Traces in common integer units: a positive frame operator with
eigenvalue cap den and low spectral mass at most half its trace has at
least half its trace divided by den in high-rank capacity. -/
theorem variableThresholdRank (v low high den rank : Nat)
    (decomp : low+high=v) (hl : 2*low≤v) (hh : high≤den*rank) :
    v≤2*(den*rank) := by omega

/-- Averaging over a bounded number of color weights (without a
normalization of the total mass). -/
theorem colorWeightCap (w : List Nat) (k : Nat) (h : ∀ a∈w, a≤k) :
    w.sum≤w.length*k := by
  induction w with
  | nil => simp
  | cons a t ih =>
    have ha := h a (by simp)
    have htail : ∀ a∈t, a≤k := by
      intro b hb
      exact h b (by simp [hb])
    have ht := ih htail
    simp only [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

#print axioms longLagWitness
#print axioms omittedMixedIndex
#print axioms variableThresholdRank
#print axioms colorWeightCap
end HardMonitorColoredEdge

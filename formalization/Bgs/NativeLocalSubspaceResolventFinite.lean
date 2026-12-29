import Lean

/-! Discrete arithmetic kernels of the bin/stripe and rank arguments.
No semiclassical estimate, matrix spectral theorem, or BGS limit is formalized here. -/
namespace Bgs.NativeLocalSubspaceResolventFinite

theorem nearOneOfTwo (a b d : Nat) (h : d ≤ a + b) :
    d ≤ 2*a ∨ d ≤ 2*b := by omega

theorem separationFromOrigin (a b d : Nat) (h : b ≤ a + d) :
    b - a ≤ d := by omega

theorem binCoverWidth (q r l : Nat) (h : l ≤ r) (hq : r ≤ 2*q) :
    r + 2*l ≤ 6*q := by omega

theorem arcPairWeight (a b d : Nat) (h : d ≤ a+b) :
    (1+d) ≤ 2*(1+a) ∨ (1+d) ≤ 2*(1+b) := by omega

theorem squaredTailWeight (a d : Nat) (h : 1+d ≤ 2*(1+a)) :
    (1+d)*(1+d) ≤ 4*((1+a)*(1+a)) := by
  have hh := Nat.mul_le_mul h h
  simpa [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] using hh

theorem weightedTerm (x y b : Nat) (h : x ≤ b) :
    x*y ≤ b*y := Nat.mul_le_mul_right y h

theorem weightedSum (xs : List (Nat × Nat)) (b : Nat)
    (h : ∀ p ∈ xs, p.1 ≤ b) :
    (xs.map (fun p => p.1*p.2)).sum ≤ b*(xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons p ps ih =>
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    apply Nat.add_le_add
    · exact weightedTerm p.1 p.2 b (h p (by simp))
    · exact ih (by intro t ht; exact h t (by simp [ht]))

theorem rankSumFromMatching (a b e : Nat) (ha : a ≤ e) (hb : b ≤ e) :
    a + b ≤ 2*e := by omega

theorem binMassBound (badBins q width : Nat) (h : q ≤ width) :
    badBins*q ≤ badBins*width := Nat.mul_le_mul_left badBins h

end Bgs.NativeLocalSubspaceResolventFinite

#print axioms Bgs.NativeLocalSubspaceResolventFinite.nearOneOfTwo
#print axioms Bgs.NativeLocalSubspaceResolventFinite.separationFromOrigin
#print axioms Bgs.NativeLocalSubspaceResolventFinite.binCoverWidth
#print axioms Bgs.NativeLocalSubspaceResolventFinite.arcPairWeight
#print axioms Bgs.NativeLocalSubspaceResolventFinite.squaredTailWeight
#print axioms Bgs.NativeLocalSubspaceResolventFinite.weightedTerm
#print axioms Bgs.NativeLocalSubspaceResolventFinite.weightedSum
#print axioms Bgs.NativeLocalSubspaceResolventFinite.rankSumFromMatching
#print axioms Bgs.NativeLocalSubspaceResolventFinite.binMassBound

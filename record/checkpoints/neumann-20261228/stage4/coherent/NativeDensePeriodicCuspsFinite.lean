import Std
/- Finite logical core of the dense-cusp argument; no formalization of Egorov is claimed. -/
namespace BGS.NativeDensePeriodicCuspsFinite

/-- If every nonfast coordinate derivative is killed, and one cusp also
kills the fast derivative, no nonzero differential remains. -/
theorem incompatibleFlatChart {I K : Type} [Zero K] (d : I → K) (i : I)
    (nonzero : ∃ j, d j ≠ 0)
    (slow : ∀ j, j ≠ i → d j = 0) (fast : d i = 0) : False := by
  obtain ⟨j,h⟩ := nonzero
  by_cases e : j = i
  · exact h (e ▸ fast)
  · exact h (slow j e)

/-- An all-transverse scheme paying overlap in a primary coordinate and
strictly under-spending the transverse sum needs some genuine gain. -/
theorem needsTransverseGain (ap am bp bm k : Nat) (primary : ap+am>k)
    (transverse : bp+bm<k) : bp<ap ∨ bm<am := by omega

/-- Lattice-gap no-wrap abstraction: every nonzero displacement costs at
least the shortest-lattice norm, ruled out by the two endpoint bounds. -/
theorem noWrap {Λ : Type} [Zero Λ] (size : Λ → Nat) (e : Λ) (l B : Nat)
    (minimum : ∀ z, z ≠ 0 → l ≤ size z) (small : size e ≤ B) (h : B<l) : e=0 := by
  by_cases hz : e=0
  · exact hz
  · have := minimum e hz
    omega

end BGS.NativeDensePeriodicCuspsFinite

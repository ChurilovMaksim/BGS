import Lean

namespace NativeCyclicFactorialLanguageEntropySignedDeletionFinite

theorem overlapBound (K r d : Nat) (hK : 2 ≤ K) (_hr : 2*K < r)
    (hd : r-K+1 < d) : r-d ≤ K-2 := by omega

theorem nonNeighborDisjoint (K r l₁ l₂ o₁ o₂ : Nat) (hK : 2 ≤ K)
    (hr : 2*K < r) (h₁ : r ≤ l₁) (h₂ : r ≤ l₂)
    (ho₁ : o₁ ≤ K-2) (ho₂ : o₂ ≤ K-2) :
    l₁ < l₁-o₁+(l₂-o₂) := by omega

theorem trimmedPositive (K r l o : Nat) (_hr : 2*K < r)
    (hl : r ≤ l) (ho : o ≤ K-2) : 0 < l-o := by omega

end NativeCyclicFactorialLanguageEntropySignedDeletionFinite

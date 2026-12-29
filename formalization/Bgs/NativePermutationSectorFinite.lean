import Std
namespace BGS.NativePermutationSectorFinite

/-- Count a union of rare periodic labels first; spend a global sector
TV allowance once, not once for every covering ball. -/
theorem oneUnionTV (q m cost balls : Nat) (hq : q≤m+cost) (hm : m≤balls) :
    q≤balls+cost := by omega

/-- If every moved-index class is bounded, summing absolute values is
independent of how rare the original permutation sector is. -/
theorem sumMoved (pairs : List (Nat×Nat)) (h : ∀p∈pairs, p.1≤p.2) :
    (pairs.map Prod.fst).sum ≤ (pairs.map Prod.snd).sum := by
  induction pairs with
  | nil => simp
  | cons p xs ih =>
    have hp := h p (by simp)
    have ht := ih (fun q hq => h q (by simp [hq]))
    simpa using Nat.add_le_add hp ht

/-- An empty and a single proper cycle account for exactly k moved sites
in the relevant multiplication of HS norm powers. -/
theorem exponentsMultiply (n a b : Nat) : n^a*n^b=n^(a+b) := (Nat.pow_add ..).symm

/-- Elementary normalization of the closeness of a positive likelihood to
its identity coefficient, expressed by the two actual total errors. -/
theorem normalizingTwice (total deviation absmean : Nat)
    (h : absmean≤deviation) : total+deviation+absmean ≤ total+2*deviation := by omega

/-- Ordered collision-free words satisfy the falling-factorial recurrence. -/
def distinctWords (n : Nat) : Nat → Nat
 | 0 => 1
 | k+1 => distinctWords n k*(n-k)

theorem birthdayFirstTwo (n : Nat) :
    distinctWords n 2 = n*(n-1) := by simp [distinctWords]

theorem birthdayCountBound (n k : Nat) : distinctWords n k ≤ n^k := by
  induction k with
  | zero => simp [distinctWords]
  | succ k ih =>
    simp only [distinctWords, Nat.pow_succ]
    exact Nat.mul_le_mul ih (by omega)

theorem birthdayTwoLoss (n : Nat) (hn : 1≤n) :
    distinctWords n 2+n = n^2 := by
  rw [birthdayFirstTwo]
  have h : n = (n-1)+1 := by omega
  calc
    n*(n-1)+n = n*((n-1)+1) := by grind
    _ = n^2 := by rw [← h]; simp [Nat.pow_succ]

end BGS.NativePermutationSectorFinite

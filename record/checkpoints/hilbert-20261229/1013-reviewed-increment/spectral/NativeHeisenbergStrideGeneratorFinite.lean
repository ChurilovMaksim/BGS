import Lean

/-! Finite combinatorial and algebraic kernels for the stride estimate.
No claim of a Lean proof of semiclassical mixing, of the analytic asymptotic,
or of the literal BGS conjecture. -/
namespace Bgs.HeisenbergStrideGenerator

/-- Count a restricted factorization only if this divisor actually visits n at the admissible time. -/
def visit (n k B : Nat) : Nat := if 0 < k ∧ k ∣ n ∧ n / k ≤ B then 1 else 0
def divis (n k : Nat) : Nat := if k ∣ n then 1 else 0

theorem singleVisit (n k B : Nat) : visit n k B ≤ divis n k := by
  unfold visit divis
  split <;> rename_i h
  · simp [h.2.1]
  · omega

/-- The arithmetic visit multiplicity is bounded by the truncated divisor
count, for any finite list of allowed factors and with no density assumption. -/
theorem multiplicity (ks : List Nat) (n B : Nat) :
    (ks.map (fun k => visit n k B)).sum ≤ (ks.map (fun k => divis n k)).sum := by
  induction ks with
  | nil => simp
  | cons k ks ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add (singleVisit n k B) ih

/-- A vector of r prime-exponents attains maximum v exactly when it is
inside the larger cube but not the smaller: the two cardinalities telescope. -/
theorem maximumShell (r v : Nat) : ((v+1)^r-v^r)+v^r=(v+1)^r := by
  exact Nat.sub_add_cancel (Nat.pow_le_pow_left (by omega) r)

/-- A finite histogram upper error controls the missing mass's squared
error, since each negative normalized deviation is at most one. -/
theorem negativeSquares (xs : List Rat)
    (hx : ∀ x ∈ xs, 0 ≤ x ∧ x ≤ 1) :
    (xs.map (fun x => x*x)).sum ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := hx a (by simp)
    have ht := ih (fun x h => hx x (by simp [h]))
    have hm := Rat.mul_le_mul_of_nonneg_right ha.2 ha.1
    simp at *
    grind

/-- Closed form of the first-harmonic finite Toeplitz repair, after
clearing its positive denominator 1-2x^2. -/
theorem toeplitzRepair (x : Rat) :
    1+(-x)*x+(-x)*x=1-2*x*x ∧ x+(-x)*1=0 := by grind

/-- Every surviving d multiple of p gives the same rational clock alias
at k=t on the full comparison grid of order pt; no prime-density claim. -/
theorem endpointExactAlias (p t u : Nat) : p*t ∣ t*(p*u) := by
  refine ⟨u, ?_⟩
  simp [Nat.mul_comm,Nat.mul_left_comm]

/-- Every native row finite lower near-revival at n≤24 follows from the
exact order and telescoping; here certify the worst power's norm margin,
clearing denominators of τ and the Wiener norm bound 79/50. -/
theorem nativeFiniteMargin :
    (100*45*41^23*41^24*79 : Nat) < 50*10^80 := by decide

end Bgs.HeisenbergStrideGenerator
#print axioms Bgs.HeisenbergStrideGenerator.singleVisit
#print axioms Bgs.HeisenbergStrideGenerator.multiplicity
#print axioms Bgs.HeisenbergStrideGenerator.maximumShell
#print axioms Bgs.HeisenbergStrideGenerator.negativeSquares
#print axioms Bgs.HeisenbergStrideGenerator.toeplitzRepair
#print axioms Bgs.HeisenbergStrideGenerator.endpointExactAlias
#print axioms Bgs.HeisenbergStrideGenerator.nativeFiniteMargin

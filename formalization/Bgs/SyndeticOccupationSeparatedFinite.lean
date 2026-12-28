import Lean

/-! Exact finite combinatorics in the syndetic primitive cancellation proof.
Does not certify native analytic inputs or any asymptotic spectral statement. -/
namespace Bgs.SyndeticOccupationSeparated

/-- An endpoint perturbation may charge at most two different active blocks.
Summing the charges gives an edge-cover certificate even with repetitions. -/
theorem touchedBound (n : Nat) (cs : List Nat) (hc : ∀ x ∈ cs, x ≤ 2)
  (hcover : n ≤ cs.sum) : n ≤ 2 * cs.length := by
  have work : ∀ xs : List Nat, (∀ x ∈ xs, x ≤ 2) → xs.sum ≤ 2 * xs.length := by
    intro xs
    induction xs with
    | nil => simp
    | cons h t ih =>
      intro hall
      have hh := hall h (by simp)
      have ht := ih (by intro x hx; exact hall x (by simp [hx]))
      simp only [List.sum_cons, List.length_cons]
      omega
  exact Nat.le_trans hcover (work cs hc)

/-- A unique marker in a circular word pins every translation preserving it:
the only remaining assumption is freeness of translations at that site. -/
theorem uniqueMarkerKillsPeriod {ι G : Type} (shift : G → ι → ι) (zero : G)
  (mark : ι → Prop) (j : ι) (hj : mark j) (hunique : ∀ y, mark y → y = j)
  (hfree : ∀ g, shift g j = j → g = zero)
  (g : G) (periodic : ∀ i, mark i → mark (shift g i)) : g = zero :=
  hfree g (hunique _ (periodic j hj))

/-- The nonzero macroscopic anchor cannot be cancelled by all other signed anchors. -/
theorem anchorDominates (d e s : Int) (he₁ : -d ≤ 4*e)
    (he₂ : 4*e ≤ d) (hs : s=d+e ∨ s= -d+e) :
    3*d ≤ 4*s ∨ 4*s ≤ -(3*d) := by omega

/-- A phase within 1/256 turns of the reference ray at each of at most eight
dates stays separated from the imaginary axis after a 1/8-turn Dirichlet choice.
All uncertainties are measured in units of 1/256 turns. -/
theorem guardedPositiveAngle (center err h : Int) (hc₁ : -32 ≤ center)
    (hc₂ : center ≤ 32) (hn : h ≤ 8) (he₁ : -h ≤ err) (he₂ : err ≤ h) :
    -64 < center+err ∧ center+err < 64 := by omega

/-- A zero forced block erases every perturbation term avoiding its incident links. -/
theorem untouchedProductZero (before after : List Rat) :
    (before ++ 0 :: after).prod = 0 := by
  induction before with
  | nil => simp [List.prod]
  | cons h t ih => simpa [List.prod, ih] using (show h * (t ++ 0 :: after).prod = 0 by rw [ih]; simp)

theorem twoOpposedSums (allSum matched : Int) (e b : Int)
    (ht : allSum ≤ e) (hm : e+b ≤ matched) : allSum-matched ≤ -b := by omega

end Bgs.SyndeticOccupationSeparated

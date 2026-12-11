import Lean.Elab.Tactic.Omega

namespace Bgs.NativeBlockWard

/-- Two consecutive states determine any prescribed inhomogeneous recurrence,
also over an odd composite residue ring, where division may fail. -/
theorem recurrenceDetermined {α : Type u} (step : Nat → α → α → α) (a b : Nat → α)
    (ha : ∀ i, a (i+2) = step i (a i) (a (i+1)))
    (hb : ∀ i, b (i+2) = step i (b i) (b (i+1)))
    (h₀ : a 0 = b 0) (h₁ : a 1 = b 1) : ∀ i, a i = b i := by
  have join : ∀ i, a i = b i ∧ a (i+1) = b (i+1) := by
    intro i
    induction i with
    | zero => exact ⟨h₀,h₁⟩
    | succ j ih =>
      refine ⟨ih.2, ?_⟩
      change a (j+2)=b (j+2)
      rw [ha j, hb j, ih.1, ih.2]
  intro i
  exact (join i).1

def next (x : Int × Int) : Int × Int := (6*x.1-x.2,x.1)
def prev (x : Int × Int) : Int × Int := (x.2,6*x.2-x.1)
theorem backward (x : Int × Int) : prev (next x)=x := by
  rcases x with ⟨a,b⟩
  apply Prod.ext <;> simp [prev,next] <;> omega
theorem forward (x : Int × Int) : next (prev x)=x := by
  rcases x with ⟨a,b⟩
  apply Prod.ext <;> simp [prev,next] <;> omega

/-- Scalar maximum principle behind the 1/4 inverse bound, at the largest signed excursion. -/
theorem maximumPrinciple (left center right R : Int)
    (h₁ : left ≤ center) (h₂ : right ≤ center) (hr : -R ≤ left-6*center+right) :
    4*center ≤ R := by omega

/-- Edge count in an open cluster, unlike the incorrect charge m at one bad site. -/
theorem runEdgeBudget (k : Nat) (nonempty : 1 ≤ k) :
    2*(k+1) ≤ 4*k := by omega

theorem shiftDecomposition (u v w u' v' w' : Int) :
    (u-u')-6*(v-v')+(w-w') = (u-6*v+w)-(u'-6*v'+w') := by omega

/-- In the explicit 7-resonant difference-only counterexample the independent
Pell source fails the second forced congruence, although its difference is zero. -/
theorem modularCounterexample : ¬ (7 : Int) ∣ (next (next (1,0))).2 := by decide

end Bgs.NativeBlockWard

#print axioms Bgs.NativeBlockWard.recurrenceDetermined
#print axioms Bgs.NativeBlockWard.backward
#print axioms Bgs.NativeBlockWard.forward
#print axioms Bgs.NativeBlockWard.maximumPrinciple
#print axioms Bgs.NativeBlockWard.runEdgeBudget
#print axioms Bgs.NativeBlockWard.shiftDecomposition
#print axioms Bgs.NativeBlockWard.modularCounterexample

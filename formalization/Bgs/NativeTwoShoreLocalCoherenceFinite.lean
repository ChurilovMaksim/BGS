/- Finite slice/collar and chronological endpoint-count logic; no analytic rigidity claim is certified by this file. -/
import Std
namespace BGS.NativeTwoShoreLocalCoherenceFinite

/-- Shared spectator coordinates cancel when taking the partial trace of a graded slice. -/
theorem partialTraceGrade (a b s : Int) : (a+s)-(b+s)=a-b := by omega

/-- Sparse supports cannot contribute to a nonzero forbidden displacement. -/
theorem noGradedOverlap {α : Type} (A : α → Prop) (s : α → α)
    (h : ∀ x, A x → ¬ A (s x)) (x : α) : ¬ (A x ∧ A (s x)) := by
  intro hx
  exact h x hx.1 hx.2

/-- Joint zero collars can differ from exact zero only if an individual
pair has a nonzero collared charge. This requires commuting joint labels. -/
theorem collarDichotomy {ι α : Type} (x : ι → α) (z : α) (C : α → Prop)
    (h : ∀ i, C (x i)) : (∀ i, x i = z) ∨ ∃ i, C (x i) ∧ x i ≠ z := by
  classical
  by_cases hh : ∀ i, x i = z
  · exact Or.inl hh
  · apply Or.inr
    have ex : ∃ i, x i ≠ z := by
      apply Classical.byContradiction
      intro hn
      exact hh (fun i => Classical.byContradiction (fun hne => hn ⟨i,hne⟩))
    obtain ⟨i,hi⟩ := ex
    exact ⟨i,h i,hi⟩

def bit : Bool → Nat | true => 1 | false => 0

def covers (a : Bool) : List Bool → Nat
  | [] => 0
  | b::bs => bit (a || b) + covers b bs

def mass : List Bool → Nat
  | [] => 0
  | b::bs => bit b + mass bs

/-- Count a long surviving run: every covered link is incident to a good
endpoint, and each interior endpoint is charged at most twice. -/
theorem pathCover (a : Bool) (bs : List Bool) : covers a bs ≤ bit a + 2 * mass bs := by
  induction bs generalizing a with
  | nil => simp [covers,mass]
  | cons b bs ih =>
    have hb := ih b
    have h : bit (a || b) ≤ bit a + bit b := by cases a <;> cases b <;> decide
    simp only [covers,mass]
    omega

end BGS.NativeTwoShoreLocalCoherenceFinite

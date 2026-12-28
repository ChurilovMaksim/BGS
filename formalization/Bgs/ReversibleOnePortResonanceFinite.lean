import Lean

/-! Finite kernels only: the crossed cofactor equations, unit-circle
Blaschke denominator, and orbit transitivity step. No assertion here
formalizes a random matrix density, ergodic lift, or limiting theorem. -/
namespace Bgs.ReversibleOnePortResonanceFinite

/-- Eliminate a common port resolvent numerator to recover the
rank-one paraorthogonal polynomial relation. -/
theorem rankOneCofactors (p b q z r g : Rat)
    (h₁ : p*g=p-z*q) (h₂ : p*g=b*r) : p=z*q+b*r := by grind

/-- The two Blaschke denominator squared norms agree on a unit circle. -/
theorem boundaryNorm (a b x y : Rat) (h : x*x+y*y=1) :
    (1-a*x-b*y)^2+(a*y-b*x)^2=(x-a)^2+(y-b)^2 := by
  have hh : (a*a+b*b)*(x*x+y*y)=a*a+b*b := by rw [h]; grind
  grind

/-- The positive numerator of an interior Blaschke factor. -/
theorem nonnegativeSpeedNumerator (a b : Rat) (h : a*a+b*b≤1) :
    0≤1-(a*a+b*b) := by grind

def steps {α : Type} (f : α → α) : Nat → α → α
  | 0, x => x
  | n+1, x => f (steps f n x)

theorem constantOnOrbit {α β : Type} (f : α → α) (g : α → β)
    (hg : ∀ x, g (f x)=g x) (n : Nat) (x : α) : g (steps f n x)=g x := by
  induction n with
  | zero => rfl
  | succ n ih => simp [steps,hg,ih]

/-- Transitivity of the full extension, not of its base, is the finite
condition which makes all invariant observables constant. -/
theorem transitiveInvariant {α β : Type} (f : α → α) (g : α → β)
    (hg : ∀ x, g (f x)=g x) (ht : ∀ x y, ∃ n, steps f n x=y) :
    ∀ x y, g x=g y := by
  intro x y
  obtain ⟨n,hn⟩ := ht x y
  rw [← hn]
  exact (constantOnOrbit f g hg n x).symm

end Bgs.ReversibleOnePortResonanceFinite

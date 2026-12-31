import Lean

/-! Finite algebraic kernels for the uniform two-fixed-anchor subgroup dichotomy.
No formalization of compact Lie theory, analytic paths, or native asymptotics. -/
namespace Bgs.TwoFixedAnchorGapFinite

/-- An orbit-centralizing map with a fixed base point fixes the transitive orbit. -/
theorem transitiveCentralFixed {α γ : Type} (act : γ → α → α) (p : α → α) (x : α)
    (comm : ∀ g y, p (act g y) = act g (p y)) (orb : ∀ y, ∃g, act g x=y)
    (fix : p x=x) : ∀ y, p y=y := by
  intro y
  obtain ⟨g,hg⟩ := orb y
  rw [← hg, comm, fix]

/-- The nontrivial cycle lengths are offsets+2. -/
theorem movedCycles (offsets : List Nat) :
  (offsets.map (fun x => x+2)).sum ≤ 2*(offsets.map (fun x => x+1)).sum := by
  induction offsets with
  | nil => simp
  | cons a xs ih => simp only [List.map_cons, List.sum_cons]; omega

theorem exactAnchorGcd : Nat.gcd 7 41=1 ∧ Nat.gcd 252 41=1 ∧ Nat.gcd 36 41=1 := by decide

theorem boundedPowerGrid (d m j h K : Nat) (hm : 0<m) (hj : 0<j) (hh : 0<h)
    (aj : j≤K) (ah : h≤K) (divisor : d ∣ m*(j*h)) : d≤m*(K*K) := by
  have p := Nat.mul_pos hm (Nat.mul_pos hj hh)
  have w := Nat.le_of_dvd p divisor
  exact Nat.le_trans w (Nat.mul_le_mul_left m (Nat.mul_le_mul aj ah))

/-- With one short lift per coordinate there cannot be a change of integral branch. -/
theorem noShortIntegralJump (m x y z : Int) (h : x-y-z=8*m)
    (small : -8<x-y-z ∧ x-y-z<8) : m=0 := by omega

theorem fullCenterRank (v N : Nat) (hv : 0<v) (hN : N ∣ v) (hr : v≤N) : v=N := by
  exact Nat.le_antisymm hr (Nat.le_of_dvd hv hN)

#print axioms transitiveCentralFixed
#print axioms movedCycles
#print axioms exactAnchorGcd
#print axioms boundedPowerGrid
#print axioms noShortIntegralJump
#print axioms fullCenterRank
end Bgs.TwoFixedAnchorGapFinite

import Lean

/-! Finite algebraic controls for the sparse physical circle cocycle
rigidity theorem. The analytic weighted insertion, Hölder coding,
pressure and geometric boundary estimates remain external. -/
namespace Bgs.W6SparsePhysicalCircleCocycleRigidity

-- Additive exact edge-gauge identity in an integer phase lift.
theorem gaugeFromTwoLoops (a b e back : Int)
    (h1 : a + e + back = 0) (h2 : b + back = 0) :
    e = b - a := by omega

-- Inserting one local block separates the periodic motif product.
theorem insertionPhase (pre post p : Int) :
    pre + p + post - (pre + post) = p := by omega

-- Chordal-error budget abstracted into a signed real (rational) error.
theorem twoLoopErrorBudget (a b e back ε : Rat)
    (h1 : -ε ≤ a + e + back ∧ a + e + back ≤ ε)
    (h2 : -ε ≤ b + back ∧ b + back ≤ ε) :
    -(2*ε) ≤ e - (b-a) ∧ e - (b-a) ≤ 2*ε := by grind

-- The two comparison loops both fit the short-loop range.
theorem twoLoopLengths (A B C diam : Nat)
    (hA : A ≤ diam) (hB : B ≤ diam) (hC : C ≤ diam) :
    A+1+B ≤ 2*diam+1 ∧ C+B ≤ 2*diam := by omega

-- Proper repeats do not multiply the relative phase budget beyond m.
theorem fullRepeatError (r d m : Nat) (h : r*d = m) :
    d*r = m := by simpa [Nat.mul_comm] using h

end Bgs.W6SparsePhysicalCircleCocycleRigidity

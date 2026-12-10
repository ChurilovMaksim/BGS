import Mathlib.Data.Nat.Basic

/-! Arithmetic part of lifting bounded sums to a strict Heisenberg band.
This does not formalize finite field generators, analytic continuation,
or Lindemann–Weierstrass. -/
namespace Bgs.HeisenbergDegreeSeparation

/-- Two encodings with strictly sub-clock offsets must separately agree
in their multiple of N and their offset. -/
theorem separate (N a b u v : Nat) (hu : u < N) (hv : v < N)
    (h : N*a+u = N*b+v) : a = b ∧ u = v := by
  have hoff : u = v := by
    have hc := congrArg (· % N) h
    simpa [Nat.add_mod, Nat.mod_eq_of_lt hu, Nat.mod_eq_of_lt hv] using hc
  refine ⟨?_, hoff⟩
  have hm : N*a = N*b := by omega
  exact Nat.eq_of_mul_eq_mul_left (by omega) hm

#print axioms separate
end Bgs.HeisenbergDegreeSeparation

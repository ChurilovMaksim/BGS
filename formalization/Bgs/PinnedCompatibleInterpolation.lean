import Std

/-! Finite algebra/arithmetic kernels only. The analytic estimates, complex
matrix interpolation, asymptotics, and the native conjecture are not formalized. -/
namespace Bgs.PinnedCompatibleInterpolation

/-- `none` is a marked physical-zero entry; the other scalar samples do not move. -/
def mass : List (Option Int) → Int
  | [] => 0
  | none :: xs => 1 + mass xs
  | some _ :: xs => mass xs

def raw (r : Nat) (pin : Int) : List (Option Int) → Int
  | [] => 0
  | none :: xs => pin ^ r + raw r pin xs
  | some v :: xs => v ^ r + raw r pin xs

/-- Exact contrast for every degree and every placement of the marked entries. -/
theorem raw_contrast (xs : List (Option Int)) (r : Nat) (u v : Int) :
    raw r u xs - raw r v xs = mass xs * (u ^ r - v ^ r) := by
  induction xs with
  | nil => simp [raw, mass]
  | cons a xs ih =>
    cases a with
    | none =>
      simp only [raw, mass, Int.add_mul, Int.one_mul]
      omega
    | some a =>
      simp only [raw, mass]
      omega

/-- Every sideband of the high-pass Fejér filter is far from the trivial class. -/
theorem highpass_support (q k : Nat)
    (hl : q / 2 + 1 ≤ k + q / 8) (hu : k + 1 ≤ q / 2 + q / 8) :
    q ≤ 4*k ∧ 4*k ≤ 3*q := by omega

/-- Uniform sampled total-variation bound after clearing the denominator J. -/
theorem fejer_budget (q : Nat) (hq : 16 ≤ q) :
    0 < q / 8 ∧ q ≤ 16 * (q / 8) := by omega

/-- A wider Fejér filter still keeps every sideband in the middle half. -/
theorem wide_highpass_support (q k : Nat)
    (hl : q / 2 + 1 ≤ k + q / 4) (hu : k + 1 ≤ q / 2 + q / 4) :
    q ≤ 4*k ∧ 4*k ≤ 3*q := by omega

/-- For q ≥ 16, J = floor(q/4) is positive and the off-node weight
budget q/J - 1 is at most 15/4 after clearing denominators. -/
theorem wide_fejer_budget (q : Nat) (hq : 16 ≤ q) :
    0 < q / 4 ∧ q / 4 < q ∧ 4*q ≤ 19 * (q / 4) := by omega

/-- With R^k=[[u,4v],[2v,u]], the native even-clock return determinant is 32v². -/
theorem even_mesh (u v : Int) (h : u*u - 8*(v*v) = 1) :
    2*(u*u+8*(v*v))-2 = 32*(v*v) := by omega

/-- The odd-clock determinant equals 4(u+4v)² with the *same* norm identity. -/
theorem odd_mesh (u v : Int) (h : u*u - 8*(v*v) = 1) :
    6*(u*u+8*(v*v))+32*(u*v)-2 = 4*((u+4*v)*(u+4*v)) := by
  have t : 6*(u*u+8*(v*v))+32*(u*v)-2 = 4*(u*u)+32*(u*v)+64*(v*v) := by omega
  rw [t]
  grind

end Bgs.PinnedCompatibleInterpolation

#print axioms Bgs.PinnedCompatibleInterpolation.raw_contrast
#print axioms Bgs.PinnedCompatibleInterpolation.highpass_support
#print axioms Bgs.PinnedCompatibleInterpolation.fejer_budget
#print axioms Bgs.PinnedCompatibleInterpolation.even_mesh
#print axioms Bgs.PinnedCompatibleInterpolation.odd_mesh

#print axioms Bgs.PinnedCompatibleInterpolation.wide_highpass_support
#print axioms Bgs.PinnedCompatibleInterpolation.wide_fejer_budget

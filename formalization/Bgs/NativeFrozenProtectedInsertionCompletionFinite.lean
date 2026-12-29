import Lean

/-! Finite reserve and sampling arithmetic; not formalization of Gibbs
periodic mixing, complex phase contraction, or determinant completion. -/
namespace NativeFrozenProtectedInsertionCompletion

theorem reserve_mass (B F : Int) (hF : 10 * F ≤ B) :
    9 * B ≤ 10 * (B - F) := by omega

theorem doubled_phase_reserve_margin (B F S : Int) (hB : 0 ≤ B)
    (hF : 10 * F ≤ B) (hS : 10 * S ≤ B) :
    4 * (S + F) ≤ B - F := by omega

theorem one_marker_large_deviation (mu X : Int)
    (hm : 2 ≤ mu) (hx : X ≤ 1) :
    mu ≤ 2 * (mu - X) := by omega

theorem first_trace_increment_bound (N p q rd : Int)
    (hp1 : -N ≤ p) (hp2 : p ≤ N)
    (hq1 : -N ≤ q) (hq2 : q ≤ N)
    (hr1 : -N ≤ rd) (hr2 : rd ≤ N) :
    -3 * N ≤ p - q - rd ∧ p - q - rd ≤ 3 * N := by omega

end NativeFrozenProtectedInsertionCompletion

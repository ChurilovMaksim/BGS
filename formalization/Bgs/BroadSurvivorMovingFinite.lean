import Std
namespace Bgs.BroadSurvivorMovingFinite
-- Narrow arithmetic kernels for the block trace dimensions and central windows.
-- No claim of complete analytic formalization.
def symDim (n : Nat) : Nat := n * (n + 1) / 2
def altDim (n : Nat) : Nat := n * (n - 1) / 2

theorem symAltDimsFinite : ∀ n : Fin 64,
    symDim n.val + altDim n.val = n.val * n.val := by decide

def gateFits (m t : Nat) : Bool :=
    (t - m / 2 ≤ t) && (t ≤ t + m / 2) &&
    (t + m / 2 ≤ 3 * m) && ((t + m / 2) - (t - m / 2) = m)

theorem paddedCentralGateFinite : ∀ m : Fin 16, ∀ t : Fin 32,
    (m.val > 0 ∧ m.val % 2 = 0 ∧ m.val ≤ t.val ∧ t.val ≤ 2*m.val) →
       gateFits m.val t.val = true := by decide

#print axioms symAltDimsFinite
#print axioms paddedCentralGateFinite
end Bgs.BroadSurvivorMovingFinite

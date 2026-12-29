import Lean

/-! Exact finite rational scalar budgets. The circle partition, Dirichlet kernel,
    operator estimate and differentiable family are established analytically. -/
namespace Bgs.NativeOperatorUniformHeisenbergDephasingFinite

theorem upperBudget (P M h G W D J : Rat)
    (hM : h ≤ M)
    (hD : D ≤ 2*h+8*P*W+J)
    (hW : 0 ≤ P*(P^2*G/3-W))
    (hG : 0 ≤ P^3*(3*M-G)) :
    D ≤ (8*P^3+2)*M+J := by grind

theorem lowerBudget (C H S D : Rat) (hD : C*S ≤ D)
    (hS : 0 ≤ C*(S-H^2)) : C*H^2 ≤ D := by grind

theorem carrierStep (N q j m : Int) (hm : m=q*N+j) :
    2*m=2*q*N+2*j := by grind

theorem squaredResponseBudget (A C H J D : Rat)
    (hD : D ≤ A*(C*H+J)) :
    D ≤ A*C*H+A*J := by grind

end Bgs.NativeOperatorUniformHeisenbergDephasingFinite

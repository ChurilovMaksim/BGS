import Lean

/-! Exact finite rational scalar budgets. The circle partition, spectral theorem,
    and asymptotic assertion are proved analytically in the manuscript companion. -/
namespace Bgs.NativeCompleteAngularCarrierFinite

theorem deletionIdentity (a b : Rat) :
    a+b-1 = (a-1)+(b-1)+1 := by grind

theorem rankBudget (M h L N D R : Rat)
    (hUpper : D - 2*N*R ≤ 3*N+2*h*(2*L+1)+h^2)
    (hLower : 2*N*R-D ≤ 3*N+2*h*(2*L+1))
    (hN : 0 ≤ N)
    (ha : 0 ≤ (M-h)*L) (hb : 0 ≤ h*(L-1))
    (hc : 0 ≤ (M-h)*(M+h)) (hd : 0 ≤ M*L)
    (he : 0 ≤ M^2) :
    (D-2*N*R ≤ 5*N+8*M*L+M^2) ∧
    (2*N*R-D ≤ 5*N+8*M*L+M^2) := by
  constructor <;> grind

theorem recurrenceBudget (M h L C E G : Rat)
    (hE : E ≤ C*G*L*(L+1)+8*h*(2*L+1)+4*h^2)
    (ha : 0 ≤ C*(3*M-G)*L*(L+1))
    (hb : 0 ≤ (M-h)*(2*L+1))
    (hc : 0 ≤ (M-h)*(M+h)) :
    E ≤ 3*C*M*L*(L+1)+8*M*(2*L+1)+4*M^2 := by grind

theorem defectTraceBudget (D E T : Rat) (h : E=2*(D-T)) :
    2*T=2*D-E := by grind

end Bgs.NativeCompleteAngularCarrierFinite

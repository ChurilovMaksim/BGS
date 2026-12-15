import Lean

/-! Pole-safe pair correction (T4), in an arbitrary unital associative
ring. No commutativity, star operation, spectral or norm hypothesis.
This file certifies the algebra, not the analytic transfer estimate. -/
namespace Bgs.NativePinnedCayleyPairGuard

variable {R : Type u} [Lean.Grind.Ring R]

def P (A Q : R) : R := Q*A
def J (A B Q : R) : R := P A Q - P A Q * B * P A Q

/-- Only the left inverse is needed to expose the square in the error. -/
theorem leftDefect (A B Q : R) (hl : Q*(1-A*B) = 1) :
    Q-1 = Q*(A*B) := by
  calc
    _ = Q - Q*(1-A*B) := by rw [hl]
    _ = _ := by grind

theorem correctedSquare (A B Q : R) (hl : Q*(1-A*B) = 1) :
    J A B Q - A = -((Q-1)^2)*A := by
  have hp : P A Q * B = Q-1 := by
    rw [leftDefect A B Q hl]
    unfold P
    grind
  unfold J
  rw [hp]
  unfold P
  grind

/-- With both inverse identities it is legitimate to gather the two
Q factors. No interchange of A and B is used. -/
theorem correctedError (A B Q : R) (hl : Q*(1-A*B) = 1) (hr : (1-A*B)*Q = 1) :
    J A B Q - A = -(Q^2)*(A*B)^2*A := by
  have hq : (A*B)*Q = Q*(A*B) := by
    calc
      _ = Q - (1-A*B)*Q := by grind
      _ = Q-1 := by rw [hr]
      _ = _ := leftDefect A B Q hl
  calc
    _ = -((Q-1)^2)*A := correctedSquare A B Q hl
    _ = -(Q * ((A*B)*Q) * (A*B)) * A := by
      rw [leftDefect A B Q hl]
      grind
    _ = _ := by rw [hq]; grind

/-- No inverse of L or 1-A is required in the factored identity. -/
theorem compensated (A B L Q Z : R) (hl : Q*(1-A*B) = 1)
    (hL : L = 1-B) (hZ : Z = 1-L*Q*(1-A)) :
    Z-B = L*Q*A*L := by
  calc
    _ = L - L*Q*(1-A) := by rw [hZ, hL]; grind
    _ = L * (Q*(1-A*B)) - L*Q*(1-A) := by rw [hl]; grind
    _ = _ := by rw [hL]; grind

/-- Recover P from the compensated observation, using W=L⁻¹. -/
theorem recover (A B L Q Z W : R) (hl : Q*(1-A*B) = 1)
    (hL : L = 1-B) (hZ : Z = 1-L*Q*(1-A))
    (hWL : W*L = 1) (hLW : L*W = 1) :
    W*(Z-B)*W = P A Q := by
  rw [compensated A B L Q Z hl hL hZ]
  calc
    _ = (W*L)*(Q*A)*(L*W) := by grind
    _ = _ := by rw [hWL, hLW]; unfold P; grind

/-- Resolvent bridge away from poles. Here X and Y already include
the scalar i in the analytic Cayley convention. -/
theorem sumFactor (A B X Y : R)
    (hX : (1-A)*(1+X) = 1) (hY : (1+Y)*(1-B) = 1) :
    (1-A)*(1+X+Y)*(1-B) = 1-A*B := by
  calc
    _ = ((1-A)*(1+X))*(1-B) + (1-A)*((1+Y)*(1-B)) - (1-A)*(1-B) := by grind
    _ = _ := by rw [hX, hY]; grind

theorem sumResolvent (A B X Y Q Z : R) (hl : Q*(1-A*B) = 1)
    (hX : (1-A)*(1+X) = 1) (hY : (1+Y)*(1-B) = 1)
    (hY' : (1-B)*(1+Y) = 1) (hZ : (1+X+Y)*(1-Z) = 1) :
    Z = 1-(1-B)*Q*(1-A) := by
  have he : (1-B)*Q*(1-A) = 1-Z := by
    calc
      _ = (1-B)*Q*(1-A)*((1+X+Y)*(1-Z)) := by rw [hZ]; grind
      _ = (1-B)*Q*(1-A)*(1+X+Y)*((1-B)*(1+Y))*(1-Z) := by rw [hY']; grind
      _ = (1-B)*(Q*((1-A)*(1+X+Y)*(1-B)))*(1+Y)*(1-Z) := by
        simp only [Lean.Grind.Semiring.mul_assoc]
      _ = (1-B)*(1+Y)*(1-Z) := by rw [sumFactor A B X Y hX hY, hl]; grind
      _ = _ := by rw [hY']; grind
  rw [he]
  grind

end Bgs.NativePinnedCayleyPairGuard

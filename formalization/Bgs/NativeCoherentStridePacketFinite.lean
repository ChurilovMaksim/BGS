import Lean

/-! Finite retained-packet, adjoint-calendar and noncommutation kernels.
They do not formalize multi-paving or an infinite-dimensional convergence. -/
namespace Bgs.CoherentStridePacket

/-- Each h+u-v in the genuine quadratic response lies in the enlarged range. -/
theorem expandedClock (H h u v : Int)
    (hh : -H ≤ h ∧ h ≤ H) (hu : -H ≤ u ∧ u ≤ H) (hv : -H ≤ v ∧ v ≤ H) :
    -(3*H) ≤ h+u-v ∧ h+u-v ≤ 3*H := by omega

/-- Truncating every color to equal packet size costs strictly fewer than
one full packet per nonempty color. -/
theorem subdivision (a r : Nat) (hr : 0<r) :
    (a/r)*r+a%r=a ∧ a%r<r := by
  constructor
  · have h := Nat.mod_add_div a r
    rw [Nat.mul_comm r (a/r)] at h
    omega
  · exact Nat.mod_lt a hr

structure M where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving DecidableEq

def mul (X Y : M) : M :=
  ⟨X.a*Y.a+X.b*Y.c,X.a*Y.b+X.b*Y.d,X.c*Y.a+X.d*Y.c,X.c*Y.b+X.d*Y.d⟩
def adj (X : M) : M := ⟨X.a,X.c,X.b,X.d⟩
def add (X Y : M) : M := ⟨X.a+Y.a,X.b+Y.b,X.c+Y.c,X.d+Y.d⟩

theorem adjProduct (X Y : M) : adj (mul X Y)=mul (adj Y) (adj X) := by
  cases X <;> cases Y
  simp [mul,adj,Int.mul_comm]

/-- Adjoint pairs, not naive commutation, give the two linear terms. -/
theorem antiCommuteAdj (X Y : M) :
    adj (add (mul X Y) (mul Y X)) =
        add (mul (adj Y) (adj X)) (mul (adj X) (adj Y)) := by
  change add (adj (mul X Y)) (adj (mul Y X))=_
  rw [adjProduct,adjProduct]

theorem erroneousCommutationFails :
    mul ⟨0,1,0,0⟩ ⟨0,0,1,0⟩ ≠ mul ⟨0,0,1,0⟩ ⟨0,1,0,0⟩ := by decide

end Bgs.CoherentStridePacket
#print axioms Bgs.CoherentStridePacket.expandedClock
#print axioms Bgs.CoherentStridePacket.subdivision
#print axioms Bgs.CoherentStridePacket.adjProduct
#print axioms Bgs.CoherentStridePacket.antiCommuteAdj
#print axioms Bgs.CoherentStridePacket.erroneousCommutationFails

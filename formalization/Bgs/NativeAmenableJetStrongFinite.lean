import Lean

/-! Exact finite ingredients of the elementary Følner transference proof;
not a formalization of group amenability, strong convergence or the
semiclassical packet estimate. -/
namespace Bgs.NativeAmenableJetStrongFinite

structure Heis where
  x : Int
  y : Int
  z : Int
  deriving DecidableEq

def mul (a b : Heis) : Heis :=
  ⟨a.x+b.x,a.y+b.y,a.z+b.z+a.x*b.y⟩
def inv (a : Heis) : Heis := ⟨-a.x,-a.y,-a.z+a.x*a.y⟩
def secn (x y : Int) : Heis := ⟨x,y,0⟩
def central (z : Int) : Heis := ⟨0,0,z⟩

/-- Fiber correction sigma(new)^(-1) g sigma(old) for every coordinate. -/
theorem fiberCorrection (g : Heis) (x y : Int) :
    mul (inv (secn (g.x+x) (g.y+y))) (mul g (secn x y)) =
    central (g.z+g.x*y) := by
  cases g
  simp only [mul,inv,secn,central,Heis.mk.injEq]
  grind

/-- Orientation used in the isometry delta_h tensor V(h^-1). -/
theorem shiftOrientation (g h : Heis) :
    inv (mul (inv g) h) = mul (inv h) g := by
  cases g; cases h
  simp only [mul,inv,Heis.mk.injEq]
  grind

/-- Sum of squared common-coordinate discrepancies bounded entrywise. -/
theorem sumErrors (xs : List Rat) (C : Rat) (h : ∀ x ∈ xs, x ≤ C) :
    xs.sum ≤ (xs.length : Rat)*C := by
  induction xs with
  | nil => simp
  | cons a t ih =>
    have ha := h a (by simp)
    have ht : ∀ x ∈ t, x ≤ C := by
      intro x hx
      exact h x (by simp [hx])
    have hs := ih ht
    simp only [List.sum_cons,List.length_cons]
    grind

/-- Exact error-budget scaling when the pulse moves two adjacent factors. -/
theorem spectralLoss (t b₀ b₁ b₂ : Rat) :
    ((t*b₀+t*b₁)^2+(t*b₁+t*b₂)^2)/4 =
    t^2*((b₀+b₁)^2+(b₁+b₂)^2)/4 := by grind

end Bgs.NativeAmenableJetStrongFinite

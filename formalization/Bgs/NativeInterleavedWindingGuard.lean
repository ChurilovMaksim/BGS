import Mathlib

/-! This checks the scalar-coordinate algebra of the four signed jumps.
    It does not formalize conjugacy, shadowing, counting, or the area law. -/
namespace Bgs.NativeInterleavedWindingGuard

theorem fourJumpTelescoping {R : Type*} [CommRing R]
    (L v w : R) (a b c d : ℕ) :
    (L ^ (a+b+c+d) - 1) * v - L ^ (a+b+d) * w -
      L ^ (a+d) * v + L ^ d * w + v =
    L ^ d * (L ^ a * (L ^ (b+c) - 1) * v - (L ^ (a+b) - 1) * w) := by
  simp only [pow_add]
  ring

end Bgs.NativeInterleavedWindingGuard

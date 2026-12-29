import Std
/-! Exact finite Gram, scalar test and rational cap facts. No infinite limiting
argument or general Haar concentration is asserted formalized. -/
namespace Bgs.NativeSignedPrefixFrameFinite

theorem gramFirst (a b c u v : Int) :
    a*(c*u-b*v)+b*(a*v-b*u)=(a*c-b*b)*u := by grind
theorem gramSecond (a b c u v : Int) :
    b*(c*u-b*v)+c*(a*v-b*u)=(a*c-b*b)*v := by grind
theorem pythagoras (w x u v : Int) (h : w*u+x*v=0) :
    (w+u)^2+(x+v)^2=w^2+x^2+(u^2+v^2) := by grind
theorem nondestructivePrefix (A B W P : Int)
    (h : A*W=P) : B*A*W=B*P := by grind
theorem dualFullTrace (z signed mean n : Int)
    (h : signed = n - 1) (hm : mean=1) (hz : z=signed+mean) : z=n := by omega
theorem octahedralSignNorm : (4*(15: Int)-4*9=24) ∧ (4*24=96) := by decide
theorem positivePrice (b : Nat) : 82^(b+1)=82^b*82 := by simp [Nat.pow_succ]
theorem strictKernelOffset (D : Nat) (h : D≥2) : D<1+D^2 := by
  have hp : 1 ≤ D := by omega
  have hc := Nat.mul_le_mul_right D hp
  simp at hc
  rw [Nat.pow_two]
  omega
theorem sparseOneBodyDegree (a b d : Nat) (ha : a≤d) (hb : b≤d) : a+b≤2*d := by omega
end Bgs.NativeSignedPrefixFrameFinite
#print axioms Bgs.NativeSignedPrefixFrameFinite.gramFirst
#print axioms Bgs.NativeSignedPrefixFrameFinite.gramSecond
#print axioms Bgs.NativeSignedPrefixFrameFinite.pythagoras
#print axioms Bgs.NativeSignedPrefixFrameFinite.nondestructivePrefix
#print axioms Bgs.NativeSignedPrefixFrameFinite.dualFullTrace
#print axioms Bgs.NativeSignedPrefixFrameFinite.octahedralSignNorm
#print axioms Bgs.NativeSignedPrefixFrameFinite.positivePrice
#print axioms Bgs.NativeSignedPrefixFrameFinite.strictKernelOffset
#print axioms Bgs.NativeSignedPrefixFrameFinite.sparseOneBodyDegree

import Lean

/-! Exact two-coefficient Gram reconstruction, its Hilbert orthogonal
    remainder and the Frobenius contraction kernel. Does not formalize
    high-dimensional Weingarten or Hahn--Banach. -/
namespace Bgs.OptimalSignedChannelFinite

theorem twoCoordinateGram (a b c u v : Rat) :
 let p := c*u-b*v
 let q := a*v-b*u
 a*p+b*q=(a*c-b*b)*u ∧ b*p+c*q=(a*c-b*b)*v := by
 dsimp; constructor <;> grind

theorem orthogonalRemainder (u v x y : Rat) (h : u*x+v*y=0) :
 (u+x)^2+(v+y)^2=u^2+v^2+(x^2+y^2) := by grind

theorem contractionKernel (a b c d : Rat) :
 (a*a+b*b)*(c*c+d*d)-(a*c+b*d)^2=(a*d-b*c)^2 := by grind

theorem thresholdCorrection (base err target out : Rat)
 (h : err=target-base) (hcor : out=err) : base+out=target := by grind

theorem normalizationAndTrace (n d mass adj : Int)
 (hD : d=n^2-1) (hm : mass=1) (hc : adj=d) : mass+adj=n^2 := by omega

theorem rankDimension (d : Nat) :
 1+d*d=1+d^2 := by simp [Nat.pow_succ]

end Bgs.OptimalSignedChannelFinite

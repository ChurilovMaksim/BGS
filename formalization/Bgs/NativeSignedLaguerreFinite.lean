import Lean

/-! Scoped exact finite polynomial and normalization identities. The analytic
Cauchy extraction, exponential W6 orbit bounds and BGS are not formalized. -/
namespace Bgs.NativeSignedLaguerreFinite

theorem mixedLogTerm (t a b : Rat) :
    t*a*b-((a+b)^2-a^2-b^2)/2=(t-1)*a*b := by grind

theorem laguerreOne (x : Rat) : - (1-x)=x-1 := by grind

theorem laguerreTwo (x : Rat) :
    1-2*x+x^2/2=1-2*x+x*x/2 := by grind

theorem binomialStrataTwo (x t : Rat) :
    t^2+2*t*(x-1)+(1-2*x+x^2/2)
      = (t-1)^2+2*t*x-2*x+x^2/2 := by grind

theorem unmarkedStrataTwo (x : Rat) :
    1+2*(x-1)+(1-2*x+x^2/2)=x^2/2 := by grind

theorem unmarkedStrataThree (x : Rat) :
    1+3*(x-1)+3*(1-2*x+x^2/2)-
      (1-3*x+3*x^2/2-x^3/6)=x^3/6 := by grind

theorem exactSharedCount (a b : Nat) :
    a+b=2*min a b+(a-min a b)+(b-min a b) := by omega

theorem signedOneLayerNegative (r x eps : Rat)
    (hr : 0<r) (he : 0<eps) (hx : x≤1-eps) :
    r*(x-1)<0 := by
  have hh : x-1<0 := by grind
  exact (Rat.mul_neg_iff_of_pos_left hr).mpr hh

end Bgs.NativeSignedLaguerreFinite

import Lean
/-! Exact finite arithmetic of real-degree separation, Bezout alias lifting,
directed-edge stars and determinant-phase normalization. This does not
formalize Lindemann--Weierstrass, analytic continuation, or implicit inversion. -/
namespace Bgs.NativeSingleAbelSpectralFlowFinite

theorem realDegreeSeparation (a b s : Rat) (hs : s≠0) (h : -s*a= -s*b) : a=b := by
 have hp : s*(a-b)=0 := by grind
 have := Rat.mul_eq_zero.mp hp
 grind

theorem jointFrequency (j k hp hq v w s : Rat) (hs : s ≠ 0)
 (hr : -s*j= -s*k) (hi : hp+v=hq+w) : j=k ∧ hp-hq=w-v := by
 have h:=realDegreeSeparation j k s hs hr
 grind

theorem bezoutDealias (m b r t x y : Int) (h : r*m+t*b=1)
 (hm : m*x=m*y) (hb : b*x=b*y) : x=y := by
 have hx : (r*m+t*b)*x=r*(m*x)+t*(b*x) := by grind
 have hy : (r*m+t*b)*y=r*(m*y)+t*(b*y) := by grind
 rw [h] at hx hy
 grind

theorem edgeStar (i i' j j' k l : Nat) (hc : i=i') (hd : j≠j')
 (first : k=i ∨ l=j) (second : k=i' ∨ l=j') : k=i := by grind

theorem distinctPoleBudget (d n m : Nat) (h1 : d≤n) (h2 : n≤m) (h3 : m=d) :
 n=d := by omega

theorem shiftRemainder (b d j s : Int) (hd : d*s=0) (hb : b*s=0) :
 (b+j*d)*s=0 := by
 have h : (b+j*d)*s=b*s+j*(d*s) := by grind
 grind

theorem pairedDeterminantSlope (n a h h' : Rat) (q : n*a=h'-h) (t : Rat) :
 n*(a*t)+h*t=h'*t := by grind

theorem equalFiniteObservations (f g : Nat → Rat) (d : Nat)
 (h : ∀ i≤d, f i=g i) (j : Nat) (hj : j≤d) : f j=g j := h j hj
end Bgs.NativeSingleAbelSpectralFlowFinite
#print axioms Bgs.NativeSingleAbelSpectralFlowFinite.realDegreeSeparation
#print axioms Bgs.NativeSingleAbelSpectralFlowFinite.jointFrequency
#print axioms Bgs.NativeSingleAbelSpectralFlowFinite.bezoutDealias
#print axioms Bgs.NativeSingleAbelSpectralFlowFinite.edgeStar
#print axioms Bgs.NativeSingleAbelSpectralFlowFinite.distinctPoleBudget
#print axioms Bgs.NativeSingleAbelSpectralFlowFinite.shiftRemainder
#print axioms Bgs.NativeSingleAbelSpectralFlowFinite.pairedDeterminantSlope
#print axioms Bgs.NativeSingleAbelSpectralFlowFinite.equalFiniteObservations

import Lean

/-! Exact finite geometry inside the arbitrary-start free-density and joint
heat proof. No claims of a formal stochastic kernel or analytic universality. -/
namespace Bgs.NativeJointAgeFreeDensityFinite

theorem poleHessian (d b : Rat) (h : d^2+b^2 ≠ 0) :
 (1/(d^2+b^2) - (d^2-b^2)/(d^2+b^2)^2) = 2*b^2/(d^2+b^2)^2 := by grind

theorem verticalLogArgument (a b y : Rat) (h : a^2+b^2 ≠ 0) :
 1+(y^2-b^2)/(a^2+b^2)=(a^2+y^2)/(a^2+b^2) := by grind

theorem saddleJacobian (re im b' : Rat) (h : re≠0) (hb : b'= -im/re) :
 (re-im*b')*re=re^2+im^2 := by grind

theorem characteristicFoot (s y v e : Rat) (hy : 0<y) (he : e*y≤s)
 (hs : 8*s≤y*y) (hv : v≥y-e) : v≥7*y/8 := by
 apply Classical.byContradiction
 intro hn
 have h1 : 7*y/8-v>0 := by grind
 have h2 := Lean.Grind.OrderedRing.mul_pos h1 hy
 have h3 : 0≤ v-y+e := by grind
 have h4 : 0≤y := by grind
 have h5 := Lean.Grind.OrderedRing.mul_nonneg h3 h4
 grind

theorem positiveIncoming (x y gap : Rat) (h : 2*gap < x) (hxy : x-y ≤ gap) : gap < y := by grind

theorem countCut (k m N : Nat) (h : k≤m) (hN : 2*m≤N) : 2*k≤N := by omega

theorem shortWindow (l : Nat) : (l^3)^2*l^2=(l^4)^2 ∧ (l^2)^2=l^4 ∧ (l^3)*l=l^4 := by grind

theorem slopeDifference (u v w h : Rat) (hu : u-v≤h) (hv : v-w≤h) : u-w≤2*h := by grind

end Bgs.NativeJointAgeFreeDensityFinite

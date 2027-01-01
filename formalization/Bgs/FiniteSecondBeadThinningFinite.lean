import Lean
/-! Finite rational constituents of Palm thinning kernel comparison and
    sign-sensitive finite-second moment drift absorption only. -/
namespace Bgs.FiniteSecondBeadThinningFinite

private theorem sqNonneg (x : Rat) : 0 ≤ x^2 := by
  by_cases hx : 0≤x
  · exact Rat.pow_nonneg hx
  · have hn : 0≤ -x := by grind
    have he : x^2=(-x)^2 := by grind
    rw [he]
    exact Rat.pow_nonneg hn

theorem kernelDifference (r u l : Rat) :
  2*(r^2+u^2)*(r^2+l^2)-r^2*(r^2+(u-l)^2) =
  r^4+r^2*(u+l)^2+2*u^2*l^2 := by grind

theorem kernelRatioComparison (r u l : Rat) :
  r^2*(r^2+(u-l)^2)≤2*(r^2+u^2)*(r^2+l^2) := by
  have h1 := sqNonneg (r^2)
  have h2 := sqNonneg r
  have h3 := sqNonneg (u+l)
  have h4 := sqNonneg u
  have h5 := sqNonneg l
  have h6 : 0≤r^2*(u+l)^2 := Rat.mul_nonneg h2 h3
  have h7 : 0≤u^2*l^2 := Rat.mul_nonneg h4 h5
  have he := kernelDifference r u l
  grind

theorem harmlessLogSign (v p L : Rat) (h : v≤p) (hL : 0≤L) :
  0≤(v-p)*(-L) := by
  have hp : 0≤p-v := by grind
  have hh : 0≤(p-v)*L := Rat.mul_nonneg hp hL
  grind

theorem harmfulCoefficient (v p d : Rat) (hp : 0≤p) (hd : 0≤d)
    (_hv : p≤v) (hb : (v-p)^2≤d^2) : v-p≤v ∧ v-p≤d := by
  constructor
  · grind
  · by_cases h : v-p≤d
    · exact h
    · have h1 : 0<v-p-d := by grind
      have h2 : 0<v-p+d := by grind
      have hh : 0<(v-p-d)*(v-p+d) := Rat.mul_pos h1 h2
      grind

theorem weightedYoung (m a b : Rat) (hm : 0≤m) :
    2*m*a*b ≤ m*a^2+m*b^2 := by
  have hh := sqNonneg (a-b)
  have hp : 0≤m*(a-b)^2 := Rat.mul_nonneg hm hh
  grind

theorem finalSegmentRelativeFactor (d v A L r : Rat) (hA : A≠0) (_hr : r≠0) :
    d*v*L/(r*A^2)=(d*v/A)*(L/(r*A)) := by grind
#print axioms kernelDifference
#print axioms kernelRatioComparison
#print axioms harmlessLogSign
#print axioms harmfulCoefficient
#print axioms weightedYoung
#print axioms finalSegmentRelativeFactor
end Bgs.FiniteSecondBeadThinningFinite

import Lean

/-! Exact finite pieces of the all-height rank estimate, bounded primitives and
uniform-rank thinning. Does not formalize any analytic realization or BGS. -/
namespace Bgs.NativePrefixFullJointSecularFinite

theorem weakThreshold (x y t : Rat) (h : t*t ≤ x*x+y*y) :
    (x+t)*(x+t)+y*y ≤ 2*(x*(x+t)+y*y) := by grind

theorem nonnegativeProbe (x y t : Rat) (hx : 0 ≤ x) (ht : 0 ≤ t) :
    0 ≤ x*(x+t)+y*y := by
  have ha : 0 ≤ x+t := by grind
  have hp := Rat.mul_nonneg hx ha
  have hs : 0 ≤ y*y := by
    by_cases yy : 0 ≤ y
    · exact Rat.mul_nonneg yy yy
    · have hneg : 0 ≤ -y := by grind
      have hn := Rat.mul_nonneg hneg hneg
      grind
  grind

/-- Sorted thinning is a zero-or-one selector; a remainder formulation avoids
an assumption on divisibility of the number removed by the number present. -/
theorem rankIncrement (k n rem v : Int)
    (hn : 0<n) (hk : 0≤k) (hk' : k≤n) (hr : 0≤rem) (hr' : rem<n)
    (hl : v*n ≤ rem+k) (hu : rem+k < (v+1)*n) : v=0 ∨ v=1 := by
  apply Classical.byContradiction
  intro hb
  have a : v ≤ -1 ∨ 2 ≤ v := by omega
  rcases a with lo|hi
  · have t := Int.mul_nonpos_of_nonpos_of_nonneg (a := v+1) (b := n) (by omega) (by omega)
    omega
  · have t := Int.mul_nonneg (a := v-2) (b := n) (by omega) (by omega)
    grind

theorem retainedPrimitive (u l p a e : Rat) (h : l=p*u+e) :
    (u-l)-(1-p)*a = (1-p)*(u-a)-e := by grind

def obsSum (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => obsSum f n + f n

theorem joiningResets (run : Nat → Int) (n : Nat)
    (h : ∀j, j<n → run j=0) : obsSum run n=0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have q : ∀j, j<n → run j=0 := by intro j hj; apply h; omega
    have e := h n (by omega)
    simp [obsSum,ih q,e]

theorem intervalPrimitive (left right p : Int) (a : -p≤left)
    (b : left≤p) (c : -p≤right) (d : right≤p) :
    -2*p ≤ right-left ∧ right-left ≤ 2*p := by omega

end Bgs.NativePrefixFullJointSecularFinite

import Lean

/-! Finite algebraic kernels for the native overlapping-pair witness.
The physical holonomy approximation, the nonzero Fourier certificate and
the asymptotic passage are imported mathematical inputs, not formalized
in this standalone file. -/
namespace Bgs.OverlappingPairTwirlFinite

/-- Each nontrivial translation subgroup can annihilate at most one label.
Two such subgroups therefore admit a common good label among three. -/
theorem shared_label (p q r a b c : Prop)
    (pq : p∨q) (pr : p∨r) (qr : q∨r)
    (ab : a∨b) (ac : a∨c) (bc : b∨c) :
    (p∧a)∨(q∧b)∨(r∧c) := by grind

/-- Additive exponent identity after the two physical translations.
Signs of nonspecial legs can be absorbed in their arbitrary labels. -/
theorem overlapping_corner (x00 x10 x01 x11 y0 y1 z0 z1 u : Int) :
    (x11+y1+z1+u)+(x00+y0+z0+u)-
    (x10+y1+z0+u)-(x01+y0+z1+u)=x11+x00-x10-x01 := by grind

theorem square_nonnegative (x : Rat) : 0≤x*x := by
  by_cases h : 0≤x
  · exact Rat.mul_nonneg h h
  · have hp : 0≤-x := by grind
    have hh := Rat.mul_nonneg hp hp
    grind

/-- Scalar Cauchy bound for the four unit-factor distances. -/
theorem four_square (a b c d : Rat) :
   (a+b+c+d)*(a+b+c+d)≤4*(a*a+b*b+c*c+d*d) := by
  have ab := square_nonnegative (a-b)
  have ac := square_nonnegative (a-c)
  have ad := square_nonnegative (a-d)
  have bc := square_nonnegative (b-c)
  have bd := square_nonnegative (b-d)
  have cd := square_nonnegative (c-d)
  grind

/-- Exact Cauchy polynomial for every rational q, without an unrealizable
square-root-of-two hypothesis over Rat. The same real-square identity
with q=sqrt(2) in the paper supplies the coefficient three. -/
theorem coefficient_gate (x y q : Rat) :
    (x-q*y)*(x-q*y)≤(1+q*q)*((7*x)*(7*x)+y*y) := by
  have h := square_nonnegative (q*x+y)
  have hx := square_nonnegative x
  have hxq := square_nonnegative (q*x)
  have he : (x-q*y)*(x-q*y)+(q*x+y)*(q*x+y)=(1+q*q)*(x*x+y*y) := by grind
  grind

/-- Actual scalar constants after integrating the four translated energies.
g represents the square of the lower Fourier coefficient gamma. -/
theorem concrete_budget (g k m p q r : Rat)
    (hm : 0≤m) (hp : 0≤p) (hk : k≤g/24)
    (h : (16/3)*(g-m)≤32*p+64*k+64*(q+r)) :
    g/24≤p+m+q+r := by grind

/-- At sufficiently large N the combined holonomy and marginal loss is
less than a hundredth of the fixed squared coefficient.  Two soft edges
then contradict the witness. -/
theorem no_two_soft (g x p q : Rat) (hg : 0<g)
    (h : g/24≤x+p+q) (hx : x<g/100) (hp : p<g/100) :
    ¬q<g/100 := by grind

#print axioms shared_label
#print axioms overlapping_corner
#print axioms four_square
#print axioms coefficient_gate
#print axioms concrete_budget
#print axioms no_two_soft
end Bgs.OverlappingPairTwirlFinite

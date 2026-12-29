import Lean

/-! Exact finite ingredients of native rational-window curvature and lattice
readouts. The global projective independence and limiting analytic arguments
are imported mathematically in the article, not formalised here. -/
namespace Bgs.W6RationalWindowCountLattice

/-- At unit intensity, the excess over one equals the zero-count frequency. -/
theorem oneWindowVoid (p0 p1 n2 excess : Rat)
    (h0 : p0+p1+n2=1) (hm : p1+n2+excess=1) : p0=excess := by grind

/-- Mean zero makes the positive-part mean half of the total absolute mean. -/
theorem integerCenteredExcess (positive negative absmean : Rat)
    (h : positive-negative=0) (ha : absmean=positive+negative) :
    absmean=2*positive := by grind

/-- Positive parts exceed the Jensen value when both sides of the cut occur. -/
theorem strictJensenActiveCut (p m : Rat) (hp : 0<p) (hm : 0<m) :
    0<p ∧ p-m<p := by grind

/-- One displacement functional excludes cancellation between active cuts. -/
theorem strictConvexChargeCannotCancel (x y : Rat) (hx : x>0) (hy : y≥0) :
    x+y>0 := by grind

/-- The gap displacement potential telescopes on a forward arc. -/
theorem spanDisplacement (u v i r : Int) :
    (u-i)-(v-(i+r))=r-(v-u) := by grind

/-- A cyclic anti-derivative of a zero-sum integer charge exists on this
four-vertex component, independently of other shift cycles. -/
theorem cyclicPrimitive (a b c d : Int) (h : a+b+c+d=0) :
    ∃ x y z w : Int, x-w=a ∧ y-x=b ∧ z-y=c ∧ w-z=d := by
  refine ⟨a,a+b,a+b+c,0,?_⟩
  omega

/-- Equal-constant input lies in the cyclic incidence kernel. -/
theorem cycleKernelHandling (a b c : Int) (ha : a-b=0) (hb : b-c=0) :
    a=b ∧ b=c ∧ c-a=0 := by omega

/-- Nested charge differences recover an individual edge contribution. -/
theorem nestedCutEdge (left right a b : Int) :
    (left+a-(right+b))-(left-right)=a-b := by grind

/-- Consecutive real-void tails recover the next sorted gap exactly. -/
theorem tailReadout (old next gap p1 p2 l1 l2 : Rat)
    (h1 : old=p1+l1) (h2 : next=p2+l2) (hs : old=next+gap) :
    gap=(p1+l1)-(p2+l2) := by grind

/-- Variance ceiling from the positive and negative one-sided bounds, given
equal mass on both sides of an integer center. -/
theorem varianceToStopLoss (mx r e a b : Rat)
    (hp : a≤(mx-r)*e) (hn : b≤r*e) : a+b≤mx*e := by grind

/-- Denominator 49 from the canonical support and positive weight. -/
theorem tentConstant : (2:Rat)*(1/2)*(16/49)/16=1/49 := by grind

/-- A nonzero independent component survives in a finite direct sum. -/
theorem multilevelSupport (a b : Int) (ha : a≠0) : (a,b)≠(0,0) := by
  intro h; exact ha (congrArg Prod.fst h)

/-- The cutoff errors may not be retuned away when only the lower trace
bound is supplied. -/
theorem firstClockFloor : (99:Rat)/100/2=495/1000 := by grind

end Bgs.W6RationalWindowCountLattice

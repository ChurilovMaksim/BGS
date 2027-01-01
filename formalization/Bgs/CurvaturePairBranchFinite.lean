import Std
/-! Order, filtering and occupied-posterior kernels; no claim to full formalization
of the microlocal or native BGS inputs. -/
namespace Bgs.CurvaturePairBranchFinite

/-- The order graph is single valued in its sum coordinate. -/
theorem sumStrict (u v fu fv : Rat) (h : u<v) (hf : fu≤fv) : u+fu < v+fv := by grind

/-- Interpolation data for the sum-coordinate decoder have slope in [0,1]. -/
theorem mintySlope (u v fu fv : Rat) (h : u≤v) (hf : fu≤fv) :
 0≤fv-fu ∧ fv-fu≤(v+fv)-(u+fu) := by grind

/-- Below a quiet upper threshold on each of two charges, a small total charge
forces the complementary total reading below the associated sum threshold. -/
theorem quietBelow (a b c d s t w : Rat) (h1 : a<s-w) (h2 : b<t)
 (hz : -w<a+b+c+d) : -c-d<s+t := by grind

theorem quietAbove (a b c d s t w : Rat) (h1 : s+w<a) (h2 : t≤b)
 (hz : a+b+c+d<w) : s+t≤-c-d := by grind

/-- Both genuine pair sums in a common compactly marked posterior share a width-2w band. -/
theorem occupiedWidth (y z mark w : Rat) (h1 : mark-w≤y) (h2 : z≤mark+w) : z-y≤2*w := by grind

/-- Large component displacement in that band forces the other displacement to oppose it. -/
theorem compensatingUp (u v u' v' w : Rat) (h : u'+v'-(u+v)≤2*w)
 (hg : 2*w<v'-v) : u'<u := by grind

theorem compensatingDown (u v u' v' w : Rat) (h : u+v-(u'+v')≤2*w)
 (hg : 2*w<v-v') : u<u' := by grind

/-- A two-atom posterior, drawn twice independently, has exactly twice its variance. -/
theorem posteriorTwoAtom (p a b : Rat) :
  2*(p*a^2+(1-p)*b^2-(p*a+(1-p)*b)^2) =
  p*(1-p)*(a-b)^2+(1-p)*p*(b-a)^2 := by grind

/-- The conditional-channel alternative, not a simultaneous two-channel lower bound. -/
theorem branchAlternative (v s target : Rat) (h : target ≤ v+2*s) :
 target/3≤v ∨ target/3≤s := by grind

/-- Finite consequence of a bounded posterior gap and the first moment of its square. -/
theorem positiveTailBudget (mean cap tau prob : Rat) (ht : tau≤mean/2)
 (h : mean≤tau+cap*prob) : mean/2≤cap*prob := by grind

/-- The finite Hellinger-transfer triangle after squaring. -/
theorem squareTwo (a b : Rat) : (a+b)^2 ≤ 2*(a^2+b^2) := by
 by_cases h : 0≤a-b
 · have hp := Rat.mul_nonneg h h
   grind
 · have h' : 0≤b-a := by grind
   have hp := Rat.mul_nonneg h' h'
   grind

/-- The exact cubic integration formula for the square of a linear interpolant.
The normalized midpoint Simpson expression equals the endpoint formula. -/
theorem affineSquareIntegral (a b : Rat) :
 (a^2+4*((a+b)/2)^2+b^2)/6=(a^2+a*b+b^2)/3 := by grind

/-- Binary mismatch event inclusion in the four high/low bits. -/
theorem mismatchUnion (i j k edge ward : Bool)
 (h : i=j → edge=false → ward=false → i=k) (hbad : i≠k) :
 (i≠j) ∨ edge=true ∨ ward=true := by
 cases i <;> cases j <;> cases k <;> cases edge <;> cases ward <;> simp_all

#print axioms sumStrict
#print axioms mintySlope
#print axioms quietBelow
#print axioms quietAbove
#print axioms occupiedWidth
#print axioms compensatingUp
#print axioms compensatingDown
#print axioms posteriorTwoAtom
#print axioms branchAlternative
#print axioms positiveTailBudget
#print axioms squareTwo
#print axioms affineSquareIntegral
#print axioms mismatchUnion
end Bgs.CurvaturePairBranchFinite

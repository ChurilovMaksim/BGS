import Lean

/-! Exact finite cubic Schur frontier, nonnegative rank factors for the
countermodel slices, and nonnegative reconstruction on all three extremal rays.
Analytic point processes and moment convergence are not asserted in Lean. -/
namespace Bgs.NativeHigherDefectCubicSchurFinite

def schur (x y z : Rat) : Rat :=
  x*(x-y)*(x-z)+y*(y-x)*(y-z)+z*(z-x)*(z-y)
def ones (x y z : Rat) : Rat :=
  x*x*y+x*x*z+y*y*x+y*y*z+z*z*x+z*z*y
theorem sq_nonneg (x : Rat) : 0≤x*x := by
  by_cases hx : 0≤x
  · exact Rat.mul_nonneg hx hx
  · have hn : 0≤ -x := by grind
    have h := Rat.mul_nonneg hn hn
    grind

theorem ordered_cubic_identity (x y z : Rat) :
    schur x y z=(x-y)*(x-y)*(x+y-z)+z*(x-z)*(y-z) := by
  unfold schur;grind

theorem ordered_cubic_schur (x y z : Rat) (hxy : y≤x) (hyz : z≤y)
    (hz : 0≤z) : 0≤schur x y z := by
  have v:=Rat.mul_nonneg (sq_nonneg (x-y)) (show 0≤x+y-z by grind)
  have w:=Rat.mul_nonneg hz
      (Rat.mul_nonneg (show 0≤x-z by grind) (show 0≤y-z by grind))
  have ee:=ordered_cubic_identity x y z;grind

/-- Symmetry plus the sorted square certificate gives the full nonnegative-
orthant result, not a check restricted to a collection of finite vectors. -/
theorem full_cubic_schur (x y z : Rat) (hx : 0≤x) (hy : 0≤y)
    (hz : 0≤z) : 0≤schur x y z := by
  have b1 : schur x y z=schur x z y := by unfold schur;grind
  have b2 : schur x y z=schur y x z := by unfold schur;grind
  have b3 : schur x y z=schur y z x := by unfold schur;grind
  have b4 : schur x y z=schur z y x := by unfold schur;grind
  have b5 : schur x y z=schur z x y := by unfold schur;grind
  by_cases yx : y≤x
  · by_cases zy : z≤y
    · exact ordered_cubic_schur x y z yx zy hz
    · by_cases zx : z≤x
      · have v:=ordered_cubic_schur x z y zx (show y≤z by grind) hy;grind
      · have v:=ordered_cubic_schur z x y (show x≤z by grind) yx hy;grind
  · by_cases zx : z≤x
    · have v:=ordered_cubic_schur y x z (show x≤y by grind) zx hz;grind
    · by_cases zy : z≤y
      · have v:=ordered_cubic_schur y z x zy (show x≤z by grind) hx;grind
      · have v:=ordered_cubic_schur z y x (show y≤z by grind) (show x≤y by grind) hx;grind

theorem positive_mixed_balance (x y z : Rat) (hx : 0≤x) (hy : 0≤y)
    (hz : 0≤z) : 6*x*y*z≤ones x y z := by
  have h1:=Rat.mul_nonneg hx (sq_nonneg (y-z))
  have h2:=Rat.mul_nonneg hy (sq_nonneg (z-x))
  have h3:=Rat.mul_nonneg hz (sq_nonneg (x-y))
  unfold ones;grind

theorem schur_dual (x y z : Rat) :
    schur x y z=x*x*x+y*y*y+z*z*z-ones x y z+3*x*y*z := by
  unfold schur ones;grind

theorem simplicial_coefficients (A B C : Rat) (hc : 0≤C)
    (hbc : C≤B) (hs : 2*B≤A+C) :
    0≤A-2*B+C ∧ 0≤B-C ∧ 0≤C ∧
    (A-2*B+C)+2*(B-C)+C=A ∧ (B-C)+C=B := by grind

theorem simplex_necessity (a b c : Rat) (ha : 0≤a) (hb : 0≤b)
    (hc : 0≤c) : 0≤c ∧ c≤b+c ∧ 2*(b+c)≤(a+2*b+c)+c := by grind

/-- A nonnegative rank-one decomposition of the slice, with positive
weights 1, 1/3 and 1/15 and rational nonnegative factor vectors. -/
theorem positive_slice_factorization (x y z : Rat) :
    (x+y+z/2)*(x+y+z/2)+(x+3*z/2)*(x+3*z/2)/3+x*x/15 =
    (7/5)*x*x+y*y+z*z+2*x*y+2*x*z+y*z := by grind

theorem strict_cubic_counterexample : (7/5:Rat)-2*1+(1/2:Rat)= -1/10 := by grind

theorem single_origin_zero_sum (h n l : Int) (q : h+n+l=0) :
    l= -h-n := by omega

theorem lower_mixed_exponent (k l : Nat) (hk : l<k) :
    1≤k-l ∧ l≤k-1 := by omega

end Bgs.NativeHigherDefectCubicSchurFinite
#print axioms Bgs.NativeHigherDefectCubicSchurFinite.sq_nonneg
#print axioms Bgs.NativeHigherDefectCubicSchurFinite.ordered_cubic_identity
#print axioms Bgs.NativeHigherDefectCubicSchurFinite.ordered_cubic_schur
#print axioms Bgs.NativeHigherDefectCubicSchurFinite.full_cubic_schur
#print axioms Bgs.NativeHigherDefectCubicSchurFinite.positive_mixed_balance
#print axioms Bgs.NativeHigherDefectCubicSchurFinite.schur_dual
#print axioms Bgs.NativeHigherDefectCubicSchurFinite.simplicial_coefficients
#print axioms Bgs.NativeHigherDefectCubicSchurFinite.simplex_necessity
#print axioms Bgs.NativeHigherDefectCubicSchurFinite.positive_slice_factorization
#print axioms Bgs.NativeHigherDefectCubicSchurFinite.strict_cubic_counterexample
#print axioms Bgs.NativeHigherDefectCubicSchurFinite.single_origin_zero_sum
#print axioms Bgs.NativeHigherDefectCubicSchurFinite.lower_mixed_exponent

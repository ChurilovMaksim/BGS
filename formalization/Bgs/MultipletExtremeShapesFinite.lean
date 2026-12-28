import Std
/-! Exact finite exponent, overlap and circular-matching kernels.
    The asymptotic Poisson theorem and the physical comparison are not encoded here. -/
namespace Bgs.MultipletExtremeShapesFinite

theorem internalShapeHomogeneity (k : Int) :
    k*(k-1)+(k-1)=k^2-1 := by grind

theorem unionComplementHomogeneity (q k : Int) :
    q*(q-1)-k*(k-1)+(q-k)=q^2-k^2 := by grind

theorem fullUnionHomogeneity (q k : Int) :
    (k^2-1)+(q^2-k^2)=q^2-1 := by grind

theorem nestedExponentStrict (k q : Nat) (h : k<q) :
    k*k<q*q := by
  have t : k+1≤q := h
  have p:=Nat.mul_le_mul t t
  have d : (k+1)*(k+1)=k*k+2*k+1 := by grind
  omega

theorem crossScalePowerIdentity (q h k : Int) :
    q^2*(h^2-1)-k^2*(h^2-1)-(q^2-k^2)*h^2 = -(q^2-k^2) := by grind

theorem normalizedPairTurns (n : Int) :
    4*n^2*(n^2-1)=4*n^4-4*n^2 := by grind

theorem dividedDifferencePowerTwo (x y : Int) :
    x^2-y^2=(x-y)*(x+y) := by grind

theorem dividedDifferencePowerThree (x y : Int) :
    x^3-y^3=(x-y)*(x^2+x*y+y^2) := by grind

theorem vandermondeTripleTranslation (a b c t : Int) :
    ((b+t)-(a+t))*((c+t)-(a+t))*((c+t)-(b+t))=(b-a)*(c-a)*(c-b) := by grind

theorem singleAngleCostTwo (a b u v e : Int)
    (hu : -e≤u) (hu' : u≤e) (hv : -e≤v) (hv' : v≤e) :
    -2*e≤((b+v)-(a+u))-(b-a) ∧ ((b+v)-(a+u))-(b-a)≤2*e := by omega

theorem orderingAcrossMatch (a b u v e : Int)
    (h : a+2*e<b) (hu : u≤e) (hv : -e≤v) : a+u<b+v := by omega

theorem seamCircularLift (a b e t : Int) :
    ((b+t+e)-(a+t))-(b+e-a)=0 := by omega

theorem twoHeadBonferroni (u v : Int) :
    (1-u)*(1-v)=1-(u+v)+u*v := by grind

theorem towerFourthPower (n : Nat) : (41*n)^4=2825761*n^4 := by grind

theorem towerFourthSumStep (s n : Nat) (h : 2825760*s≤2825761*n^4) :
    2825760*(s+(41*n)^4)≤2825761*(41*n)^4 := by
  rw [towerFourthPower]
  omega

end Bgs.MultipletExtremeShapesFinite

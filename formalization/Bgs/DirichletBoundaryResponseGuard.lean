import Lean

/- Arithmetic only. No semiclassical or measure-limit proof is formalized here. -/
namespace BGS.DirichletBoundaryResponse

theorem noObliqueProjection (a k u d l : Int) (hl : -1 ≤ l) (hu : l ≤ 1)
    (h : -4*u*k+(2*d+1)*l=4*a) : l=0 := by
  have c : l = -1 ∨ l = 0 ∨ l = 1 := by omega
  rcases c with h₁ | h₁ | h₁
  · subst l
    have : (-4: Int)*(u*k)-(2*d+1)=4*a := by simpa [Int.mul_assoc, Int.sub_eq_add_neg] using h
    omega
  · exact h₁
  · subst l
    have : (-4: Int)*(u*k)+(2*d+1)=4*a := by simpa [Int.mul_assoc, Int.sub_eq_add_neg] using h
    omega

theorem residualLocation (a k v u d : Int) (ha : a = -(k*u)) (hd : d=3*u-v) :
    3*a+d*k= -k*v := by grind

theorem inverseFrequencyStep (k l K L : Int) (hK : K = 3*k-2*l) (hL : L = -4*k+3*l) :
    -4*K+3*L=(-24)*k+17*l := by omega

theorem closurePellIndivisibility (x y m : Int) (h : 5*x<y) (hx : 0<x)
    (hm : 1≤m ∧ m≤5) : m*x<y := by
    have h' : (5-m)*x ≥ 0 := Int.mul_nonneg (by omega) (by omega)
    grind

def u : Nat → Int | 0 => 0 | 1 => 1 | j+2 => 6*u (j+1)-u j
example : (u 1,u 2,u 3,u 4,u 5,u 6)=(1,6,35,204,1189,6930) := by decide
example : (7*u 3, -(7: Int)*u 2, 10^2+1)=(245,-42,101) := by decide
#print axioms noObliqueProjection
#print axioms residualLocation
#print axioms inverseFrequencyStep
#print axioms closurePellIndivisibility
end BGS.DirichletBoundaryResponse

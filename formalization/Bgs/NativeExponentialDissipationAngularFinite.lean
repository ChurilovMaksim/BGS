import Std
/- Finite algebraic guards only; no exponential asymptotic is claimed formalized. -/
namespace BGS.NativeExponentialDissipationAngularFinite
theorem convexPair (a b : Int) : (a+b)^2 + (a-b)^2 = 2*(a^2+b^2) := by grind
theorem radialConjugateGeometry (a b : Int) : (a-b)*(a+b)=a^2-b^2 := by grind
theorem hyperbolicShift (a b : Int) : (a+b)^2-(a-b)^2=4*a*b := by grind
theorem firstLastCount (i j k : Nat) (h : i≤j) (g : j≤k):
  j-i+(k-j)=k-i := by omega
theorem twoInsertions (a b c : Int) : (a*b)*c=a*(b*c) := by grind
theorem centeredEvenPower (x : Int) : (-x)^4=x^4 := by grind
theorem occupationEndpoints (f g h : Int) : (1+f)*(1+g)*(1+h) -
  (1+f+g+h+f*g+g*h)=f*h*(1+g) := by grind
theorem catWeylCoordinate : 3*3-2*4=1 := by decide
theorem smoothBoundaryUnion (l r : Nat) : l+r=r+l := Nat.add_comm _ _
theorem severeTailUnits : (4:Nat)+1≤8 ∧ 4+2≤8 := by decide
theorem factorialGuard : (6:Nat)*5*4*3*2=720 := by decide
end BGS.NativeExponentialDissipationAngularFinite

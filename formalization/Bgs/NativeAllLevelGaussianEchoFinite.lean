import Std
/- Finite arithmetic kernels for the simultaneous orbit/section sampling,
   signed thermal trace and invariant Bell exception. No limiting or analytic
   theorem is claimed to be formally checked here. -/
namespace BGS.NativeAllLevelGaussianEchoFinite
/-- The h shift orbits each have L=hab positions. -/
theorem orbitDimension (h a b : Nat) :
    h * (h * a * b) = (h * a) * (h * b) := by
  ac_rfl
/-- The integer flux numerator and orbit period represent the actual
    reciprocal-level difference, after clearing denominators. -/
theorem signedFlux (h a b : Int) :
    (h*b - h*a) * (h*a*b) = (b-a) * ((h*a)*(h*b)) := by
  grind
/-- Physical doubled Weyl exponent, in lifts (s+t,t), equals the orbit
    formula as an exact cleared integer identity, not only modulo one. -/
theorem doubledPhysicalPhase (a b s t l u : Int) :
    u*((2*(s+t)+l)*a - (2*t+l)*b) =
      u*(2*a*s-2*(b-a)*t-(b-a)*l) := by grind
/-- Twisted section argument evaluated at q=(s+t)/(hb) and d=s+ha*l.
    The denominator on the left has been cleared. -/
theorem sectionLift (a b h s t l : Int) :
    b*(s+h*a*l)-(b-a)*(s+t) =
      a*s-(b-a)*t+(h*a*b)*l := by grind
/-- A residue shift l→l+κz preserves its actual source section label
    modulo K=hκ, even when h and κ have a common factor. -/
theorem sectionResidueShift (h a k s l z : Int) :
    s+h*a*(l+k*z) = s+h*a*l+(h*k)*(a*z) := by grind
/-- The two independent periodized lifts reconstitute the actual
    centered midpoint Gaussian and its shift. -/
theorem gaussianPairCoordinates (x y : Int) :
    (x+y)*(x+y)+(x-y)*(x-y)=2*(x*x+y*y) := by grind
/-- Denominator-cleared companion of the subcritical thermal negative mass:
    r=(t-s)/(s+t), θ=t/s for 0<t<s. -/
theorem signedThermalDenominator (s t : Int) :
    (s+t)*(s+t)-(s-t)*(s-t)=4*s*t := by grind
/-- The root-of-unity marginal projection retains exactly full-period
    coordinates given b-divisibility of the partial-trace q index. -/
theorem exactMarginalFullPeriod (h a b x y : Int) :
    (h*a)*(b*x)=(h*a*b)*x ∧ (h*b)*(a*y)=(h*a*b)*y := by
  constructor <;> ac_rfl
/-- Both original levels may be odd without h and κ being relatively prime.
    This finite orbit has h=3, a=1, b=7, κ=6 and L=21. -/
theorem nonprimitiveFluxFixture :
    Nat.gcd 3 6=3 ∧ Nat.gcd 21 3=3 ∧ Nat.lcm 21 3=21 ∧ 3*21=21*3 := by decide
/-- A critical rank of K counts κ columns in each of h orbits. -/
theorem criticalColumnCount (h a k : Nat) :
    h*(a+k)=h*a+h*k := by exact Nat.mul_add h a k
/-- Subtracting the singleton invariant contribution BEFORE averaging a
    finite window recovers exactly the other eigenmode weights. -/
theorem subtractBell (mass : Int) (xs : List Int) :
    (mass :: xs).sum-mass=xs.sum := by simp only [List.sum_cons]; omega
end BGS.NativeAllLevelGaussianEchoFinite

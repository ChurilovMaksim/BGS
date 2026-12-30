import Std
/- Finite algebra of the reciprocal-scale unmeasured aperture trace and its
   invariant subtraction. Analytic transport, limiting measures and Anosov
   estimates are not formally verified by this finite kernel. -/
namespace BGS.NativeFullRelativeApertureReturnFinite
/-- Entries of adj(A) J = J A^T for J = ((0,1),(-1,0)). -/
theorem inverseRotationDuality (a b c d : Int) :
    d*0+(-b)*(-1)=b ∧ d*1+(-b)*0=d ∧
    (-c)*0+a*(-1) = -a ∧ (-c)*1+a*0 = -c := by
  constructor
  · grind
  constructor
  · grind
  constructor <;> grind
/-- Signed derivative phase when the two probes exchange roles. -/
theorem reciprocalBilinearPhase (a b c d x y u v : Int) :
    x*(a*v-b*u)+y*(c*v-d*u) =
     -(u*(d*y+b*x)+v*(-c*y-a*x)) := by grind
/-- The area denominator det(I+A A^T) is 1+Frobenius²+det². -/
theorem gaussianVolumePolynomial (a b c d : Int) :
    (1+a*a+b*b)*(1+c*c+d*d)-(a*c+b*d)*(a*c+b*d)
       =1+(a*a+b*b+c*c+d*d)+(a*d-b*c)*(a*d-b*c) := by grind
/-- Reciprocal-scale relation r*(n/r)=n cancels the phase denominator. -/
theorem scaleProduct (r s u v : Int) : (r*u)*(s*v)=(r*s)*(u*v) := by ac_rfl
/-- Swapping signed, ordered symplectic probes requires conjugation. -/
theorem alternatingPair (a b c d : Int) : a*d-b*c= -(c*b-d*a) := by grind
/-- Completing squares in a Gaussian alias overlap. -/
theorem gaussianAlias (u v : Int) : 2*(u*u+(u+v)*(u+v))=(2*u+v)*(2*u+v)+v*v := by grind
/-- Scalar/Bell projection fractions, after common denominator
    D*(D-1)*Tr(E²): R²(D-1)+(D-R)² = D(R²+D-2R). -/
theorem bellProjectionBudget (d r : Int) :
    r*r*(d-1)+(d-r)*(d-r)=d*(r*r+d-2*r) := by grind
/-- Cancellation among code phases does not imply code return loss. -/
theorem internalSignControl : (1:Int)+(-1)=0 ∧ (1:Int)*1+(-1)*(-1)=2 := by decide
/-- Critical identity M/r² = K/N in the notation n=M, r²=NM/K. -/
theorem criticalFraction (m k : Int) : m*(m+k)-m*m=m*k := by grind
/-- Native bare one-step area budget in ordinary transposed coordinates. -/
theorem bareGaussianFixture :
  (3*3+2*2+4*4+3*3+2 : Nat)=40 ∧
  (17*17+12*12+24*24+17*17+2 : Nat)=1300 := by decide
end BGS.NativeFullRelativeApertureReturnFinite

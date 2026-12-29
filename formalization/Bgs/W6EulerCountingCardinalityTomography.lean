import Lean

/-! Finite real-algebraic identities for signed cardinality tomography. These
are finite kernels, not the analytic W6 bound, Fourier convergence or a BGS law. -/
namespace Bgs.W6EulerCountingCardinalityTomography

/-- Two-cell normalized real Fourier coefficients of a signal. -/
def f0 (a b : Rat) := (a+b)/2
def f1 (a b : Rat) := (a-b)/2

theorem finiteCountingParseval (a b c d : Rat) :
    f0 a b*f0 c d+f1 a b*f1 c d=(a*c+b*d)/2 := by
  simp only [f0,f1];grind

theorem completeCountingChannel (a b : Rat) :
    f0 a b+f1 a b=a ∧ f0 a b-f1 a b=b := by
  simp only [f0,f1];grind

theorem disjointShellOrthogonality (a b : Rat) :
    f0 a 0*f0 0 b+f1 a 0*f1 0 b=0 := by
  simp only [f0,f1];grind

/-- Conjugate first modes cancel in the unsigned Gram before any origin average. -/
theorem signedCharacterGram (c s a b : Rat) (h : c^2+s^2=1) :
    (c*a)*(c*b)+(s*a)*(s*b)=a*b := by grind

/-- The non-diagonal endpoint Gram required by adjacent actual mask intervals. -/
theorem adjacentJumpGram (a b : Rat) :
    (a^2+(a-b)^2+b^2)/4=(a^2-a*b+b^2)/2 := by grind

theorem adjacentGramLower (a b : Rat) :
    a*a+b*b≤a*a+(a-b)*(a-b)+b*b := by
  have h : 0≤(a-b)*(a-b) := by
    rcases (Rat.le_total (a:=0) (b:=a-b)) with h | h
    · exact Rat.mul_nonneg h h
    · have h' : 0≤b-a := by grind
      have hh := Rat.mul_nonneg h' h'
      grind
  grind

/-- The square-root coordinate, not the linear density, rationalizes around the
actual angular frequency, including the factor of two. -/
theorem squareRootCoordinate (u r j s : Rat) (h : 2*u*u=j) (hh : r*r=s) :
    2*(u-r)*(u+r)=j-2*s := by grind

theorem upperShellBeginsAtQuarter (a : Rat) :
    ((1/2 : Rat)^2)*a=a/4 := by grind

/-- Upper bound on an unconditioned fixed channel from one *signed* void
subsector plus a bounded complementary kernel; this is not an absolute sum. -/
theorem upperShellFixedChannelBound (p c area : Rat) (hc : 0≤c)
    (h : p≤area) :
    -(1-p)*c+p/2≤ -(1-area)*c+area/2 := by
  have hh := Rat.mul_le_mul_of_nonneg_right h hc
  grind

theorem strictNegativeCriterion (area c : Rat) (h : area*(1+2*c)<2*c) :
    -(1-area)*c+area/2<0 := by grind

/-- In the quarter-length example, after positive multiplication by pi,
the bound -3/(4*pi)+1/8 is strictly negative already when pi<4. -/
theorem quarterLengthNegative (piUpper : Rat) (h : piUpper<4) :
    -(3/4 : Rat)+piUpper/8<0 := by grind

theorem complementarySignedShore (upper total c : Rat) (h : upper= -c) (ht : total=0) :
    total-upper=c := by grind

/-- Finite symmetric cosine counting: a nonzero frequency has two partners. -/
theorem cosineEvenExtension (x y : Rat) :
    2*((x+y)/2)=x+y := by grind

end Bgs.W6EulerCountingCardinalityTomography

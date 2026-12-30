import Lean
/-! Finite algebra for the heated projected p-frame matched extension.
The Hall norm/rim-hook estimates, heat commutator operator norm and actual
W6 marker/primitive asymptotics are analytic and not claimed formalized. -/
namespace Bgs.HeatedPFrameMatchedFinite

/-- Single box Casimir increment. -/
theorem boxCasimir (j i N : Rat) :
  j*(j+N+1-2*i)-(j-1)*(j-1+N+1-2*i)=N+2*(j-i) := by grind

/-- Centered alternant square difference is the row Casimir. -/
theorem centeredAlternantCasimir (r i N : Rat) :
  (r+(N+1)/2-i)*(r+(N+1)/2-i)-((N+1)/2-i)*((N+1)/2-i)=r*(r+N+1-2*i) := by grind

/-- One-source hook quotient numerator identity; denominator clearing. -/
theorem hookQuotient (A C u v : Rat) :
  (1-C*u)*(1+A*v)-(1-A*u)*(1+C*v)=(A-C)*(u+v) := by grind

/-- Two-factor telescoping used in the full hook source bound. -/
theorem hookTelescope (a b : Rat) : a*b-1=(a-1)+a*(b-1) := by grind

/-- Real part of polarization after complex coefficient square norms. -/
theorem realPolarization (a b c d : Rat) :
  ((a+c)*(a+c)+(b+d)*(b+d))-((a-c)*(a-c)+(b-d)*(b-d))=4*(a*c+b*d) := by grind

/-- Imaginary part, using the multiplication of the second vector by i. -/
theorem imaginaryPolarization (a b c d : Rat) :
  ((a-d)*(a-d)+(b+c)*(b+c))-((a+d)*(a+d)+(b-c)*(b-c))=4*(b*c-a*d) := by grind

#print axioms boxCasimir
#print axioms centeredAlternantCasimir
#print axioms hookQuotient
#print axioms hookTelescope
#print axioms realPolarization
#print axioms imaginaryPolarization
end Bgs.HeatedPFrameMatchedFinite

import Std
/- Finite arithmetic controls for the true signed center/oscillator sampler.
   Analytic sampling estimates, Duhamel and the large-dimension theorem are
   mathematical proofs in the source, not claimed mechanically formalized. -/
namespace BGS.NativeCriticalCodeOperatorEscapeFinite
/-- The polarized finite/real split after clearing all rational denominators. -/
theorem signedPolarization (m k j d i b : Int) :
    m*k*j*i-(m+k)*k*(j-d)*(i-b) =
    (m+k)*m*d*b-((m+k)*d-k*j)*((m+k)*b-k*i) := by grind
/-- Changing the physical lift by one level translates the real argument,
    while the K-coefficient's residue increases by M. -/
theorem dualLift (m k j d p : Int) :
    (m+k)*(d+p*m)-k*j = (m+k)*d-k*j+p*m*(m+k) := by grind
/-- The left ordinary Weyl half phase in signed coordinates. -/
theorem positiveHalfPhase (m k j d l : Int) :
    k*(2*j+l)=(m+k)*(2*d+l)-2*((m+k)*d-k*j)-m*l := by grind
/-- The minus-level ordinary half phase has the opposite physical shift. -/
theorem negativeHalfPhase (m k j d l : Int) :
    k*(2*(j-d)-l)=m*(2*d+l)-2*((m+k)*d-k*j)-(m+k)*l := by grind
/-- Exact Nv_1=Mv_2 cancellation squared, apart from a positive denominator. -/
theorem balancingSquares (m k : Int) :
    (m+k)*(m*k)*m = m*m*((m+k)*k) := by grind
/-- N t_1(t_2-t_1)=1 and N t_1²-M t_2²=-1 with
    t_1*t_2=1/K; after clearing denominators both reduce to this identity. -/
theorem oneCurvature (m k : Int) : (m+k)-m=k ∧ m-(m+k) = -k := by grind
/-- Opposite-half-phase controls cannot be removed even when K is even. -/
theorem signedWitness : ((5:Int)-1)^2 * 5 ≠ (5+1)^2 * 5 := by decide
/-- The Gaussian determinant in dimension two. -/
theorem gaussianVolume (a b c d : Int) :
    (1+a*a+c*c)*(1+b*b+d*d)-(a*b+c*d)^2 =
       1+a*a+b*b+c*c+d*d+(a*d-b*c)^2 := by grind
/-- One step has determinant one and the one-step overlap's denominator is 40. -/
theorem bareLabels : (3*3-2*4 : Int)=1 ∧ (2+3^2+2^2+4^2+3^2 : Nat)=40 := by decide
/-- Elementary brackets for sqrt(2), then 5.82 < 3+2sqrt(2) < 5.84. -/
theorem lambdaBracket : (141^2 : Nat)<2*100^2 ∧ (2*100^2 : Nat)<142^2 ∧
    300+2*141=582 ∧ 300+2*142=584 := by decide
/-- |b_39|² <= 2/(5.82)^39 < (175/10^17)^2: exact integer computation. -/
theorem bareClock39 :
    (2*10^34*100^39 : Nat) < 175^2*582^39 := by native_decide
/-- 5000*10^-80*(5.84)^78 < 4e-17: exact integer computation. -/
theorem curvatureClock39 :
    (5000*584^78*10^17 : Nat) < 4*10^80*100^78 := by native_decide
/-- Combined looser rational check 1.75e-15 + 0.04e-15 < 2e-15. -/
theorem combinedClock39 : (175+4 : Nat)<200 := by decide
end BGS.NativeCriticalCodeOperatorEscapeFinite

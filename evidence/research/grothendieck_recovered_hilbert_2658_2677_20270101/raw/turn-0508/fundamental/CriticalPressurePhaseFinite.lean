import Lean

/-! Exact finite arithmetic of the critical hidden-phase likelihood: the reciprocal Bayes
update, planted shift subtraction, the sinusoidal smoothing remainder, and the all-order
cap slack. The stochastic and asymptotic statements are proved in the mathematical file. -/
namespace Bgs.CriticalPressurePhaseFinite

theorem inverseBayesBinary (u v p : Rat) (hu : u ≠ 0) (hv : v ≠ 0)
    (h : p*u+(1-p)*v ≠ 0) :
    (p*u/(p*u+(1-p)*v))/u+((1-p)*v/(p*u+(1-p)*v))/v = 1/(p*u+(1-p)*v) := by
  grind

theorem centeredScaleSquare (b s : Rat) : (s-b*s)^2=(1-b)^2*s^2 := by grind

theorem realPairRotation (x y u v : Rat) (h : u^2+v^2=1) :
    (x*u-y*v)^2+(x*v+y*u)^2=x^2+y^2 := by grind

theorem likelihoodHalfTest (m : Rat) (h : m ≠ -1) :
    m/(1+m)+1/(1+m)=1 := by grind

theorem capSlack (amplitude b error : Rat) (hcap : error ≤ (1-b)*amplitude) :
    b*amplitude+error ≤ amplitude := by grind

theorem gaussianRemainderVariance (s z : Rat) : (s*z-z)^2=(1-s)^2*z^2 := by grind

theorem endpointEntropyCancellation (h logN d : Rat) :
    -logN-h+2*(h-d) = h-logN-2*d := by grind

theorem midBinNumerator (k : Int) : (2*(k+1)-1)-(2*k-1)=2 := by grind

theorem plantedPhaseConjugacy (x y u v : Rat) :
    (x*u-y*v)*u+(x*v+y*u)*v=x*(u^2+v^2) := by grind

#print axioms inverseBayesBinary
#print axioms centeredScaleSquare
#print axioms realPairRotation
#print axioms likelihoodHalfTest
#print axioms capSlack
#print axioms gaussianRemainderVariance
#print axioms endpointEntropyCancellation
#print axioms midBinNumerator
#print axioms plantedPhaseConjugacy
end Bgs.CriticalPressurePhaseFinite

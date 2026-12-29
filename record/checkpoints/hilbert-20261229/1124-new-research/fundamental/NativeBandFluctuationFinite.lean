import Lean

/-! Finite algebra of the Dirichlet variance contraction, the orthogonal
    exponential Laguerre pair and noncentral Gaussian fourth cumulant.
    No formalization of the probability limit or comparison countermodel. -/
namespace Bgs.NativeBandFluctuationFinite

theorem centeredLinear (n t a mu : Rat) (h : n*(n+1)*mu=a+n*t) :
  n*(t-(n+1)*mu) = -a := by grind

theorem exponentialOrthogonal (x : Rat) :
  x^2-1=2*x+(x^2-2*x-1) := by grind

theorem expPairScalarMoments :
 (2:Rat)-2*1-0=0 ∧ ((9:Rat)-4*2+2*1+1)/4=1 := by grind

theorem twoDimDirichlet :
 (4*2*(1/3:Rat)^2+2*(2*(2/3:Rat)^2))/(2*3*4*5)=1/45 ∧
 (7/15:Rat)-(2/3)^2=1/45 := by grind

theorem gaussQuadraticKappa (a t : Rat) :
 3*a^4+60*a^2*t^2+60*t^4-3*(a^2+2*t^2)^2=48*(t^4+t^2*a^2) := by grind

theorem twoHeavySpectralPowers (a b : Rat) :
  (a*a+b*b)^2-(a^4+b^4)=2*(a*b)^2 := by grind

/-- Constant off-diagonal m-point cluster: the squared constant-vector
    Rayleigh value is the fraction (m−1)/m of its squared Frobenius norm. -/
theorem constantClusterRayleigh (m c : Rat) :
  m*(c*(m-1))^2 = (m-1)*(c^2*m*(m-1)) := by grind

end Bgs.NativeBandFluctuationFinite

import Std.Tactic

/-! Independent exact gate for the finite weighted-discriminant packet,
n=34..41. Finite statements and algebraic kernels only. In particular these
are not formalizations of the analytic Schur budget or a Haar measure law. -/
namespace Bgs.WeightedDiscriminantArcFinite

set_option maxHeartbeats 0
set_option maxRecDepth 10000
set_option exponentiation.threshold 10000

def L : Nat := 10^42
def p : Nat := 41
def mix (n : Nat) : Bool :=
  -- Compare the fourth-power energy to (5 * 10^-5)^4.
  decide ((10*p^n+p*(1+16*n)*L)*(10^5)^4 < 5*L^2*5^4)
def mixF8 (n : Nat) : Bool :=
  decide ((2*p^n+148*n*L)*(10^6)^4 < L^2*41^4)
def exceptional (n : Nat) : Bool := decide (4*p^22*10^6 < p^n)
def strength (n : Nat) : Bool := decide (p^n*10^12 ≤ 10^80)
def upperNum (n : Nat) : Nat := 2223*10^160+16800*L*(p^n)^2
def upperDen : Nat := 1000*10^160
def late (n : Nat) : Bool :=
  let N := p^n
  -- c=1600·10^160/N^3; exact near-mode upper <10^-4; final
  -- prefactor <10^337 and corresponding log10 error < -531.
  mix n && mixF8 n && exceptional n && strength n &&
  decide (1600*10^160*1000 ≤ 46*N^3) &&
  decide (10000*1600*10^160*(upperNum n)^2 < N^3*upperDen^2) &&
  decide (34*10^8*N^5 < 1600*10^337) &&
  decide (1000*(2000*N-1600) >(337+531)*2303*N)

theorem highPureAndLowEndpoint :
    8^155 > 3^155*(10*p^40) ∧
    1000*(58*L+17*41*5*p^23*157) < L*p^3 ∧
    1000000*(10*p^10) < 197*L ∧
    2223^2*405 > 200002*10000 := by decide

/-- 4-2(1+.838+.002+10^-6)-4*(5·10^-5)>.319. -/
theorem fourLegUniformLower :
    319000+2*(1838000+2000+1)+200 < 4000000 := by decide

/-- F8 uses high guard .000943, not .001, in its looser chart bound.
After clearing common 10^6 * 41^12 this gives > .312. -/
theorem correctedF8Lower :
    (312000+8*943+2*1840000+4*41)*41^12 + 4*1840000 <
      4000000*41^12 := by decide

theorem earlyRow :
    mix 34 = true ∧ mixF8 34 = true ∧ exceptional 34 = true ∧ strength 34 = true ∧
    46*(upperNum 34)^2 < 228*upperDen^2 := by decide

theorem allLate :
    ([35,36,37,38,39,40,41] : List Nat).all late = true := by decide

/-- Product expansion giving the first-order p-adic principal character
parameter after quotienting by the square of the tangent modulus. -/
theorem linearPrincipalKernel (q x y : Int) :
    (1+q*x)*(1+q*y) = 1+q*(x+y)+q^2*x*y := by grind

/-- The signed two-class root factorization for the discriminant in h. -/
theorem differenceOfDiscriminants (g h j d : Int) :
    ((g*h)^2+d)-((g*j)^2+d) = g^2*(h-j)*(h+j) := by grind

#print axioms highPureAndLowEndpoint
#print axioms fourLegUniformLower
#print axioms correctedF8Lower
#print axioms earlyRow
#print axioms allLate
#print axioms linearPrincipalKernel
#print axioms differenceOfDiscriminants
end Bgs.WeightedDiscriminantArcFinite

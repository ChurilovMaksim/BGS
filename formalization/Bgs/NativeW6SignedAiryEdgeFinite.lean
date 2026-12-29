import Lean

/-! Exact finite ingredients of the coalescing-saddle transfer. No formal
Airy asymptotics, native orbit-sum theorem or transcendental zero is claimed. -/
namespace Bgs.NativeW6SignedAiryEdgeFinite

theorem circleDenominator (r c : Rat) :
    (1+r)^2-(1+2*r*c+r^2)=2*r*(1-c) := by grind

def comb : Nat → Nat → Int
 | _,0 => 1
 | 0,_+1 => 0
 | n+1,k+1 => comb n k + comb n (k+1)

def logDer : Nat → Int
 | 0 => 8
 | 1 => 4
 | 3 => -2
 | 5 => 4
 | 7 => -17
 | _ => 0

def conv (n : Nat) : Nat → Int
 | 0 => 0
 | k+1 => conv n k + comb n (k+1)*logDer (n-(k+1))

/-- Differentiate (1+exp s) h=exp s. Values represent 16 h^(j)(0)
for all derivatives through the seventh, the cubic/quintic/septic saddle jet. -/
theorem logisticTaylorThroughSeven (n : Nat) (hn : n≤7) :
    2*logDer n+conv n n=16 := by
  have H : n=0 ∨ n=1 ∨ n=2 ∨ n=3 ∨ n=4 ∨ n=5 ∨ n=6 ∨ n=7 := by omega
  rcases H with h|h|h|h|h|h|h|h <;> subst n <;> decide

/-- Cleared D1=(1/30)∂^5−(1/8)∂^2 using A''=yA. -/
theorem firstAiryCorrection (y A Ap : Rat) :
    4*(4*y*A+y^2*Ap)-15*y*A=y*A+4*y^2*Ap := by grind

/-- Cleared d^4 scalar-jet at a simple Airy zero, denominator 100800. -/
theorem secondAtRoot (a : Rat) :
    2625-760*(10+a^3)+56*(80+20*a^3) = -495+360*a^3 := by grind

/-- After evaluating G/A' at a root and adding bF'/A', the coefficient
of a³ changes by −1/400; equality with denominator 100800. -/
theorem rootCubicIndexShift (a : Rat) :
    (-495+360*a^3)-252*a^3 = -495+108*a^3 := by grind

theorem signSurvivesLeft (a actual error : Rat) (h : error<a)
    (close : a-error≤actual) : 0<actual := by grind

theorem signSurvivesRight (a actual error : Rat) (h : a< -error)
    (close : actual≤a+error) : actual<0 := by grind

/-- A strict positive integer predecessor and a strict next negative identify
the first negative layer; the distinct exact-zero tie is not assigned a sign. -/
theorem firstNegativeRounded (c : Nat → Rat) (n k : Nat)
    (pre : ∀j, j≤n → 0≤c j) (neg : c (n+1)<0)
    (first : c k<0) (minimal : ∀j, c j<0 → k≤j) : k=n+1 := by
  have hi := minimal (n+1) neg
  by_cases hn : k=n+1
  · exact hn
  · have small : k≤n := by omega
    have abs := pre k small
    grind

#print axioms circleDenominator
#print axioms logisticTaylorThroughSeven
#print axioms firstAiryCorrection
#print axioms secondAtRoot
#print axioms rootCubicIndexShift
#print axioms signSurvivesLeft
#print axioms signSurvivesRight
#print axioms firstNegativeRounded
end Bgs.NativeW6SignedAiryEdgeFinite

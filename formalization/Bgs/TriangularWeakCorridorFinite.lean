import Std.Tactic

/-! Exact finite/algebraic kernels for the diffusive-length four-leg proof.
The analytic unitary transfer, Fourier-decay bound and full infinite theorem
are NOT formalized in this file. No theorem assumes the required conclusion. -/
namespace Bgs.TriangularWeakCorridorFinite

set_option maxHeartbeats 0
set_option maxRecDepth 10000

/-- All two-unit coefficients have nonzero discriminant right-hand-side
mod 41. At its square root the derivative 2h cannot vanish. -/
theorem nativeResidueUnitAndSimple :
    (List.range 41).all (fun a =>
      (List.range 41).all (fun b =>
        if a==0 || b==0 then true else decide ((4*a*b)%41 ≠ 0))) = true ∧
    (List.range 41).all (fun h => if h==0 then true else decide ((2*h)%41 ≠ 0)) = true := by decide

/-- At a stationary unit root with B divisible by p, the derivative and Au
are congruent after multiplication by the unit u. -/
theorem derivativeUnitIdentity (a b c u : Int) :
    u*((2*a*u+c)-a*u) = (a*u^2+c*u-b)+b := by grind

/-- All products used in the triangular weights are nonnegative. Given
integer counts <= K, any weighted matched quadruple costs at most K^4. -/
theorem quadrupleMultiplicity (a b c d K : Nat)
    (ha : a ≤ K) (hb : b ≤ K) (hc : c ≤ K) (hd : d ≤ K) :
    (a*b)*(c*d) ≤ (K*K)*(K*K) :=
  Nat.mul_le_mul (Nat.mul_le_mul ha hb) (Nat.mul_le_mul hc hd)

/-- Kernel of the two triangular convolution coordinates: fixing a sum and
the first coordinate leaves at most one second coordinate. -/
theorem fixedSummandInjective (a b c j : Nat) (hab : a+b=j) (hac : a+c=j) :
    b=c := by omega

def squares : Nat → Nat
 | 0 => 0
 | n+1 => squares n+(n+1)^2

/-- Exact running second moment, avoiding a prepackaged Fourier theorem. -/
theorem sixSquares (n : Nat) : 6*squares n=n*(n+1)*(2*n+1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change 6*(squares n+(n+1)^2)=(n+1)*(n+1+1)*(2*(n+1)+1)
    calc
      6*(squares n+(n+1)^2)=6*squares n+6*(n+1)^2 := by grind
      _ = (n+1)*(n+1+1)*(2*(n+1)+1) := by rw [ih]; grind

/-- Closed even and odd triangular-taper numerical budgets: a_j=min(j,J-j).
For even J=2r, the center r occurs once; for odd J=2r+1 it occurs twice.
These are the cleared-denominator constants in the vector Parseval argument. -/
theorem evenTaper (r S : Nat) (h : S+r^2=2*squares r) :
    (2*r)^2*(2*r) ≤ 64*S := by
  have hs : 3*S+3*r^2=6*squares r := by omega
  have hz := sixSquares r
  have ring1 : r*(r+1)*(2*r+1) = 2*r^3+3*r^2+r := by grind
  have hs' : 3*S=2*r^3+r := by omega
  have e : 64*(2*r^3+r) = 3*((2*r)^2*(2*r))+(104*r^3+64*r) := by grind
  have t : 64*(3*S) = 3*(64*S) := by grind
  omega
theorem oddTaper (r : Nat) :
    (2*r+1)^2*(2*r) ≤ 64*(2*squares r) := by
  have hs := sixSquares r
  have g : 64*(r*(r+1)*(2*r+1)) =
      3*((2*r+1)^2*(2*r))+r*(2*r+1)*(52*r+58) := by grind
  have z : 64*(6*squares r) = 3*(64*(2*squares r)) := by grind
  omega

/-- Exact constants: (a) 34/41^3+51/10^8 < .0005, (b) the nominal
mixed-weight floor, and (c) native normalized near-mode upper factor <.05. -/
theorem fixedMargins :
  2000*(34*10^8+51*41^3)<41^3*10^8 ∧
  8*(1000^4)<10^16 ∧
  2223^2 < 5*1000^2 ∧
  4*41^3<10^8 := by decide

/-- A raw dimension-free chart margin once the rank/N error is below 10^-6:
4-8*.0005-2*1.84*(1+10^-6)-4*.001 > .30. -/
theorem chartMargin :
  3000*10^6+8*5*10^6+2*18400*(10^6+1)+4*10*10^6 < 40000*10^6 := by decide

#print axioms nativeResidueUnitAndSimple
#print axioms derivativeUnitIdentity
#print axioms quadrupleMultiplicity
#print axioms fixedSummandInjective
#print axioms sixSquares
#print axioms evenTaper
#print axioms oddTaper
#print axioms fixedMargins
#print axioms chartMargin
end Bgs.TriangularWeakCorridorFinite

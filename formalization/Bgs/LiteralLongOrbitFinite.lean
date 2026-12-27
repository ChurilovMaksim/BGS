import Std.Tactic

/-! Exact finite gates in the all-charge n=34–36 long-orbit Haar-2 certificate.
The assertions below are kernel-checked (no native decision oracle). They
certify the low-conductor rational polynomial enumeration, the split lift
arithmetic and the three large integer margins. They do not purport to
formalize the comparison of operators, the full stationary argument, nor
the physical cover and Schur analytic hypotheses. -/
namespace Bgs.LiteralLongOrbitFinite

set_option maxRecDepth 200000
set_option maxHeartbeats 0
set_option exponentiation.threshold 10000

def p : Nat := 41
def orbitInv : List (Nat × Nat) := [(1,1),(37,10),(16,18),(18,16),(10,37)]
def q : Nat := 41 * 100000
def den : Nat := 40320 * q ^ 8
def cosPlus (k : Nat) : Nat :=
  let v := 2 * min k (41-k) * 314160
  den + 1680 * v ^ 4 * q ^ 4 + v ^ 8
def cosMinus (k : Nat) : Nat :=
  let u := 2 * min k (41-k) * 314159
  20160 * u ^ 2 * q ^ 6 + 56 * u ^ 6 * q ^ 2
def lowPair (x y : Nat) : Bool :=
  if x==0 && y==0 then true else
    let remainders := orbitInv.map (fun uv => (x*uv.1 + y*uv.2) % 41)
    decide (1000000 * (remainders.map cosPlus).sum <
      1000000 * (remainders.map cosMinus).sum + 837803 * 5 * den)

theorem lowConductorEnumeration :
    (List.range 41).all (fun a => (List.range 41).all (lowPair a)) = true := by decide

theorem splitExactSeeds :
    58^2 % 1681 = 2 ∧ 119^5 % 1681 = 83 ∧ 37^5 % 41 = 1 ∧
    orbitInv.all (fun e => e.1*e.2 % 41 == 1) = true := by decide

theorem oddResidueExcludesMinus :
  orbitInv.all (fun x => orbitInv.all (fun y => (x.1+y.1) % 41 != 0)) = true := by decide

/-- Cleared-denominator fourth-power estimate from (5)–(6). -/
def mixedGate (n L : Nat) : Bool :=
  decide ((10*41^n+41*(1+16*n)*L) * (10^7)^4 < 5*L^2*16)
/-- The upper value h/10^5 in (3), with 2+log(H) bounded by 137. -/
def highGate (n L h : Nat) : Bool :=
  decide ((2*L + 3*205*41^(2*((n+2)/3))*137)*100000 < h*205*L)
/-- Lower E_H barrier, measured in 10^-7 units. -/
def lowerGate (h target : Nat) : Bool :=
  decide (target + 2*(1838*10000+2*h*100+10)+8 < 4*10^7)
/-- seed/10^4 + 4 L beta^2 (delta/1000), squared, is below target/1000. -/
def upperGate (n L seed delta target : Nat) : Bool :=
  decide (1000*(seed*10^160+40*L*(41^n)^2*delta)^2 <
              target*(10000*10^160)^2)
/-- The finite operator prefactor has log10 less than a/b; using
log(10)<2303/1000, the resulting log10 error is below -goal. -/
def accuracyGate (n c a b goal : Nat) : Bool :=
  let N := 41^n
  let fac := 34*10^11*10^160*N^2
  decide (fac^b < (10^a)*(c^b)) &&
    decide (c*N^2*(5*N-4)*b > 4*10^160*(goal*b+a)*2303)

theorem literal34 :
    mixedGate 34 (3*10^44) = true ∧ highGate 34 (3*10^44) 1046 = true ∧
    lowerGate 1046 2800000 = true ∧ upperGate 34 (3*10^44) 4770 901 228 = true ∧
    accuracyGate 34 46 5611 20 516 = true := by decide
theorem literal35 :
    mixedGate 35 (10^43) = true ∧ highGate 35 (10^43) 3069 = true ∧
    lowerGate 3069 2000000 = true ∧ upperGate 35 (10^43) 703 133 6 = true ∧
    accuracyGate 35 1 286 1 (10^6) = true := by decide
theorem literal36 :
    mixedGate 36 (10^43) = true ∧ highGate 36 (10^43) 3069 = true ∧
    lowerGate 3069 2000000 = true ∧ upperGate 36 (10^43) 703 133 20 = true ∧
    accuracyGate 36 1 289 1 (8*10^10) = true := by decide

/-- Universal polynomial identity underlying the matching reciprocal differences. -/
theorem hyperbolaDifference (x s t : Int) :
    x*(x-(s-t)) - s*t = (x-s)*(x+t) := by grind
/-- Universal discriminant identity in the all-twist stationary test. -/
theorem stationaryDiscriminant (A B c u : Int) :
    (2*A*u+c)^2 - (c^2+4*A*B) = 4*A*(A*u^2+c*u-B) := by grind

#print axioms lowConductorEnumeration
#print axioms splitExactSeeds
#print axioms oddResidueExcludesMinus
#print axioms literal34
#print axioms literal35
#print axioms literal36
#print axioms hyperbolaDifference
#print axioms stationaryDiscriminant
end Bgs.LiteralLongOrbitFinite

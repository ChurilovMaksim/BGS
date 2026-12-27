import Std

/-! Finite exact falling-factorial / binomial and exponent guards for the
harmonic shallow-entry projection result. Not a formalization of Bell
operator subspaces, native transfer, or the analytic Casimir inequality. -/
namespace Bgs.HarmonicShallowEntryFinite
set_option maxRecDepth 10000
set_option maxHeartbeats 0

def factorial : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * factorial n

def choose : Nat → Nat → Nat
  | 0, 0 => 1
  | 0, _+1 => 0
  | _+1, 0 => 1
  | n+1, k+1 => choose n k + choose n (k+1)

def falling (m : Nat) : Nat → Nat
  | 0 => 1
  | k+1 => (m-k) * falling m k

-- All exact cases through degree 12, including vanishing at k>m.
theorem fallingBinomialFinite : ∀ m k : Fin 13,
    falling m.val k.val = choose m.val k.val * factorial k.val := by decide

-- The actual positive whole-binomial aggregation, finite arithmetic replay.
def binomialSum (r z : Nat) : Nat :=
  ((List.range (r+1)).map (fun d => choose r d * z^d)).sum

theorem binomialFinite : ∀ r z : Fin 8,
    binomialSum r.val z.val = (1+z.val)^r.val := by decide

-- Concrete refined shallow entry example gamma=1/9,u=1/40,delta=1/50:
-- gamma<1/8, u+4 gamma<1/2, delta<u.
theorem shallowExponent : (8:Nat)<9 ∧ 2*(9+4*40)<40*9 ∧ 40<50 := by decide

-- Conservative positive Casimir divisor s-d-2r²/N in one finite fixture.
theorem finitePositiveDivisor : (2:Nat)*2*2<9 := by decide

#print axioms fallingBinomialFinite
#print axioms binomialFinite
#print axioms shallowExponent
#print axioms finitePositiveDivisor
end Bgs.HarmonicShallowEntryFinite

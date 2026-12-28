import Std

/-! Exact finite gates for the widened F10 Schur corridor and n42--44.
All rational comparisons are reduced to natural-number cross products.
No analytic theorem, exponential estimate, or operator identity is
claimed formalized by these numerical gates. -/
namespace BGS.Draft.F10Finite
set_option exponentiation.threshold 5000
set_option maxRecDepth 100000
set_option maxHeartbeats 0

structure R where
  num : Nat
  den : Nat
def plus (a b : R) : R := ⟨a.num*b.den+b.num*a.den,a.den*b.den⟩
def times (a b : R) : R := ⟨a.num*b.num,a.den*b.den⟩
def pow (a : R) (n : Nat) : R := ⟨a.num^n,a.den^n⟩
def inv (a : R) : R := ⟨a.den,a.num⟩
def sub (a b : R) : R := ⟨a.num*b.den-b.num*a.den,a.den*b.den⟩
def lt (a b : R) : Prop := a.num*b.den < b.num*a.den
def pos (a : R) : Prop := 0 < a.num ∧ 0 < a.den

def betaMax : R := ⟨1,10^9⟩
def cMax : R := ⟨46,1000⟩
def bMax : R := ⟨468,100⟩
def aSchur : R := ⟨2365,1000⟩
def epsMax : R := times (times ⟨1,10^6⟩ cMax) (pow betaMax 2)
-- exp(x) <= (1-x)^(-1) for 0<=x<1 is proved in the analytic note.
def expMajorant : R := inv (sub ⟨1,1⟩ (times ⟨15,1⟩ betaMax))

theorem exp_and_neumann_gates :
    lt (times ⟨15,1⟩ expMajorant) ⟨30,1⟩ ∧
    lt (times ⟨225,2⟩ expMajorant) ⟨113,1⟩ ∧
    lt (times ⟨4,1⟩ expMajorant) ⟨8,1⟩ ∧
    lt (times ⟨30,1⟩ expMajorant) ⟨60,1⟩ ∧
    lt (times ⟨30,1⟩ (inv (sub ⟨1,1⟩ (times ⟨900,1⟩ betaMax)))) ⟨50,1⟩ ∧
    lt (times ⟨3361,1⟩ expMajorant) ⟨3400,1⟩ := by
  unfold lt
  decide

-- Coefficient of beta^2 b_g^2 in the positive-error list following F7(C).
def relativeQuadraticRemainder : R :=
  times (pow betaMax 2)
    (plus (plus (times ⟨68,1000⟩ aSchur)
                (times (times ⟨204,100⟩ aSchur) bMax))
          (times ⟨2,1⟩ (pow aSchur 2)))
def radialRemainder : R :=
  plus (times ⟨2*10^6,1⟩ betaMax) relativeQuadraticRemainder

theorem widened_radial_gate : lt radialRemainder ⟨3,1000⟩ := by
  unfold lt
  decide

-- Coefficient of epsilon beyond the separately retained 4 epsilon.
def residualRemainder : R :=
  plus (times (pow betaMax 2)
       (plus (times ⟨136,1000⟩ bMax) (times ⟨408,100⟩ (pow bMax 2))))
       (times ⟨8,1⟩ epsMax)

theorem widened_residual_gate : lt residualRemainder ⟨1,10000⟩ := by
  unfold lt
  decide

def radialCoeff : R := ⟨717,1000⟩
theorem b_squared_gate :
    lt (times (plus ⟨2,1⟩ ⟨40001,10^10⟩) (inv radialCoeff)) ⟨279,100⟩ := by
  unfold lt
  decide

theorem transport_gate :
    lt ⟨279,100⟩ (pow ⟨1671,1000⟩ 2) ∧ lt cMax (pow ⟨215,1000⟩ 2) ∧
    lt (plus (times aSchur ⟨1671,1000⟩)
          (times ⟨215,1000⟩ ⟨1000002,1000000⟩)) ⟨42,10⟩ := by
  unfold lt
  decide

-- Singleton I(g)/c bound: 2 plus the cubic, residual, resolvent,
-- and squared-norm terms (all formulas are scalar conservative bounds).
def singletonUpper : R :=
  plus ⟨2,1⟩
    (plus (times (times ⟨2*10^6,1⟩ betaMax) ⟨279,100⟩)
      (plus ⟨4,10^6⟩
        (plus (times (times ⟨204,100⟩ (pow betaMax 2)) (pow bMax 2))
          (plus (times (times (times ⟨2,1⟩ (pow aSchur 2)) (pow betaMax 2)) ⟨279,100⟩)
                (times (times (times ⟨8,1⟩ (pow ⟨1,10^6⟩ 2)) cMax) (pow betaMax 2))))))

theorem singleton_gate : lt singletonUpper ⟨2006,1000⟩ := by
  unfold lt
  decide

def L : Nat := 15*10^40
def eta : R := ⟨33,1000⟩
def mu : R := ⟨17,10000⟩
def high : R := plus ⟨58,41^3⟩ ⟨17*45*5*41^21*170,L⟩
def mixed4 : R := plus ⟨2*41^44,L^2⟩ ⟨148*44,L⟩
def pairingM : R := ⟨184,100⟩
def lowerCost : R :=
  plus (plus (plus ⟨181,1000⟩ (times ⟨8,1⟩ eta))
       (times (times ⟨2,1⟩ (sub pairingM (times ⟨2,1⟩ eta)))
              (plus ⟨1,1⟩ ⟨2,41^20⟩))) (times ⟨4,1⟩ mu)

theorem arithmetic_margin :
    lt high eta ∧ lt mixed4 (pow mu 4) ∧ lt (times ⟨2,1⟩ eta) pairingM ∧
      lt lowerCost ⟨4,1⟩ ∧
      lt (times ⟨2006,1000⟩ (inv ⟨405,1000⟩)) (pow ⟨2226,1000⟩ 2) := by
  unfold lt
  decide

def beta (n : Nat) : R := ⟨41^n,10^80⟩
def m0 (n : Nat) : R := ⟨5*41^n,4⟩
def coeff (n : Nat) : R := times ⟨2000,1⟩ (inv (times (pow (beta n) 2) (m0 n)))
def upperLie (n : Nat) : R :=
  times (coeff n) (pow (plus ⟨2226,1000⟩ (times ⟨168*L,10⟩ (pow (beta n) 2))) 2)
def prefactor (n : Nat) : R := ⟨2125000*41^(5*n),1⟩
def exponent (n : Nat) : R :=
  times (times (coeff n) (pow (beta n) 2)) (sub (m0 n) ⟨1,1⟩)

def guard (n : Nat) : Prop :=
  pos (coeff n) ∧ lt (beta n) betaMax ∧ lt (coeff n) cMax ∧
  41^n < L^2 ∧ L < 5*41^(n-1) ∧ lt (upperLie n) ⟨94,1000⟩ ∧
  lt (prefactor n) ⟨10^362,1⟩ ∧ lt ⟨868*2303,1000⟩ (exponent n)

theorem literal_levels_42_43_44 : guard 42 ∧ guard 43 ∧ guard 44 := by
  unfold guard pos lt
  decide

end BGS.Draft.F10Finite


-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms BGS.Draft.F10Finite.exp_and_neumann_gates
#print axioms BGS.Draft.F10Finite.widened_radial_gate
#print axioms BGS.Draft.F10Finite.widened_residual_gate
#print axioms BGS.Draft.F10Finite.b_squared_gate
#print axioms BGS.Draft.F10Finite.transport_gate
#print axioms BGS.Draft.F10Finite.singleton_gate
#print axioms BGS.Draft.F10Finite.arithmetic_margin
#print axioms BGS.Draft.F10Finite.literal_levels_42_43_44

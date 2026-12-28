import Std

/-! Exact finite arithmetic core for F6--F8. No analytic result is formalized
by these guards: they certify polynomial identities, arithmetic congruence
seed, and the explicit rational margins used in the reviewed proof. -/
namespace BGS.Draft.ConditionalHaar2
set_option exponentiation.threshold 5000

theorem stationary_quadratic_discriminant (A B C u : Int) :
    (2*A*u+C)^2-(C^2+4*A*B)=4*A*(A*u^2+C*u-B) := by
  grind

theorem collision_polynomial_factor (u v x : Int) :
    x^2-(u+v)*x+u*v=(x-u)*(x-v) := by
  grind

theorem pair_inverse_product_identity (u v : Int) :
    (u+v)^2-4*u*v=(u-v)^2 := by grind

/-- Two observed hyperbolic detector coordinates determine both original
    integer labels modulo any odd modulus, since their determinant is 4. -/
theorem detector_eliminate (d1 d2 : Int) :
    4*d1 = 3*d2-(3*d2-4*d1) := by grind

/-- A one-step inverse expansion, with exact polynomial remainder. -/
theorem inverse_expansion_remainder (h x u y : Int) :
    (u+h*x)*(y-h*x*y^2)-1 =
    (u*y-1)*(1-h*x*y)-h^2*x^2*y^2 := by grind

theorem trace_six_recurrence_first_row :
    (3*3+2*4 : Int)=6*3-1 ∧ (3*2+2*3 : Int)=6*2 := by decide

theorem trace_six_recurrence_second_row :
    (4*3+3*4 : Int)=6*4 ∧ (4*2+3*3 : Int)=6*3-1 := by decide

theorem split_seed : (58 : Nat)^2 % (41^2) = 2 := by decide
theorem split_five_order_lift : (119 : Nat)^5 % (41^2) = 1+2*41 := by decide
theorem split_orbit_mod41 :
    (37 : Nat)^1 % 41=37 ∧ (37 : Nat)^2 % 41=16 ∧
    (37 : Nat)^3 % 41=18 ∧ (37 : Nat)^4 % 41=10 ∧
    (37 : Nat)^5 % 41=1 := by decide

-- Positive rational comparisons by unreduced integer cross products, so
-- the kernel checks directly on Nat without a floating-point or native oracle.
structure QPos where
  num : Nat
  den : Nat

def qAdd (a b : QPos) : QPos := ⟨a.num*b.den + b.num*a.den, a.den*b.den⟩
def qMul (a b : QPos) : QPos := ⟨a.num*b.num,a.den*b.den⟩
def qPow (a : QPos) (n : Nat) : QPos := ⟨a.num^n,a.den^n⟩
def qInv (a : QPos) : QPos := ⟨a.den,a.num⟩
def qSub (a b : QPos) : QPos := ⟨a.num*b.den-b.num*a.den,a.den*b.den⟩
def qLt (a b : QPos) : Prop := a.num*b.den < b.num*a.den

def highBound : QPos :=
  qAdd ⟨58,41^3⟩ ⟨17*41*5*41^20*160,10^42⟩
def mixedFourth : QPos :=
  qAdd ⟨2*41^41,10^84⟩ ⟨148*41,10^42⟩
def lowOverlap : QPos := ⟨2,41^12⟩
def lowerCost : QPos :=
  qAdd (qAdd (qAdd ⟨312,1000⟩ (qMul ⟨8,1⟩ ⟨943,1000000⟩))
          (qMul (qMul ⟨2,1⟩ (qAdd ⟨1,1⟩ ⟨84,100⟩)) (qAdd ⟨1,1⟩ lowOverlap)))
        (qMul ⟨4,1⟩ ⟨41,1000000⟩)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem high_margin : qLt highBound ⟨943,1000000⟩ := by
  unfold qLt
  decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem mixed_margin : qLt mixedFourth (qPow ⟨41,1000000⟩ 4) := by
  unfold qLt
  decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem uniform_lower_margin : qLt lowerCost ⟨4,1⟩ := by
  unfold qLt
  decide

def beta (n : Nat) : QPos := ⟨41^n,10^80⟩
def lowestClock (n : Nat) : QPos := ⟨5*41^n,4⟩
def radialC (n : Nat) : QPos :=
  if n=34 then ⟨46,1000⟩ else qMul ⟨2000,1⟩ (qInv (qMul (qPow (beta n) 2) (lowestClock n)))

def upperLie (n : Nat) : QPos :=
  qMul (radialC n) (qPow (qAdd ⟨2223,1000⟩ (qMul ⟨168*10^42,10⟩ (qPow (beta n) 2))) 2)

def fullPrefactor (n : Nat) : QPos :=
  qMul ⟨34*10^8*41^(4*n),1⟩ (qInv (qMul (radialC n) (qPow (beta n) 2)))

def radialExponent (n : Nat) : QPos :=
  qMul (qMul (radialC n) (qPow (beta n) 2)) (qSub (lowestClock n) ⟨1,1⟩)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem n34_guard :
    qLt (upperLie 34) ⟨228,1000⟩ ∧ qLt (fullPrefactor 34) ⟨10^281,1⟩ ∧
      qLt ⟨796*2303,1000⟩ (radialExponent 34) := by
  unfold qLt
  decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem n41_guard :
    qLt (upperLie 41) ⟨228,1000⟩ ∧ qLt (fullPrefactor 41) ⟨10^337,1⟩ ∧
      qLt ⟨868*2303,1000⟩ (radialExponent 41) := by
  unfold qLt
  decide

-- Exact guard for every listed intermediate tower level.
def guard (n : Nat) : Prop :=
  qLt (upperLie n) ⟨228,1000⟩ ∧ qLt (fullPrefactor n) ⟨10^337,1⟩ ∧
      qLt ⟨868*2303,1000⟩ (radialExponent n)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem intermediate_guards :
    guard 35 ∧ guard 36 ∧ guard 37 ∧ guard 38 ∧ guard 39 ∧ guard 40 := by
  unfold guard qLt
  decide

end BGS.Draft.ConditionalHaar2

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms BGS.Draft.ConditionalHaar2.stationary_quadratic_discriminant
#print axioms BGS.Draft.ConditionalHaar2.collision_polynomial_factor
#print axioms BGS.Draft.ConditionalHaar2.pair_inverse_product_identity
#print axioms BGS.Draft.ConditionalHaar2.detector_eliminate
#print axioms BGS.Draft.ConditionalHaar2.inverse_expansion_remainder
#print axioms BGS.Draft.ConditionalHaar2.trace_six_recurrence_first_row
#print axioms BGS.Draft.ConditionalHaar2.trace_six_recurrence_second_row
#print axioms BGS.Draft.ConditionalHaar2.split_seed
#print axioms BGS.Draft.ConditionalHaar2.split_five_order_lift
#print axioms BGS.Draft.ConditionalHaar2.split_orbit_mod41
#print axioms BGS.Draft.ConditionalHaar2.high_margin
#print axioms BGS.Draft.ConditionalHaar2.mixed_margin
#print axioms BGS.Draft.ConditionalHaar2.uniform_lower_margin
#print axioms BGS.Draft.ConditionalHaar2.n34_guard
#print axioms BGS.Draft.ConditionalHaar2.n41_guard
#print axioms BGS.Draft.ConditionalHaar2.intermediate_guards

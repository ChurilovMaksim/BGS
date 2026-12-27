import Std

/-! Exact finite arithmetic core for F6--F8. No analytic result is formalized
by these guards: they certify polynomial identities, arithmetic congruence
seed, and the explicit rational margins used in the reviewed proof. -/
namespace BGS.Draft.ConditionalHaar2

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

def highBound : Rat :=
    58 / (41^3) + (17*41*5*41^20*160)/(10^42)

def mixedFourth : Rat :=
    2*41^41 / (10^84) + (148*41)/(10^42)

def lowOverlap : Rat := 2/(41^12)

def exactLower : Rat :=
    4-8*(943/1000000)-2*(1+84/100)*(1+lowOverlap)-4*(41/1000000)

-- The large powers are exact natural/rational computations, not floats.
set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem high_margin : highBound < 943/1000000 := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem mixed_margin : mixedFourth < ((41/1000000 : Rat)^4) := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem uniform_lower_margin : exactLower > 312/1000 := by decide

def beta (n : Nat) : Rat := (41 : Rat)^n/(10^80)
def lowestClock (n : Nat) : Rat := 5*(41 : Rat)^n/4
def radialC (n : Nat) : Rat :=
    if n=34 then 46/1000 else 2000/(beta n^2 * lowestClock n)

def upperLie (n : Nat) : Rat :=
    radialC n * (2223/1000 + (168/10)*10^42*beta n^2)^2

def fullPrefactor (n : Nat) : Rat :=
    (34*10^8)*(41 : Rat)^(4*n)/(radialC n * beta n^2)

def radialExponent (n : Nat) : Rat :=
    radialC n * beta n^2 * (lowestClock n - 1)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem n34_guard :
    upperLie 34 < 228/1000 ∧ fullPrefactor 34 < 10^281 ∧
      radialExponent 34 > 796*(2303/1000) := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem n41_guard :
    upperLie 41 < 228/1000 ∧ fullPrefactor 41 < 10^337 ∧
      radialExponent 41 > 868*(2303/1000) := by decide

/-- Exact rational guard for every listed intermediate tower level, not
    an extrapolation from endpoint computations. -/
set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem intermediate_guards :
    [35,36,37,38,39,40].all (fun n =>
      decide (upperLie n < 228/1000 ∧ fullPrefactor n < 10^337 ∧
          radialExponent n > 868*(2303/1000))) = true := by decide

end BGS.Draft.ConditionalHaar2


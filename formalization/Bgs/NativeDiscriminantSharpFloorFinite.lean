import Lean

/-! Finite algebraic kernels for the discriminant scale identity, heavy-count
cost, and odd Pell echoes. The analytic integrations, stationary phase, torus
character separation, and weak Sine limit are deliberately not formalized. -/
namespace Bgs.NativeDiscriminantSharpFloorFinite

theorem integerExcess (z b : Int) : 0 ≤ (z-b)*(z-b-1) := by
  by_cases h : z ≤ b
  · have h1 : 0 ≤ b-z := by omega
    have h2 : 0 ≤ b-z+1 := by omega
    have hh := Int.mul_nonneg h1 h2
    grind
  · have h1 : 0 ≤ z-b := by omega
    have h2 : 0 ≤ z-b-1 := by omega
    exact Int.mul_nonneg h1 h2

theorem complementFactorial (N c b : Int) :
  ((N-c)-(N-b-1))*((N-c)-(N-b-1)-1) = (c-b)*(c-b-1) := by grind

theorem exactVariancePolynomial (z b : Rat) :
  (z-b)*(z-b-1) = z*z-(2*b+1)*z+b*(b+1) := by grind

/-- The nonnegative part of the uncentered heavy square exceeds a-3δ. -/
theorem heavySquare (a delta light heavy : Rat)
    (hmean : light+heavy=1+a) (hl : light ≤ 1+3*delta) (hh : 0≤heavy) :
    (if 0≤a-3*delta then a-3*delta else 0) ≤ heavy := by
  split <;> grind

theorem heavyMass (y : Rat) (h : 2<y) : y ≤ 2*(y-1) := by grind

theorem lightSquare (y : Rat) (h0 : 0≤y) (h2 : y≤2) :
    y*y ≤ 1+3*(if y≤1 then 1-y else y-1) := by
  by_cases h : y≤1
  · rw [if_pos h]
    have hp := Rat.mul_nonneg h0 (show 0≤1-y by grind)
    grind
  · rw [if_neg h]
    have hp := Rat.mul_nonneg (show 0≤y-1 by grind) (show 0≤2-y by grind)
    grind

theorem tiledJensen (L B H : Rat) (h : B=L-H) :
    B*B-L*L ≥ -2*L*H := by
  subst B
  have hh := Rat.mul_nonneg (show 0≤(if 0≤H then H else -H) by split <;> grind)
    (show 0≤(if 0≤H then H else -H) by split <;> grind)
  split at hh <;> grind

def pell : Nat → Int × Int
  | 0 => (1,0)
  | n+1 => let (h,v) := pell n; (h+2*v,h+v)

theorem pellNormStep (h v : Int) :
    (h+2*v)*(h+2*v)-2*(h+v)*(h+v) = -(h*h-2*v*v) := by grind

theorem oddPellKernel (m : Nat) (hm : m%2=1) :
    (pell m).1 % 2 = 1 ∧ (pell m).2 % 2 = 1 := by
  have aux (n : Nat) : (pell n).1 % 2 = 1 ∧ (pell n).2 % 2 = n%2 := by
    induction n with
    | zero => decide
    | succ n ih =>
      simp only [pell]
      constructor <;> omega
  obtain ⟨h1,h2⟩ := aux m
  exact ⟨h1, by omega⟩

-- Four parity slots at the fixed reference h are (1,-1,ζ,ζ), not
-- four independent contributions. Exponents are represented modulo 4.
def phase (h v a b sign : Int) : Int :=
  (2*(h*a-2*v*b)*(-v*a+h*b)+sign*v*(a*a-2*b*b)) % 4

theorem finiteParitySlots : ∀ (h v : Fin 2) (s : Fin 2) (a b : Fin 4),
    phase (2*Int.ofNat h.val+1) (2*Int.ofNat v.val+1)
      (Int.ofNat a.val) (Int.ofNat b.val) (2*Int.ofNat s.val-1) =
    if a.val%2=0 then (if b.val%2=0 then 0 else 2) else
      (-(2*Int.ofNat s.val-1)*(2*Int.ofNat v.val+1))%4 := by decide

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
theorem exactEchoDivisor :
    (pell 207).1 % (pell 9).1=0 ∧ (pell 207).1 % (pell 23).1=0 ∧
    (pell 207).1 % (pell 69).1=0 := by decide

theorem exactFourierCovariance : (66033:Nat)*25-2*7*2=1650797 := by decide

#print axioms integerExcess
#print axioms complementFactorial
#print axioms exactVariancePolynomial
#print axioms heavySquare
#print axioms heavyMass
#print axioms lightSquare
#print axioms tiledJensen
#print axioms pellNormStep
#print axioms oddPellKernel
#print axioms finiteParitySlots
#print axioms exactEchoDivisor
#print axioms exactFourierCovariance
end Bgs.NativeDiscriminantSharpFloorFinite

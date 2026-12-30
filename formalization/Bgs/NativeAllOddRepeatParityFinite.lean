import Mathlib.Tactic

/-! Finite parity/phase kernels used in the scope reconstruction. The exact
odd-sector operator identity, contour bounds, and asymptotic matched transfer
are independent analytic arguments, not formalized here. -/
namespace Bgs.AllOddRepeatParity

/-- Wedge of primitive winding with a repeated winding is even under congruence. -/
theorem repeatWedgeEven (x y j a b : ℤ) :
    ∃ c : ℤ, x*(j*y+2*b)-y*(j*x+2*a)=2*c := by
  refine ⟨x*b-y*a, ?_⟩
  ring

/-- Even lap count gives winding product parity. -/
theorem repeatProductEvenLap (x y j a b : ℤ) :
    ∃ c : ℤ, ((2*j)*x+2*a)*((2*j)*y+2*b)-(2*j)*x*y=2*c := by
  refine ⟨2*j*j*x*y-j*x*y+2*j*x*b+2*j*y*a+2*a*b, ?_⟩
  ring

/-- Odd lap count gives winding product parity. -/
theorem repeatProductOddLap (x y j a b : ℤ) :
    ∃ c : ℤ, ((2*j+1)*x+2*a)*((2*j+1)*y+2*b)-(2*j+1)*x*y=2*c := by
  refine ⟨(2*j*j+j)*x*y+(2*j+1)*x*b+(2*j+1)*y*a+2*a*b, ?_⟩
  ring

/-- Winding sign parity for every integer lap count. -/
theorem repeatProductParity (x y k a b : ℤ) :
    ∃ c : ℤ, (k*x+2*a)*(k*y+2*b)-k*x*y=2*c := by
  by_cases h : k % 2 = 0
  · have hk : k = 2*(k/2) := by omega
    rw [hk]
    exact repeatProductEvenLap x y (k/2) a b
  · have hk : k = 2*(k/2)+1 := by omega
    rw [hk]
    exact repeatProductOddLap x y (k/2) a b

/-- The action factor has integer difference at any integer dimension. -/
theorem dimensionTimesIntegral (N : ℤ) (c : ℤ) :
    ∃ p : ℤ, N*c=p := ⟨N*c, rfl⟩

/-- Metaplectic step exponent adds independently of odd dimension. -/
theorem stepPhaseRepeat (N d k : ℤ) :
    (d*k)*(1-3*N)=k*(d*(1-3*N)) := by ring

#print axioms repeatWedgeEven
#print axioms repeatProductEvenLap
#print axioms repeatProductOddLap
#print axioms repeatProductParity
#print axioms dimensionTimesIntegral
#print axioms stepPhaseRepeat
end Bgs.AllOddRepeatParity

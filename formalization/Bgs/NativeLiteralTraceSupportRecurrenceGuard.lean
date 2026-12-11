import Lean.Elab.Tactic.Omega
set_option exponentiation.threshold 8000
set_option maxRecDepth 20000
namespace Bgs.NativeLiteralTraceSupportRecurrence

def K : Nat := 11286861081263682820865
def H : Nat := 1444718218401751401070721
def g : Nat := 2*K^2+1
def upperDeficitNum : Nat := 2*2*64*3*3*g+64*63*9*(6*g-9)
def lowerDeficitNum : Nat := 4*9+64*9*(6*g-9)
theorem finite_band : 2*64*(K-1)+2 ≤ H ∧ 64*K ≤ H/2 := by decide
theorem extrema_cross_products : 10^45*upperDeficitNum < 4407*196*g^2 ∧ 10^47*lowerDeficitNum < 6921*196*g^2 := by decide
def z : Nat := K+1
def d : Nat := 10^18
/-- Strict zero-mode bounds with margin for a finite Dirichlet-geometric error. -/
theorem rare_box_thresholds :
  99427*z^64 < 100000*(z+d)^63*(z+d-128*d) ∧
  100000*(z+d)^64 < 100569*z^64 := by decide
theorem all_start_block_fourier_guard :
  (2*K+1)^64*10^1680*10^36 < 11*28*10^3120*H := by decide
end Bgs.NativeLiteralTraceSupportRecurrence
#print axioms Bgs.NativeLiteralTraceSupportRecurrence.finite_band
#print axioms Bgs.NativeLiteralTraceSupportRecurrence.extrema_cross_products
#print axioms Bgs.NativeLiteralTraceSupportRecurrence.rare_box_thresholds
#print axioms Bgs.NativeLiteralTraceSupportRecurrence.all_start_block_fourier_guard

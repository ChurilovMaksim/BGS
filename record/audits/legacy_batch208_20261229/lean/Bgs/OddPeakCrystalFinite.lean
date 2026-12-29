import Std
/-! Exact finite arithmetic of the secular derivative and explicit critical-band examples.
The inverse analytic/stationary and Tauberian conclusions are not formalized here. -/
namespace BGS.OddPeakCrystalFinite
theorem no_midpoint_odd (d k : Nat) : 2*d ≠ 2*k+1 := by omega
theorem middle_signed_slots (k : Int) :
    2*k-(2*k+1) = -1 ∧ 2*(k+1)-(2*k+1)=1 := by omega
theorem centered_even_kernel (d k : Nat) (h : 2*d=2*k) : d=k := by omega
theorem alternating_endpoints (den a b : Int) (ha : -den<a) (hb : b<den) :
    0 < den+a ∧ -den+b<0 := by omega
/-- Evaluate 72 a²−144 a⁴+80 a⁶ at a=1/2 after multiplying by 64. -/
theorem cosine_half_energy : (72*16 - 144*4 + 80 : Int) = 41*16 := by decide
theorem matched_energy_brackets : (41*3>8*4) ∧ (5*3>8) := by decide
end BGS.OddPeakCrystalFinite
#print axioms BGS.OddPeakCrystalFinite.no_midpoint_odd
#print axioms BGS.OddPeakCrystalFinite.middle_signed_slots
#print axioms BGS.OddPeakCrystalFinite.centered_even_kernel
#print axioms BGS.OddPeakCrystalFinite.alternating_endpoints
#print axioms BGS.OddPeakCrystalFinite.cosine_half_energy
#print axioms BGS.OddPeakCrystalFinite.matched_energy_brackets

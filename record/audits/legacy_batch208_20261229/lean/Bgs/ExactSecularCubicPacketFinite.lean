import Std
/-! Kernel-checked exact finite frequency gates for the cubic packet.
e is twice the envelope bandwidth D. The support premise is a direct output
of the analytic/formal Chebyshev expansion in the accompanying proof; neither
that expansion nor an infinite matrix/point-process limit is an axiom here. -/
namespace BGS.ExactSecularCubicPacketFinite

/-- All canonical-band clocks can see only the third Chebyshev packet. -/
theorem only_third_packet (n e j m : Nat) (hwidth : 8*e < n)
    (hband₁ : 5*n ≤ 4*m) (hband₂ : 4*m ≤ 7*n)
    (hsupp₁ : j*(n-e) ≤ 2*m) (hsupp₂ : 2*m ≤ j*(n+e)) : j=3 := by
  by_cases h : j ≤ 2
  · have hb := Nat.mul_le_mul_right (n+e) h
    omega
  · by_cases h3 : j=3
    · exact h3
    · have h4 : 4 ≤ j := by omega
      have hb := Nat.mul_le_mul_right (n-e) h4
      omega

/-- The third packet's full finite support lies inside the measured band. -/
theorem third_packet_fits (n e m : Nat) (hwidth : 8*e < n)
    (hl : 3*(n-e) ≤ 2*m) (hr : 2*m ≤ 3*(n+e)) :
    5*n ≤ 4*m ∧ 4*m ≤ 7*n := by omega

/-- There are no earlier positive clocks below (n-e)/2. -/
theorem empty_prefix (n e j m : Nat) (hj : 0 < j) (hm : 2*m < n-e) :
    ¬ j*(n-e) ≤ 2*m := by
  have hb := Nat.mul_le_mul_right (n-e) hj
  simpa only [Nat.one_mul] using (show ¬j*(n-e) ≤ 2*m from by omega)

/-- Difference of the two Möbius profile second moments with cleared denominator. -/
theorem calibrated_gap_witness (r d x y : Int) (hx : 4*x=2*d-2*r)
    (hy : 4*y=2*d+r) : 4*(y-x)=3*r := by omega

/-- Parameter calibration: if r³ = 2/3 in common scaled coordinates, 8(1−r³)=8/3. -/
theorem cubic_target (d r3 v : Int) (hr : 3*r3=2*d)
    (hv : v=8*(d-r3)) : 3*v=8*d := by omega

/-- Centered exponents of two half-odd grids return ordinary powers. -/
theorem odd_harmonic_has_integral_slot (a n : Int) :
    (2*n+1)+(2*a+1)=2*(n+a+1) := by omega
end BGS.ExactSecularCubicPacketFinite
#print axioms BGS.ExactSecularCubicPacketFinite.only_third_packet
#print axioms BGS.ExactSecularCubicPacketFinite.third_packet_fits
#print axioms BGS.ExactSecularCubicPacketFinite.empty_prefix
#print axioms BGS.ExactSecularCubicPacketFinite.calibrated_gap_witness
#print axioms BGS.ExactSecularCubicPacketFinite.cubic_target
#print axioms BGS.ExactSecularCubicPacketFinite.odd_harmonic_has_integral_slot

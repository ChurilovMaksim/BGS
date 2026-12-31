import Mathlib

/-! Finite group algebra guards for exact relative transport only; no infinite
holonomy, symbol asymptotics, or periodic trace convergence formalized here. -/
namespace Bgs.PeriodicCenterRelativeTransportFinite

variable {G : Type*} [Group G]

theorem relativeCompose (p q r : G) : (q⁻¹ * p) * (p⁻¹ * r) = q⁻¹ * r := by group

theorem oneClockCovariance (p q u v : G) : (q * v⁻¹)⁻¹ * (p * u⁻¹) * u = v * (q⁻¹ * p) := by group

theorem deckCancel (g h p q : G) : (h * q * g⁻¹)⁻¹ * (h * p * g⁻¹) = g * (q⁻¹ * p) * g⁻¹ := by group

theorem midpointFactorization (a b c d e f g h : G) :
  (a * b * c * d) * (e * f * g * h) = a * b * (c * d * e * f) * g * h := by group

#print axioms relativeCompose
#print axioms oneClockCovariance
#print axioms deckCancel
#print axioms midpointFactorization
end Bgs.PeriodicCenterRelativeTransportFinite

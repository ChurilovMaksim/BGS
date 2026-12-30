import Mathlib

/-! Finite algebra kernels only: no formalization of radial differential
operators, generator estimates, Fourier inversion, or limiting uniqueness. -/
namespace Bgs.NativeMicroscopicDysonDualFinite

-- The elementary cotangent subtraction identity supplies this hypothesis.
theorem pair_recombine (k a b c : ℝ)
    (h : k * (a - b) = -(a * b + c ^ 2)) :
    k * (a - b) + a * b + c ^ 2 = 0 := by
  linarith

-- Diagonal part of the probe second derivative, using σ² = 1.
theorem charged_second (σ H T : ℝ) (hs : σ ^ 2 = 1) :
    -(σ / 2) * (H ^ 2 + σ * T) = -(σ * H ^ 2) / 2 - T / 2 := by
  linear_combination -(T / 2) * hs

-- Exact cross-probe first-derivative substitution H_a = -σ_a ∂_a log Q.
theorem cross_probe (k sa sb Ha Hb : ℝ) :
    sa * sb * k * (Ha - Hb) =
      k * (sa * (-sb * Hb) - sb * (-sa * Ha)) := by
  ring

-- The signed-centroid drift cancels pairwise.
theorem centroid_pair (k sa sb : ℝ) :
    k * (sa * sb - sb * sa) = 0 := by ring

-- The principal mixed derivative with the centroid is minus ordinary translation.
theorem centroid_principal (s d : ℝ) (hs : s ^ 2 = 1) :
    -(s * s * d) = -d := by
  linear_combination -d * hs

-- If the complete charge sum is zero, constants in the dual PDE cancel.
theorem balanced_constants (N c d p : ℝ) (h : p = -d / 2) :
    -(N * c ^ 2 * d) / 2 - N * c ^ 2 * p = 0 := by
  linear_combination -(N * c ^ 2) * h

-- Elementary coefficient comparison for translating the heat multiplier
-- into the first Laplace parameter, in the one-ratio character channel.
theorem heat_clock_translate (a b s m n : ℝ) :
    -(2 * a * n) - 2 * b * m - 4 * s * m * n =
      -(2 * (a + 2 * s * m) * n) - 2 * b * m := by ring

end Bgs.NativeMicroscopicDysonDualFinite

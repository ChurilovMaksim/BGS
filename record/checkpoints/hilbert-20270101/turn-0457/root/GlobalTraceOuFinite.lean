import Std
/-!
Elementary integral kernels for exact endpoint inversion, covariance preservation,
and adaptive rotation. The analytic stochastic limit is outside this file.
-/
namespace Bgs.GlobalTraceOuFinite
theorem endpointInversion (x m f : Int) :
    (x + m - f) - m + f = x := by omega
theorem endpointShift (x m f : Int) :
    x + m - f + f - m = x := by omega
theorem exactCyclicRotation (n a b c : Nat) :
    ((a+b)%n+c)%n = (a+b+c)%n := by
  calc
    ((a+b)%n+c)%n = (((a+b)%n)%n+c%n)%n := Nat.add_mod _ _ _
    _ = ((a+b)%n+c%n)%n := by rw [Nat.mod_mod]
    _ = (a+b+c)%n := (Nat.add_mod _ _ _).symm
-- Cleared covariance identity with a positive integer denominator.
def keepVariance (n m k : Nat) : Bool :=
    decide (m ≤ n) &&
    decide (k*m*m + k*(n*n-m*m) = k*n*n)
set_option maxHeartbeats 0 in
theorem covarianceFinite :
    ((List.range 21).map (fun n => (List.range (n+1)).all
      (fun m => (List.range 11).all (fun k => keepVariance n m k)))).all id = true := by decide
end Bgs.GlobalTraceOuFinite

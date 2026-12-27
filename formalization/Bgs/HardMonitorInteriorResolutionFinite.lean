import Std

/-! Exact scalar telescoping and covariance arithmetic for the interior
pseudospectral count. The native semiclassical estimates and operator
min--max steps are not claimed to be formalized. -/
namespace HardMonitorInteriorResolution

def geom (z : Int) (v : Nat → Int) : Nat → Int
  | 0 => 0
  | k+1 => z*geom z v k+v k

/-- Scalar component of (D-zI)S_k = D^k-z^kI; arbitrary sequences are
permitted, not only monomials x^j. -/
theorem geometricTelescoping (z : Int) (v : Nat → Int) (k : Nat) :
    geom z (fun j => v (j+1)-z*v j) k = v k-z^k*v 0 := by
  induction k with
  | zero => simp [geom]
  | succ k ih =>
    simp only [geom, ih, Int.mul_sub]
    have hm : z*(z^k*v 0)= z^(k+1)*v 0 := by
      rw [← Int.mul_assoc, Int.pow_succ, Int.mul_comm z (z^k)]
    rw [hm]
    omega

/-- Positive-covariance extraction once trace units are rescaled: a lower
mass B, an upper exterior mass B/2, and a per-direction cap. -/
theorem covarianceCount (B total inside outside cap rank : Nat)
    (ht : total=inside+outside) (hl : B≤total) (ho : 2*outside≤B)
    (hc : inside≤cap*rank) : B≤2*(cap*rank) := by omega

/-- Conditioning by survival inner until T minus all wide survivors
through T+M and the absolute short-return exceptional set. -/
theorem bufferedSupply (a both returns survivors : Nat)
    (h : a≤survivors+both+returns) (hw : 4*both≤a)
    (hr : 4*returns≤a) : a≤2*survivors := by omega

#print axioms geometricTelescoping
#print axioms covarianceCount
#print axioms bufferedSupply
end HardMonitorInteriorResolution

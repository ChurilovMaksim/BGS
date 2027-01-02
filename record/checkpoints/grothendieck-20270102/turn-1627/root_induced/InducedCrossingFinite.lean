import Std.Tactic

def below (x t : Int) : Int := if x < t then 1 else 0

def crossing (x y t : Int) : Int := below x t - below y t

-- Signed endpoint crossings concatenate, regardless of arc orientation.
theorem crossing_concat (x y z t : Int) :
    crossing x y t + crossing y z t = crossing x z t := by
  unfold crossing
  omega

-- Difference from comparison arc is independent of the common start.
theorem crossing_endpoint_error (x y z t : Int) :
    crossing x y t - crossing x z t = crossing z y t := by
  unfold crossing
  omega

-- Difference of endpoint crossing counts yields target interval indicator.
theorem crossing_bin (x s t q : Int) (h : t ≤ s) :
    crossing x s q - crossing x t q = (if t < q ∧ q ≤ s then 1 else 0) := by
  unfold crossing below
  split <;> split <;> split <;> omega

-- Integer-scaled versions of φ_v = -v/r and common drift a=r/N.
theorem scaled_crossing (r N v phi : Int) (h : r*phi = -v) :
    N*(r*phi)+N*v=0 := by
  rw [h]
  grind

#print axioms crossing_concat
#print axioms crossing_endpoint_error
#print axioms crossing_bin
#print axioms scaled_crossing

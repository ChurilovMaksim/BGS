import Lean

/-! Exact finite arithmetic of the exterior W6 prefix. The analytic primitive
estimates, stochastic heat and infinite limits are not asserted in Lean. -/
namespace Bgs.ExteriorW6Prefix

def Vel (u : Nat → Int) (n : Nat) : Int := u (n+1) - u n

-- A genuine finite double telescoping theorem, not a numerical guard.
def sumV (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => sumV f n + f n

theorem telescopeVel (u : Nat → Int) (n : Nat) :
    sumV (Vel u) n = u n - u 0 := by
  induction n with
  | zero => simp [sumV]
  | succ n ih =>
    simp only [sumV, ih, Vel]
    omega

def acc (u : Nat → Int) (n : Nat) : Int :=
  sumV (fun j => sumV (fun i => Vel (Vel u) i) j) n

theorem inside (u : Nat → Int) (n : Nat) :
    sumV (fun i => Vel (Vel u) i) n = Vel u n - Vel u 0 :=
  telescopeVel (Vel u) n

theorem double_telescope (u : Nat → Int) (n : Nat) :
    acc u n = u n - u 0 - (n:Int) * Vel u 0 := by
  induction n with
  | zero => simp [acc, sumV]
  | succ n ih =>
    change acc u n + sumV (fun i => Vel (Vel u) i) n =
      u (n+1) - u 0 - ((n+1:Nat):Int) * Vel u 0
    rw [ih, inside]
    simp only [Int.natCast_succ, Int.add_mul, Int.one_mul, Vel]
    omega

theorem zero_mode_prefix (m c h : Int) :
    m + h - (m*c+(h-m*c)) = m := by omega

theorem signed_prefix_split (m b r j br rr jj : Int)
    (hb : b = r+j) (hr : br = rr+jj) :
    m+b-br=(m+r-rr)+(j-jj) := by omega

theorem finite_green_cap (k m : Int) : min k m ≤ k := by omega

theorem band_degree_mass (p n k : Int)
    (h : 5*p ≤ 4*k) (h2 : k ≤ n) : 5*p ≤ 4*n := by omega

theorem ratio_error_sign (b r : Int) (h : 0 ≤ b) (h' : 10*b ≤ r) :
    -10*r ≤ 10*(b-r) ∧ 10*(b-r) ≤ -9*r := by omega

theorem conditional_upper_negative (j h : Int) (h1 : j ≤ h) (h2 : h<0) :
    j<0 := by omega

theorem positive_part_comparison (f c p : Int) (hp : 0≤p) (h : f≤c+p) :
    max (f-c) 0 ≤ p := by omega

theorem single_site_lower_clear (m b w t : Int)
    (h : 0≤b) (hm : m ≥ w*t*t) :
    m+b ≥ w*t*t := by omega

theorem canonical_reference : 4*3-8=4 := by decide
theorem canonical_negative_threshold : 64*3=48*4 := by decide
theorem canonical_height_ten (z : Int) (h : 375*z≤ -4*125+48) :
    375*z≤ -452 := by omega
theorem canonical_post_range (m n : Int) (h : 5*n ≤ 4*m) (hn : 0<n) :
    n<m := by omega

#print axioms telescopeVel
#print axioms inside
#print axioms double_telescope
#print axioms zero_mode_prefix
#print axioms signed_prefix_split
#print axioms finite_green_cap
#print axioms band_degree_mass
#print axioms ratio_error_sign
#print axioms conditional_upper_negative
#print axioms positive_part_comparison
#print axioms single_site_lower_clear
#print axioms canonical_reference
#print axioms canonical_negative_threshold
#print axioms canonical_height_ten
#print axioms canonical_post_range
end Bgs.ExteriorW6Prefix

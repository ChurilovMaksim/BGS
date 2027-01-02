import Std
/-! Exact kernel signs, labelled four-shift arithmetic, rational moment
budgets and the literal bounded-test separation. Not a formalization of
point-process convergence, arithmetic transport, or the infinite DPP. -/
namespace Bgs.ColdPacket
theorem large_compressed_shift_zero (n k t : Int) (hk : 0 ≤ k) (ht : n ≤ t) :
    ¬ (0 ≤ k+t ∧ k+t<n) := by omega
theorem paired_shifts (a b c d : Int) (h : a+c=b+d) :
    a-b=d-c ∧ a-d=b-c := by omega
theorem large_positive_pair_killed (n a b : Int) (hn : 0≤n) (ha : n≤a) (hb : n≤b) :
    n≤a+b := by omega
theorem balanced_kernel_nonpositive (n h : Int) (hn : 2*h≤n) (hh : 0≤h) :
    n-2*max 0 (n-h)≤0 := by omega
theorem balanced_kernel_strict (n h : Int) (hn : 2*h<n) (hh : 0≤h) :
    n-2*max 0 (n-h)<0 := by omega
theorem folded_covariance (v a b : Int) :
    v*(a-b)+v*(a-b) = 2*v*a-2*v*b := by grind
theorem squared_cubic (x : Int) :
    (4-6*x^2+3*x^3)^2 = 16-48*x^2+24*x^3+36*x^4-36*x^5+9*x^6 := by grind
-- Positive denominators are cleared in the seven rational certificates below.
theorem scaled_integrals : -4*(151:Int)*2+2*103 = -167*6 := by decide
theorem sine_fourth : 2*(8:Int)^2*35-167*3=3979 := by decide
theorem gaussian_gap : (167:Int)*9*200-896*105>105*9*200 := by decide
theorem top_packet_margin : (40:Int)*336*11>4*41*41*20 := by decide
theorem reference_upper : (3979:Int)<13*315 := by decide
theorem literal_lower :
    (256:Int)*41*7*10000-1024*5*7*10000-256*14*22*41*41>16*5*41*7*10000 := by decide
theorem largest_layer_count (m : Nat) : 41*m-8*(5*m)=m := by omega
#print axioms large_compressed_shift_zero
#print axioms paired_shifts
#print axioms large_positive_pair_killed
#print axioms balanced_kernel_nonpositive
#print axioms balanced_kernel_strict
#print axioms folded_covariance
#print axioms squared_cubic
#print axioms scaled_integrals
#print axioms sine_fourth
#print axioms gaussian_gap
#print axioms top_packet_margin
#print axioms reference_upper
#print axioms literal_lower
#print axioms largest_layer_count
end Bgs.ColdPacket

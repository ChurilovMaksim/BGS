import Std
namespace Bgs.CentralMarkGuard

theorem crossed_gap_partition (k b j gap : Int)
    (lo : j+gap ≤ b) (hi : j+gap ≤ k-b) :
    gap ≤ b-j ∧ gap ≤ k-b-j ∧
      (b-j)+j+(k-b-j)=k-j := by omega

theorem odd_central_clock (b k d p : Nat)
    (h : k=2*b+1) (rep : k=p*d) (proper : 2 ≤ p) :
    3*d ≤ k := by
  by_cases hp : p=2
  · rw [hp] at rep
    omega
  · have hh : 3≤p := by omega
    rw [rep]
    exact Nat.mul_le_mul_right d hh

theorem centered_return_star (N b m : Nat)
    (h : 7*b=6*N) (hm : m=2*b) :
    7*m=12*N ∧ m+1=2*b+1 := by omega

end Bgs.CentralMarkGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.CentralMarkGuard.crossed_gap_partition
#print axioms Bgs.CentralMarkGuard.odd_central_clock
#print axioms Bgs.CentralMarkGuard.centered_return_star

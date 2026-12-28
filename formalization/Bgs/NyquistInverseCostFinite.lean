import Std
/-! Finite occupancy and tail charge kernels only, not a formalization of
vector interpolation, periodized form factors, or native asymptotics. -/
namespace BGS.NyquistInverseCostFinite
theorem high_bin_squares (n : Nat) (h : 10 ≤ n) : n*n ≤ 4*((n-5)*(n-5)) := by
  have hh : n ≤ 2*(n-5) := by omega
  calc
    n*n ≤ (2*(n-5))*(2*(n-5)) := Nat.mul_le_mul hh hh
    _ = 4*((n-5)*(n-5)) := by grind
/-- If a total exceeds twice its upper bound on low-bin mass, at least
half the actual mass lies in high bins, including on the unwrapped cycle. -/
theorem high_bins_pay (s low high r : Nat)
    (hs : s=low+high) (hl : low≤9*(r+1)) (hw : 20*(r+1)<s) : s≤2*high := by omega
theorem gap_count (n short long : Nat)
    (hn : 10≤n) (h : n-1=short+long) (hl : long≤4) : n-5≤short := by omega
/-- Per-bin normalized charge sums transfer without a worst-bin assumption. -/
theorem charge_sum (xs : List (Nat×Nat)) (h : ∀ p ∈ xs, p.1≤p.2) :
    (xs.map Prod.fst).sum ≤ (xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons p xs ih =>
    simp only [List.map_cons,List.sum_cons]
    exact Nat.add_le_add (h p (List.Mem.head xs))
      (ih (fun u hu => h u (List.Mem.tail p hu)))
end BGS.NyquistInverseCostFinite
#print axioms BGS.NyquistInverseCostFinite.high_bin_squares
#print axioms BGS.NyquistInverseCostFinite.high_bins_pay
#print axioms BGS.NyquistInverseCostFinite.gap_count
#print axioms BGS.NyquistInverseCostFinite.charge_sum

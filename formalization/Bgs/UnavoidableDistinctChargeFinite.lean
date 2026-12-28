import Init
namespace Bgs.NativeUnavoidableDistinctCharge

theorem repeatedRemoval (total bad target : Nat)
    (ht : 2*target ≤ total) (hb : bad ≤ target) :
    target ≤ total - bad := by omega

theorem signedArcWidth (x y b w : Int) (hw : 0 ≤ w)
    (hx : b ≤ x ∧ x ≤ b+w) (hy : b ≤ y ∧ y ≤ b+w) :
    -w ≤ x-y ∧ x-y ≤ w := by omega

theorem normalizedPower (N k : Nat) (hk : k ≥ 1) :
    N^(2*k-1) = N^k * N^(k-1) := by
  have he : 2*k-1 = k+(k-1) := by omega
  rw [he, Nat.pow_add]

end Bgs.NativeUnavoidableDistinctCharge

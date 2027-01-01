import Std
namespace Bgs.MulticopyBinaryChargeFinite

def encode : List Bool → Nat
  | [] => 0
  | b::bs => (if b then 1 else 0)+2*encode bs

theorem binary_decode (xs ys : List Bool) (hl : xs.length = ys.length)
    (h : encode xs = encode ys) : xs = ys := by
  induction xs generalizing ys with
  | nil => cases ys <;> simp_all
  | cons x xs ih =>
    cases ys with
    | nil => simp at hl
    | cons y ys =>
      simp only [List.length_cons, Nat.succ.injEq] at hl
      cases x <;> cases y <;> simp [encode] at h
      · have ht : encode xs = encode ys := by omega
        simp [ih ys hl ht]
      · omega
      · omega
      · have ht : encode xs = encode ys := by omega
        simp [ih ys hl ht]

theorem charge_total_zero (s : Int) : s-s=0 := by omega

theorem partial_cyclic_degree (n b k : Nat) :
  n^k-n+b = (n^k-n)+b := rfl

theorem full_cyclic_degree (n k : Nat) (hn : n ≤ n^k) :
  n^k-n+n=n^k := by omega

end Bgs.MulticopyBinaryChargeFinite

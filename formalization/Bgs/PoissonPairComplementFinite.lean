import Lean
theorem complement_admissible (N d j k : Int)
    (hj : 0 ≤ j) (hk : 0 ≤ k) (hjn : j < N) (hkn : k < N)
    (hjd : j < d) (hkd : k < d) :
    let Q := N+d-1-j-k
    0 < Q ∧ 0 ≤ N-1-k ∧ N-1-k < N ∧ N-1-k < Q ∧
    0 ≤ N-1-j ∧ N-1-j < N ∧ N-1-j < Q := by
  dsimp
  omega
theorem complement_involutive (N d j k : Int) :
    let Q := N+d-1-j-k
    let J := N-1-k
    let K := N-1-j
    N+Q-1-J-K = d ∧ N-1-K = j ∧ N-1-J = k := by
  dsimp
  omega
theorem charge_lower_small (L d l m : Int) (hd : d ≤ 2*L+1)
    (hl : L < l+d) (hm : L < m+d) : 0 < l+m+d := by omega
theorem charge_lower_large (L d l m : Int) (hd : 2*L+1 ≤ d)
    (hl : -L ≤ l) (hm : -L ≤ m) : 0 < l+m+d := by omega
theorem quotient_range (L d l : Int) (hl1 : -L ≤ l) (hl2 : l ≤ L)
    (h : L < l+d) : 0 ≤ L-l ∧ L-l < 2*L+1 ∧ L-l < d
      ∧ l+d+L-(2*L+1) = d-1-(L-l) := by omega
theorem shell_lower (N d j k : Int)
    (hj : j < N) (hk : k < N) : d-N+1 ≤ N+d-1-j-k := by omega
theorem seam_fixed (N d j k : Int) :
    N+d-1-j-k = d ↔ j+k = N-1 := by omega
theorem haar_diagonal_preserved (N j k : Int) :
    N-1-k = N-1-j ↔ j=k := by omega

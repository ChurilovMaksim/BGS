import Lean
theorem inward_shift_duplicate (N d i k : Int)
    (hi : N ≤ i+d) (hk : k < N) : k-d ≠ i := by omega
theorem two_clock_recovery (i j u v : Int)
    (hij : i < j) (hn : u+v = i+j) :
    let M := u-i
    let n := u-j
    n < M ∧ M = j-v ∧ n = i-v ∧ M-n=j-i := by
  dsimp
  omega
theorem two_clock_inverse (i M n : Int) :
    let j := i+M-n
    let u := i+M
    let v := i-n
    u+v=i+j ∧ u-i=M ∧ u-j=n := by
  dsimp
  omega
theorem two_shift_rate (m n i j : Int)
    (h : n=m+i-j) :
    (i+m)^2 + (j-m)^2 - i^2 - j^2 = 2*m*n := by
  grind

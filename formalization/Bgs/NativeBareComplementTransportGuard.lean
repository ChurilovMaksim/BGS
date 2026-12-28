import Lean

/-! BGS-TRACE-748. Finite/arithmetic interface guards on ranks, the
    Fejér multiplier, and the 44 literal canonical-band inequalities.
    No formalization of Egorov, the physical spectral measure, G1, or its
    limiting signed primitive complement. -/
namespace Bgs.NativeBareComplementTransportGuard

/-- In the split free clock, a length 3·7^h cycle contributes to
    exactly the indices divisible by 7^(n-1-h).  There are two cycles
    at each depth, and the fixed site contributes at index zero. -/
private def bareRank (n s : Nat) : Nat :=
  (if s = 0 then 1 else 0) +
    2 * ((List.range n).filter (fun h => s % (7 ^ (n - 1 - h)) == 0)).length

private def rankGuard (n : Nat) : Bool :=
  let N := 7 ^ n
  let ranks := (List.range (3 * 7 ^ (n-1))).map (bareRank n)
  ranks.sum == N && ranks.max? == some (2*n+1) &&
    3 * (ranks.map (fun d => d*d)).sum + 5 == 8*N &&
    3 * (ranks.map (fun d => d*d*d)).sum + 23 + 30*n == 26*N

theorem firstFourRankTables :
    ((List.range 4).map (fun h => h+1)).all rankGuard = true := by decide +kernel

/-- The two moment identities propagate under adjoining the new cycles;
    subtraction of the ten fixed units is written as an addition. -/
theorem rankSteps (n N s c s' c' : Nat)
    (hs : 3*s+5 = 8*N) (hc : 3*c+23+30*n = 26*N)
    (hs' : s' = s+16*N) (hc' : c'+10 = c+52*N) :
    3*s'+5 = 8*(7*N) ∧ 3*c'+23+30*(n+1) = 26*(7*N) := by
  omega

/-- Cleared Fejér coefficient at every included positive/negative
    lag with |j|=d≤2N, for order 4N. -/
theorem halfWeight (N d : Nat) (h : d ≤ 2*N) :
    2*N ≤ 4*N-d := by omega

/-- The nonnegative slack in the scalar matching endpoint bound
    2xy≤x²+y² when y=x+d. -/
theorem endpointSlack (x d : Nat) :
    x*(x+d)+x*(x+d)+d*d = x*x+(x+d)*(x+d) := by
  simp [Nat.mul_add, Nat.add_comm, Nat.add_left_comm,
    Nat.add_assoc, Nat.mul_comm]

/-- The displayed conservative lower for eta is strictly greater than
    27/4 after clearing 50²·9N⁴. The positive numerator is checked
    separately so natural subtraction cannot mask a sign. -/
private def finiteMargin (n : Nat) : Bool :=
  let N := 7 ^ n
  (10000*N^2 < 57*10^80) && (175*N^2 < 10^80) &&
    (32*N + 24 < 8*N^3) &&
    (27*50^2*9*N^4 < 4*49^2*(8*N-5)*(8*N^3-32*N-24))

theorem literalCanonicalMargins :
    ((List.range 44).map (fun h => h+3)).all finiteMargin = true := by
  decide

-- Just the subtraction once V<9/4 and eta>27/4 have been supplied.
example : (9:Int)-27 = 4*(-9)/2 := by decide

#print axioms literalCanonicalMargins

end Bgs.NativeBareComplementTransportGuard

#print axioms Bgs.NativeBareComplementTransportGuard.firstFourRankTables

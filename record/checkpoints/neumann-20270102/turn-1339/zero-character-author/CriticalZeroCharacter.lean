import Std.Tactic
namespace CriticalZeroCharacter
private def traceC : Nat → Nat
  | 0 => 2
  | 1 => 6
  | n+2 => 6*traceC (n+1)-traceC n
private def trPair (n : Nat) : Nat × Nat := Nat.rec (2,6) (fun _ q => (q.2,6*q.2-q.1)) n
private def N : Nat := 41^49
private def den : Nat := 10^80
/-- λ^(205)+λ^(-205) < N² < λ^(207)+λ^(-207)−1; a strict round-to-nearest certificate. -/
theorem true_nearest_clock : (trPair 205).1<N*N ∧ N*N+1<(trPair 207).1 := by decide +kernel
theorem true_magnitude : 10626*den < 100000*N ∧ 100000*N<10628*den := by decide +kernel
theorem last_real_Planck_window : 435*den<100*41^50 := by decide +kernel
theorem true_radical : 206%5=1 := by decide
theorem exp_cap : 117*206*N<2600*den := by decide +kernel
/-- 192·3^26/N + 10^29·207/den·(1+N/den) < 23/10^50. -/
theorem actual_marked_trace_cap : (192*3^26*den^2 + 10^29*207*N*(den+N))*10^50 < 23*N*den^2 := by decide +kernel
theorem normalized_square_cap : N*23^2*10^20<57*(10^50)^2 := by decide +kernel
theorem endpoint_range : 20*584*30+584*190 < 20*100000 := by decide
theorem round_never_uses_half_period_depth : 5∣205 ∧ ¬(5∣206) := by decide
theorem geometry_remainder_guard : 64*10^8+10^24<10^29 := by decide +kernel
theorem actual_bare_window_alone_not_claim : ¬(435≤106) := by decide
#print axioms true_nearest_clock
#print axioms true_magnitude
#print axioms last_real_Planck_window
#print axioms true_radical
#print axioms exp_cap
#print axioms actual_marked_trace_cap
#print axioms normalized_square_cap
#print axioms endpoint_range
#print axioms round_never_uses_half_period_depth
#print axioms geometry_remainder_guard
#print axioms actual_bare_window_alone_not_claim
end CriticalZeroCharacter

import Std
/-! Exact finite/log-rate algebra only. Analytic pressure, chart estimates and Gibbs normal approximation are not formalized here. -/
namespace Bgs.CriticalAperturePressure
/-- Integer-scaled tilt law, checked for arbitrary signed block logarithms. -/
theorem tilt_identity (B Q S R L : Int) :
  -(3*B*S+B*R) = -(3*B-2*Q)*L -2*Q*S-B*R-(3*B-2*Q)*(S-L) := by grind
theorem high_tail_rate (B Q : Int) : 199*B-(150*B-100*Q) = 49*B+100*Q := by omega
theorem high_tail_strict (B Q : Int) (b : 0 < B) (q : 0 < Q) : 0 < 199*B-(150*B-100*Q) := by omega
theorem beta_one_frozen (Q D : Int) (h0 : 0 < D) (h1 : Q < D) : 0 < 3*D-2*Q := by omega
theorem beta_two_frozen (Q D : Int) (h0 : 0 < D) (h1 : Q < D) : 0 < 3*D-Q := by omega
theorem beta_gluing (B Q : Int) (h : 3*B=2*Q) : 3*B-2*Q=0 := by omega
theorem chernoff_first (h pHalf pQ qH : Int) :
  2*pHalf+2*pQ+2*qH-3*h = -(h-2*pHalf)-2*(h-qH-pQ) := by omega
theorem chernoff_second (h pQ qH : Int) : pQ+qH-3*h = -2*h-(h-qH-pQ) := by omega
theorem smooth_join_curvature (V B : Int) (h : V>0) : (9*V+B)-B>0 := by omega
theorem first_and_cross_separate (a b : Int) : (a+b)*(a+b) = a*a+b*b+2*a*b := by grind
theorem canonical_graph_spare (c z : Int) (h : z<c) : 1 + (1+z) - (2+c) < 0 := by omega
theorem bare_rounded_support (L H t P : Int) (h : H*t-L=P) : H*t-L-P=0 := by omega
theorem pair_boundary_error (n : Int) (hn : 10^6 ≤ n) : 199*3 < 99*(17*10^4-1) ∧ n>10^5 := by omega
#print axioms tilt_identity
#print axioms high_tail_rate
#print axioms high_tail_strict
#print axioms beta_one_frozen
#print axioms beta_two_frozen
#print axioms beta_gluing
#print axioms chernoff_first
#print axioms chernoff_second
#print axioms smooth_join_curvature
#print axioms first_and_cross_separate
#print axioms canonical_graph_spare
#print axioms bare_rounded_support
#print axioms pair_boundary_error
end Bgs.CriticalAperturePressure

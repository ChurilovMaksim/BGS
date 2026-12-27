import Std.Tactic

/-! Exact integer kernels for arbitrary narrow-mask twist gauges.
The Taylor cutoff error, Weyl matrix identity and norm bounds are analytic
ingredients in the proof, not formalized here. -/
namespace Bgs.ArbitraryMaskTwistGaugeFinite

theorem aliasUnique (N : Nat) (q q' : Int) (_hN : N>0)
    (h : ((N:Int)*(q-q')).natAbs < N) : q=q' := by
  by_cases he : q=q'
  · exact he
  · have hz : 1 ≤ (q-q').natAbs := by omega
    have hnorm : ((N:Int)*(q-q')).natAbs = N*(q-q').natAbs := by
      rw [Int.natAbs_mul]; simp
    rw [hnorm] at h
    have hp := Nat.mul_le_mul_left N hz
    simp at hp
    omega

theorem exactDot (a b c d s t u v q q' N : Int)
    (h1 : u=c-3*a-2*b+N*q)
    (h2 : v=d-4*a-3*b+N*q') :
    u*s+v*t = c*s+d*t-a*(3*s+4*t)-b*(2*s+3*t)+N*(q*s+q'*t) := by
  rw [h1,h2]
  grind

/-- After changing the two common cell lifts by integer N multiples, the
individual edge residual changes by T times the input lift minus the output.
For a half-character the parity shift is the telescoping input-output parity. -/
theorem parityShift (q a b c : Int) :
    (q+3*a+2*b-c)%2 = (q+a-c)%2 := by omega

theorem closedTwoParity (q1 q2 a b c d : Int) :
    ((q1+3*a+2*b-c)+(q2+3*c+2*d-a))%2=(q1+q2)%2 := by omega

theorem exactRadiusGuard :
   16*10^77+1170 < 10^80 := by decide

#print axioms aliasUnique
#print axioms exactDot
#print axioms parityShift
#print axioms closedTwoParity
#print axioms exactRadiusGuard
end Bgs.ArbitraryMaskTwistGaugeFinite

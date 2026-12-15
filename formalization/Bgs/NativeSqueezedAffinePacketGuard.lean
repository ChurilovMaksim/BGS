import Lean

/-! Exact alias algebra and finite mod-two guard only. No analytic
Gaussian, Poisson identity, packet estimate, or trace limit formalized. -/
namespace BGS.NativeSqueezedAffinePacketGuard

theorem alias_phase (a b k n N : Int) :
    a*b - (a-k*N)*(b+n*N) = N*(-a*n+k*b+k*n*N) := by
  grind

theorem alias_sign_difference_even (a b k n N : Int) :
    (-a*n+k*b+k*n*N) - (a*n+k*b+k*n*N) = -2*(a*n) := by
  rw [Int.neg_mul]
  omega

def recenteringCheck : Bool :=
  ([0, 1] : List Nat).all fun a =>
  ([0, 1] : List Nat).all fun b =>
  ([0, 1] : List Nat).all fun c =>
  ([0, 1] : List Nat).all fun d =>
  if (a*d+b*c) % 2 == 1 then
    ([0, 1] : List Nat).all fun x =>
    ([0, 1] : List Nat).all fun y =>
    ( (a*x+b*y)*(c*x+d*y) ) % 2 == (x*y+a*c*x+b*d*y) % 2
  else true

theorem affine_recentering_mod_two : recenteringCheck = true := by decide

end BGS.NativeSqueezedAffinePacketGuard

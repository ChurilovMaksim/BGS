import Std
/-! Narrow checks of cyclic directed clock charges, label diagonal and a chiral Fourier witness. -/
namespace Bgs.OrientedCrossPulseRing

def finalTime (a : Int) : List Int → Int
  | [] => a
  | b::bs => finalTime b bs

def chainCharge (a : Int) : List Int → Int
  | [] => 0
  | b::bs => b-a+chainCharge b bs

theorem directedChainSum (a : Int) (xs : List Int) : chainCharge a xs=finalTime a xs-a := by
  induction xs generalizing a with
  | nil => simp [chainCharge, finalTime]
  | cons b bs ih =>
    rw [chainCharge, finalTime, ih]
    omega

theorem closedTransfer (a : Int) (xs : List Int) :
    chainCharge a xs+(a-finalTime a xs)=0 := by rw [directedChainSum]; omega

theorem splitLabelDiagonal (n : Nat) : n+n*(n-1)=n*n := by
  cases n with
  | zero => decide
  | succ k => simp [Nat.mul_succ, Nat.add_comm]

def cmul (a b : Int × Int) : Int × Int :=
  (a.1*b.1-a.2*b.2,a.1*b.2+a.2*b.1)
def conj (a : Int × Int) : Int × Int := (a.1,-a.2)
theorem retainedOrientation : cmul (2,0) (cmul (1,1) (1,1))=(0,4) := by decide
theorem reflectedOrientation : cmul (2,0) (cmul (conj (1,1)) (conj (1,1)))=(0,-4) := by decide

end Bgs.OrientedCrossPulseRing
#print axioms Bgs.OrientedCrossPulseRing.directedChainSum
#print axioms Bgs.OrientedCrossPulseRing.closedTransfer
#print axioms Bgs.OrientedCrossPulseRing.splitLabelDiagonal
#print axioms Bgs.OrientedCrossPulseRing.retainedOrientation
#print axioms Bgs.OrientedCrossPulseRing.reflectedOrientation

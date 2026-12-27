import Std

/-! Exact finite exterior controls. The native dynamics, angle branch and
the asymptotic comparison are in the mathematical text, not this file. -/
namespace HardMonitorExteriorClock

/-- Chebyshev Cassini plus its three-term recurrence give the exact
dispersion at a rationally calibrated root after clearing denominators. -/
theorem calibratedDispersion (a b d t : Int) (hrec : d=t*b-a)
    (hcas : b^2-a*d=1) : d^2+b^2-t*b*d=1 := by grind

/-- Sum K clock losses with common lower bound in scaled integer units;
this is the finite inequality used to absorb an O(T^-3) quotient error. -/
theorem paddedDrop (f : Nat → Int) (n k : Nat) (c : Int)
    (h : ∀j<k, c≤f (n+j)-f (n+j+1)) :
    (k:Int)*c ≤ f n-f (n+k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h0 := ih (fun j hj => h j (by omega))
    have h1 := h k (by omega)
    simp only [Int.natCast_succ,Int.add_mul,Int.one_mul]
    rw [← Nat.add_assoc]
    omega

/-- At m=4 the terminal-normalized positive ground vector is proportional
to (64,112,132,119); the peak is not terminal. The three eigen-parameters
are r=476/305, s=256/305, cos(theta)=7/8. -/
theorem nonterminalPeak :
    (132:Nat)>119 ∧ (476:Nat)>305 ∧
    ((305:Int)^2+476^2)*64-476*305*112=256^2*64 ∧
    ((305:Int)^2+476^2)*112-476*305*(64+132)=256^2*112 ∧
    ((305:Int)^2+476^2)*132-476*305*(112+119)=256^2*132 ∧
    (476:Int)^2*119-476*305*132=256^2*119 := by decide

#print axioms calibratedDispersion
#print axioms paddedDrop
#print axioms nonterminalPeak
end HardMonitorExteriorClock

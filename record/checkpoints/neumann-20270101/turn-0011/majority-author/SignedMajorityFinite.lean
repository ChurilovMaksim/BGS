import Std
namespace BGS.SignedMajority

/-- Adding one further lossless-affinity copy cancels one more power of the near-diagonal error. -/
def harden (p : Int) : Nat → Int
 | 0 => 0
 | n+1 => 1-(1-harden p n)*(1-p)
theorem richardson_exact_residual (p : Int) (n : Nat) :
    1-harden p n=(1-p)^n := by
  induction n with
  | zero => simp [harden]
  | succ n ih => simp only [harden,Int.sub_sub_self,Int.pow_succ,ih]

theorem same_block_two_coords (m B lag₁ lag₂ start₁ start₂ : Int)
    (hb : B≤m) (hu : lag₂<lag₁+B)
    (hv : start₂<start₁+B) :
    lag₂-lag₁<m ∧ start₂-start₁<m := by omega

theorem near_start_long_common (l s d : Int) (k : s≤d) :
    l-d≤l-s := by omega

theorem exact_threshold_trunc (k active : Nat) (h₁ : k < active) (h₂ : active ≤ k) :
    False := by omega

theorem one_damper_rate_calendar : (4:Nat)*100>13 ∧ (1:Nat)*10000>100*20 := by decide
theorem full_target_margin_integer :
    (15:Nat)+600+1000<50000 := by decide

/-- A calibrated comparable half-clock upper uses BOTH bounds, and p+b, not p−b. -/
theorem midpoint_guard (p b e : Int) (hp : 2*p≤1763+e) (hb : 2*b≤ -1763+e) :
    p+b≤e := by omega
theorem strict_nonzero_source_overlap (m l : Int) (h : 2*l>m) : 0<2*l-m := by omega

def rep (a b : Int) : Int := a+b
theorem two_shore_sign_not_two_negative_copies :
 (([1,(-1: Int),-1].sum)=-1) ∧ (([1,(-1:Int)].sum)=0) := by decide

/-- Swap trace core in exact integer matrix components: double sum versus independent diagonal products. -/
def diag2 (A : Fin 2 → Fin 2 → Int) := A 0 0 + A 1 1
def mul2 (A B : Fin 2 → Fin 2 → Int) (i j : Fin 2) := A i 0*B 0 j + A i 1*B 1 j
theorem exact_two_copy_sewing (A B : Fin 2 → Fin 2 → Int) :
    diag2 (mul2 A B)= A 0 0*B 0 0+A 0 1*B 1 0+A 1 0*B 0 1+A 1 1*B 1 1 := by
    simp only [diag2,mul2];omega
def wire (i j : Fin 2) : Int := if i=j then 0 else 1
theorem independent_negative_trace_would_fail : diag2 (mul2 wire wire)=2 ∧ diag2 wire * diag2 wire=0 := by decide

/-- The nonautonomous benchmark for the common stationary line in finite block products. -/
def D (x : Int × Int) : Int × Int := (x.1,0)
def blk (q : Int) (x : Int × Int) : Int × Int := (x.1,q*x.2)
theorem independent_exact_bistochastic_complement (a b : Int) (x : Int × Int) :
    (blk a (blk b x)).2-(D x).2=a*((blk b x).2-(D x).2) := by simp [blk,D]

#print axioms richardson_exact_residual
#print axioms same_block_two_coords
#print axioms near_start_long_common
#print axioms exact_threshold_trunc
#print axioms one_damper_rate_calendar
#print axioms full_target_margin_integer
#print axioms midpoint_guard
#print axioms strict_nonzero_source_overlap
#print axioms two_shore_sign_not_two_negative_copies
#print axioms exact_two_copy_sewing
#print axioms independent_negative_trace_would_fail
#print axioms independent_exact_bistochastic_complement
end BGS.SignedMajority

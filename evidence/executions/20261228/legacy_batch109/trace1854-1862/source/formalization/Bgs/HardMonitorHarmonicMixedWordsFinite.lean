import Lean

/-! Finite signed-word and prefix-constraint kernels only. No native packet estimate,
  spectral-factor theorem or operator-norm Schwarz inequality is asserted here. -/
namespace Bgs.HardMonitorHarmonicMixedWordsFinite

def sign : Bool → Int | true => 1 | false => -1

def charge : List Bool → Int | [] => 0 | b::w => sign b + charge w

theorem chargeAppend (u v : List Bool) : charge (u++v) = charge u + charge v := by
  induction u with
  | nil => simp [charge]
  | cons b w ih => simp only [List.cons_append,charge,ih];omega

def adjWord : List Bool → List Bool | [] => [] | b::w => adjWord w ++ [!b]

theorem adjointCharge (w : List Bool) : charge (adjWord w) = -charge w := by
  induction w with
  | nil => rfl
  | cons b u ih =>
    simp only [adjWord,chargeAppend,charge,ih]
    cases b <;> simp [sign] <;> omega

theorem prefixChargeFloor (w : List Bool) : -(w.length:Int) ≤ charge w ∧ charge w ≤ w.length := by
  induction w with
  | nil => simp [charge]
  | cons b w ih =>
    cases b <;> simp only [charge,sign,List.length_cons,Int.natCast_succ] <;> omega

theorem guardWindow (m : Nat) : 2*(m/8) + 3*m/4 ≤ m := by omega

theorem guardedDate (m p ell j q : Int) (hp : -p≤q ∧ q≤p) (hj : 0≤j ∧ j<ell)
    (hm : 2*p+ell≤m) : 0 ≤ p+j+q ∧ p+j+q<m := by omega

theorem errorGrowsByLength (δ : Nat) (err : List Bool→Nat) (he : err []=0)
    (step : ∀ b w, err (b::w) ≤ err w+δ) (w : List Bool) :
    err w ≤ w.length*δ := by
  induction w with
  | nil => simp [he]
  | cons b w ih =>
    simpa [List.length_cons,Nat.succ_mul] using Nat.le_trans (step b w) (Nat.add_le_add_right ih δ)

def treeNodes : Nat→Nat | 0 => 0 | n+1 => 1+2*treeNodes n

theorem prefixTreeSize (n : Nat) : treeNodes n+1=2^n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [treeNodes,Nat.pow_succ]; omega

def act {X : Type} (f : Bool→X→X) : List Bool→X→X
  | [],x => x
  | b::w,x => f b (act f w x)

theorem exactPerturbedWordTree {X : Type} (f g : Bool→X→X) (x : X) (p : Nat)
    (h : ∀ b w, w.length<p → f b (act g w x)=g b (act g w x)) (w : List Bool) :
    w.length≤p → act f w x=act g w x := by
  induction w with
  | nil => intro _; rfl
  | cons b w ih =>
    intro hw
    simp only [List.length_cons] at hw
    simp only [act]
    rw [ih (by omega)]
    exact h b w (by omega)

theorem nonInvariantScalarLeak : (9/25:Rat) - (12/25)*(12/25) = 81/625 := by decide +kernel

#print axioms chargeAppend
#print axioms adjointCharge
#print axioms prefixChargeFloor
#print axioms guardWindow
#print axioms guardedDate
#print axioms errorGrowsByLength
#print axioms prefixTreeSize
#print axioms exactPerturbedWordTree
#print axioms nonInvariantScalarLeak
end Bgs.HardMonitorHarmonicMixedWordsFinite

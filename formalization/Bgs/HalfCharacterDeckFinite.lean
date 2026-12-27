import Std

/-! Finite residue/Walsh and scalar fold kernels for four genuine compatible
boundary characters. Analytic trace identities, finite Fourier relifts,
and Lindemann--Weierstrass specialization are proved in the mathematical text,
not asserted as formalized by these declarations. -/
namespace Bgs.HalfCharacterDeck
set_option maxHeartbeats 0

def labels : List Nat := [1,2,71,72,97,98,127,128]
def kappas : List Nat := [31,13,28,10]
def carriers (r : Nat) : List (Nat × Nat) :=
  (labels.flatMap fun j => kappas.map fun k => (j,k)).filter
    fun p => (p.1*p.2)%41 == r

theorem exclusive_carriers :
  carriers 18 = [(72,31)] ∧ carriers 4 = [(98,31)] ∧
  carriers 1 = [(127,31)] ∧ carriers 14 = [(97,31)] := by decide

def coeff (e h : Int) (j : Nat) : Int :=
  match j with
  | 1 => 6*(1-e)*h
  | 2 => 100*e
  | 71 => 3*h
  | 72 => -50
  | 97 => 6*e*h
  | 98 => 900*e
  | 127 => 3*h
  | 128 => -50
  | _ => 0

def signs : List (Int × Int) := [(-1,-1),(-1,1),(1,-1),(1,1)]
def mark (a b j : Nat) : Int :=
  (signs.map fun p => p.1^a*p.2^b*coeff p.1 p.2 j).sum

theorem walsh_table :
  [[mark 0 0 72,mark 0 0 98,mark 0 0 127,mark 0 0 97],
   [mark 1 0 72,mark 1 0 98,mark 1 0 127,mark 1 0 97],
   [mark 0 1 72,mark 0 1 98,mark 0 1 127,mark 0 1 97],
   [mark 1 1 72,mark 1 1 98,mark 1 1 127,mark 1 1 97]] =
   [[-200,0,0,0],[0,3600,0,0],[0,0,12,0],[0,0,0,24]] := by decide

theorem walsh_inverse (a b c d : Rat)
    (h0 : a+b+c+d=0) (h1 : a+b-c-d=0)
    (h2 : a-b+c-d=0) (h3 : a-b-c+d=0) :
    a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by grind

def FL (z : Rat) : Rat := 16*z*(4*z-5)^2
def FR (z : Rat) : Rat := 16*z*(7-4*z)^2
def foldAt (c x : Rat) : Rat :=
  FL (c*(11+x)) + FL (c*(12+x)) + FR (c*(13+x)) + FR (c*(14+x))
def oddAt (c x : Rat) : Rat := foldAt c x - foldAt c (-x)

theorem odd_fold_third_difference (c x d : Rat) :
    oddAt c (x+3*d)-3*oddAt c (x+2*d)+3*oddAt c (x+d)-oddAt c x
      = 6*2048*c^3*d^3 := by
  unfold oddAt foldAt FL FR
  grind

theorem four_fold_samples_not_all_equal (x : Rat) :
    ¬ (oddAt (5/41) x = oddAt (5/41) (x+1/41) ∧
       oddAt (5/41) x = oddAt (5/41) (x+2*(1/41)) ∧
       oddAt (5/41) x = oddAt (5/41) (x+3*(1/41))) := by
  rintro ⟨h1,h2,h3⟩
  have h := odd_fold_third_difference (5/41) x (1/41)
  rw [← h3, ← h2, ← h1] at h
  grind

def fold41 (a : Nat) : Nat :=
  ((List.range 73).filter fun m => m%5 == a).foldl (fun s m =>
    s + m * (41 - (if 4*m ≥ 246 then 4*m-246 else 246-4*m))^2) 0

theorem first_tower_odd_fold : fold41 1 = 148550 ∧ fold41 4 = 133086 := by decide

end Bgs.HalfCharacterDeck
#print axioms Bgs.HalfCharacterDeck.exclusive_carriers
#print axioms Bgs.HalfCharacterDeck.walsh_table
#print axioms Bgs.HalfCharacterDeck.walsh_inverse
#print axioms Bgs.HalfCharacterDeck.four_fold_samples_not_all_equal
#print axioms Bgs.HalfCharacterDeck.first_tower_odd_fold

import Std
/-! Exact support of an integer cube and the quarter-lattice canonical endpoint.
    Neither the nonlinear inverse nor the native pressure asymptotic is postulated here. -/
namespace Bgs.W6SharpPhase

def mag (x : Int) : Int := if 0 ≤ x then x else -x
def choice (x : Int) : Int := if 0 ≤ x then 1 else -1

theorem cubeUpper (a s : Int) (lo : -1 ≤ s) (hi : s ≤ 1) :
    a*s ≤ mag a := by
  have hs : s = -1 ∨ s = 0 ∨ s = 1 := by omega
  rcases hs with h | h | h <;> subst s <;> simp [mag] <;> split <;> omega

theorem cubeAttain (a : Int) : a * choice a = mag a := by
  by_cases h : 0 ≤ a <;> simp [mag, choice, h]

def pairing : List (Int × Int) → Int
  | [] => 0
  | (a,s) :: tail => a*s+pairing tail

def support : List (Int × Int) → Int
  | [] => 0
  | (a,_) :: tail => mag a + support tail

theorem supportBound (xs : List (Int × Int))
    (bounds : ∀ t ∈ xs, -1 ≤ t.2 ∧ t.2 ≤ 1) : pairing xs ≤ support xs := by
  induction xs with
  | nil => simp [pairing,support]
  | cons t xs ih =>
    rcases t with ⟨a,s⟩
    have h := bounds (a,s) (by simp)
    exact Int.add_le_add (cubeUpper a s h.1 h.2) (ih (fun u hu => bounds u (by simp [hu])))

theorem supportRealized (xs : List (Int × Int)) :
    pairing (xs.map (fun t => (t.1,choice t.1))) = support xs := by
  induction xs with
  | nil => rfl
  | cons t xs ih =>
    rcases t with ⟨a,s⟩
    simp [pairing,support,cubeAttain,ih]

theorem quarterTail (N m j : Nat) (hj : m+j=7*N/4) :
    4*j+(7*N)%4 = 7*N-4*m := by omega

theorem oddResidue (N : Nat) (h : N%2 = 1) :
    (7*N)%4=1 ∨ (7*N)%4=3 := by omega

end Bgs.W6SharpPhase
#print axioms Bgs.W6SharpPhase.cubeAttain
#print axioms Bgs.W6SharpPhase.supportBound
#print axioms Bgs.W6SharpPhase.supportRealized
#print axioms Bgs.W6SharpPhase.quarterTail
#print axioms Bgs.W6SharpPhase.oddResidue

import Std
namespace HardMonitorJordanMixture
def lo : List Int → Int
  | [] => 0
  | e::s => min 0 (e+lo s)
def hi : List Int → Int
  | [] => 0
  | e::s => max 0 (e+hi s)
def net : List Int → Int
  | [] => 0
  | e::s => e+net s
def act (l : Int) : List Int → Int → Option Int
  | [], j => if 0≤j ∧ j<l then some j else none
  | e::s, j => if 0≤j ∧ j<l then act l s (j+e) else none

private theorem guardEquiv (j e a b l : Int) :
    (0 ≤ j + min 0 (e+a) ∧ j+max 0 (e+b)<l) ↔
      (0≤j ∧ j<l) ∧ (0≤j+e+a ∧ j+e+b<l) := by
  omega

theorem pathFormula (l j : Int) (s : List Int) :
  act l s j = if 0≤j+lo s ∧ j+hi s<l then some (j+net s) else none := by
  induction s generalizing j with
  | nil => simp [act,lo,hi,net]
  | cons e s ih =>
    have hg : (0≤j+lo (e::s) ∧ j+hi (e::s)<l) ↔
      (0≤j ∧ j<l) ∧ (0≤j+e+lo s ∧ j+e+hi s<l) := by
      exact guardEquiv j e (lo s) (hi s) l
    by_cases hj : 0≤j ∧ j<l
    · by_cases hk : 0≤j+e+lo s ∧ j+e+hi s<l
      · have ht := hg.mpr ⟨hj,hk⟩
        simp only [act, if_pos hj, ih, if_pos hk, if_pos ht, net]
        rw [Int.add_assoc]
      · have ht : ¬(0≤j+lo (e::s) ∧ j+hi (e::s)<l) :=
          fun hh => hk (hg.mp hh).2
        simp only [act, if_pos hj, ih, if_neg hk, if_neg ht]
    · have ht : ¬(0≤j+lo (e::s) ∧ j+hi (e::s)<l) :=
        fun hh => hj (hg.mp hh).1
      simp only [act, if_neg hj, if_neg ht]

/-- A diagonal matrix element occurs iff the walk closes and lies inside
the retained strip. Applying this to ±1 steps gives Jordan-word traces
by counting admissible interval starting sites. -/
theorem diagonalIff (l j : Int) (s : List Int) :
    act l s j = some j ↔ (net s=0 ∧ 0≤j+lo s ∧ j+hi s<l) := by
  rw [pathFormula]
  split <;> rename_i hh
  · simp only [Option.some.injEq]
    omega
  · simp_all
/-- An independent arithmetic check of the integer profile of the explicit
unit-radius tridiagonal matrix det(J-I)^*(J-I)=1 for every finite block. The spectral-root calculation is proved in the manuscript. -/
def triDet (x : Int) : Nat → Int
  | 0 => 1
  | 1 => 1-x
  | n+2 => (2-x)*triDet x (n+1)-triDet x n

theorem triDetAtZero : (n : Nat) → triDet 0 n = 1
  | 0 => rfl
  | 1 => rfl
  | n+2 => by simp only [triDet, triDetAtZero n, triDetAtZero (n+1)]; decide

#print axioms pathFormula
#print axioms diagonalIff
#print axioms triDetAtZero
end HardMonitorJordanMixture

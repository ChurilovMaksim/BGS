import Std

/-! Scoped algebraic kernels for two native finite-alphabet observation groups.
The full compact-group, arithmetic transcendence, and fixed-dimension density
theorem is not formalized here.  The bracket propagation below has no
primality assumption, and covers the two coordinate axes including their
potentially non-unit determinant tests. -/
namespace Bgs.NativeTwoObserverDensityFinite

def symp (a b c d : Int) : Int := a*d-b*c

theorem inverseCatPreserves (a b c d : Int) :
    symp (3*a-4*b) (-2*a+3*b) (3*c-4*d) (-2*c+3*d) = symp a b c d := by
  simp only [symp]; grind

theorem secondResidue (a d : Int) :
    symp (-4) 3 (3*a-4*d) (-2*a+3*d) = -a := by
  simp only [symp]; omega

theorem firstResidue (a d : Int) :
    symp 0 1 (3*a-4*d) (-2*a+3*d) = -3*a+4*d := by
  simp only [symp]; omega

/-- Fiber isolation once the two invertible residues have been decoded:
the true momentum stripe is within nine of each selected target. -/
theorem stripeIsolation (K d e n : Int) (hK : 11 ≤ K)
    (hd₁ : -8 ≤ d) (hd₂ : d ≤ 8) (he₁ : -1 ≤ e) (he₂ : e ≤ 1)
    (h : d-e = K*n) : d=e := by
  by_cases hn : n=0
  · simp [hn] at h; omega
  · by_cases hp : 0 < n
    · have h₁ : (1:Int) ≤ n := by omega
      have h₂ := Int.mul_le_mul_of_nonneg_left h₁ (show 0 ≤ K by omega)
      simp at h₂; omega
    · have h₁ : n ≤ (-1:Int) := by omega
      have h₂ := Int.mul_le_mul_of_nonneg_left h₁ (show 0 ≤ K by omega)
      simp at h₂; omega

/-- Abstract raw-Weyl bracket rule, expressing precisely the criterion
that the modular determinant be nonzero, not that it be a unit. -/
def BracketClosed (N : Int) (P : Int → Int → Prop) : Prop :=
  ∀ (a b c d : Int), P a b → P c d → (¬ N ∣ symp a b c d) → P (a+c) (b+d)

theorem rowOne (N : Int) (h₁ : ¬ N ∣ 1) (P : Int → Int → Prop)
    (closed : BracketClosed N P) (px : P 1 0) (py : P 0 1) :
    ∀ j : Nat, P (j:Int) 1 := by
  intro j
  induction j with
  | zero => simpa using py
  | succ j ih =>
    have h := closed 1 0 (j:Int) 1 px ih (by simpa [symp] using h₁)
    simpa [Int.natCast_succ, Int.add_comm] using h

theorem nonzeroColumn (N : Int) (h₁ : ¬ N ∣ 1) (P : Int → Int → Prop)
    (closed : BracketClosed N P) (px : P 1 0) (py : P 0 1) (pny : P 0 (-1))
    (j : Nat) (hj : ¬ N ∣ (j:Int)) : ∀ l : Nat, P (j:Int) (l:Int) := by
  intro l
  induction l with
  | zero =>
    have h := closed 0 (-1) (j:Int) 1 pny (rowOne N h₁ P closed px py j)
      (by simpa [symp] using hj)
    simpa using h
  | succ l ih =>
    have h := closed (j:Int) (l:Int) 0 1 ih py (by simpa [symp] using hj)
    simpa [Int.natCast_succ] using h

/-- Every nonidentity residue pair is obtained in a unimodular basis.
Use nonnegative centered or ordinary representatives with a nondivisible
coordinate.  In residue coordinates, x=1,y=0 includes the entire axis. -/
theorem allNonzeroLabels (N : Int) (h₁ : ¬ N ∣ 1) (P : Int → Int → Prop)
    (closed : BracketClosed N P) (px : P 1 0) (pnx : P (-1) 0)
    (py : P 0 1) (pny : P 0 (-1)) (j l : Nat)
    (hj : (j:Int)=0 ∨ ¬ N ∣ (j:Int))
    (h : ¬ N ∣ (j:Int) ∨ ¬ N ∣ (l:Int)) : P (j:Int) (l:Int) := by
  rcases hj with hj | hj
  · have hl : ¬ N ∣ (l:Int) := by
      rcases h with hk | hl
      · exact False.elim (hk (by simp [hj]))
      · exact hl
    have hc : P 1 (l:Int) := by
      simpa using nonzeroColumn N h₁ P closed px py pny 1 (by simpa using h₁) l
    have hz := closed 1 (l:Int) (-1) 0 hc pnx (by simpa [symp] using hl)
    simpa [hj] using hz
  · exact nonzeroColumn N h₁ P closed px py pny j hj l

end Bgs.NativeTwoObserverDensityFinite
#print axioms Bgs.NativeTwoObserverDensityFinite.stripeIsolation
#print axioms Bgs.NativeTwoObserverDensityFinite.allNonzeroLabels

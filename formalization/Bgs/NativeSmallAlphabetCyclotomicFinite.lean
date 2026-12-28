import Std

/-! Scoped integer/label kernels for the three-, five- and nine-letter
observations. The characteristic-two cyclotomic evaluation, Lie identification
and specialization of the physical kicked matrices are supplied by the
mathematical proof, not claimed formalized here. -/
namespace Bgs.NativeSmallAlphabetCyclotomicFinite

def score : List Int := [0,1,-1,6,-6,7,-7,8,-8]
def stripe (K d : Int) := score.filter (fun j => j%K==d%K)

theorem threeStripes : stripe 3 1=[1,7,-8] ∧ stripe 3 (-1)=[-1,-7,8] := by decide
theorem fiveStripes : stripe 5 0=[0] ∧ stripe 5 1=[1,6] ∧ stripe 5 (-1)=[-1,-6] := by decide
theorem nineStripes : stripe 9 0=[0] ∧ stripe 9 1=[1,-8] ∧ stripe 9 (-1)=[-1,8] := by decide

/-- Full-grid multiplicity at the minimal dimensions combines the two
four-times coefficients 2 and -1, not two opposite coefficients. -/
theorem fullGridAlias : (2:Int)+(-1)=1 := by decide

theorem noSmallWrap (N d n : Int) (hN : 15 ≤ N)
    (h₁ : -9 ≤ d) (h₂ : d ≤ 9) (hd : d≠0) : d≠N*n := by
  intro he
  by_cases hn : n=0
  · simp [hn] at he; exact hd he
  · by_cases hp : 0 < n
    · have h₃ : (1:Int) ≤ n := by omega
      have h₄ := Int.mul_le_mul_of_nonneg_left h₃ (show 0≤N by omega)
      simp at h₄; omega
    · have h₃ : n ≤ (-1:Int) := by omega
      have h₄ := Int.mul_le_mul_of_nonneg_left h₃ (show 0≤N by omega)
      simp at h₄; omega

/-- Cancellation of a factor of two modulo every odd integer, without a
primality or squarefreeness assumption. -/
theorem oddCancelTwo (h x : Int) (H : 2*h+1 ∣ 2*x) : 2*h+1 ∣ x := by
  obtain ⟨m, hm⟩ := H
  have he : 2*x = 2*(h*m)+m := by
    simpa [Int.add_mul,Int.mul_assoc] using hm
  obtain ⟨k, hk⟩ : (2:Int) ∣ m := ⟨m/2, by omega⟩
  refine ⟨k, ?_⟩
  have hh : 2*x=2*((2*h+1)*k) := by grind
  omega

/-- The characteristic-two leading monomial has exponent -16; multiplication
by 16 is injective on the odd residue labels (apply to j-k). -/
theorem oddCancelSixteen (h x : Int) (H : 2*h+1 ∣ 16*x) : 2*h+1 ∣ x := by
  have H8 : 2*h+1 ∣ 8*x := oddCancelTwo h (8*x) (by
    simpa [←Int.mul_assoc] using H)
  have H4 : 2*h+1 ∣ 4*x := oddCancelTwo h (4*x) (by
    simpa [←Int.mul_assoc] using H8)
  have H2 : 2*h+1 ∣ 2*x := oddCancelTwo h (2*x) (by
    simpa [←Int.mul_assoc] using H4)
  exact oddCancelTwo h x H2

theorem oddNotThirtyTwo (h : Int) (H : ¬ 2*h+1 ∣ 1) : ¬ 2*h+1 ∣ 32 := by
  intro h32
  have h16 : 2*h+1 ∣ 16 := oddCancelTwo h 16 (by simpa using h32)
  exact H (oddCancelSixteen h 1 (by simpa using h16))

/-- The two even raw coefficients disappear in the reduction modulo two.
This models the integer coefficient identity, not an even-prime kick. -/
theorem parityKernel (u v w : Int) : (2*u-2*v-w)%2=w%2 := by omega

end Bgs.NativeSmallAlphabetCyclotomicFinite
#print axioms Bgs.NativeSmallAlphabetCyclotomicFinite.oddCancelSixteen
#print axioms Bgs.NativeSmallAlphabetCyclotomicFinite.oddNotThirtyTwo
#print axioms Bgs.NativeSmallAlphabetCyclotomicFinite.noSmallWrap

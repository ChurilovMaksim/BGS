import Lean

/-! Finite algebraic kernels for the off-axis single-word phase-flow obstruction.
These do not formalize free Haar convergence, the sine process, or Bessel analysis. -/
namespace Bgs.NativeStaticHiddenCanonicalSidebandFinite

-- All clocks 5/4 <= m/n <= 7/4: only the carrier ell=-1 can reach the
-- planted triangular support of radius 1/8 at m/n+3*ell/2.
theorem unique_harmonic (m n ell : Int) (hn : 0<n) (lo : 5*n≤4*m)
    (hi : 4*m≤7*n) (left : -n<8*m+12*n*ell) (right : 8*m+12*n*ell<n) :
    ell = -1 := by
  by_cases h : 0≤ell
  · have hh := Int.mul_nonneg (a:=n) (b:=ell) (by omega) h
    grind
  · by_cases eq : ell = -1
    · exact eq
    · have h2 : 0≤ -ell-2 := by omega
      have hh := Int.mul_nonneg (a:=n) (b:=-ell-2) (by omega) h2
      grind

-- No unperturbed canonical frequency falls inside the planted support.
theorem original_fourier_gap (m n : Int) (hn : 0<n) (lo : 5*n≤4*m) : n<8*m := by omega

-- Finite population and common placement: a scalar rotation leaves a
-- norm square untouched and shifts only the phase of a bulk-cluster cross.
structure GQ where
  re : Rat
  im : Rat

def mul (x y : GQ) : GQ := ⟨x.re*y.re-x.im*y.im,x.im*y.re+x.re*y.im⟩
def normSq (x : GQ) : Rat := x.re*x.re+x.im*x.im

theorem norm_product (x y : GQ) : normSq (mul x y)=normSq x*normSq y := by
  cases x; cases y; simp only [normSq,mul]; grind

theorem rotate_invariance (x c : GQ) (h : normSq c=1) : normSq (mul x c)=normSq x := by
  rw [norm_product,h]; grind

theorem bulk_exceptional_expansion (x y : GQ) :
  normSq ⟨x.re+y.re,x.im+y.im⟩=normSq x+normSq y+2*(x.re*y.re+x.im*y.im) := by
  cases x; cases y; simp only [normSq]; grind

-- i^{-1} J_{-1}(t)=i J_1(t) for the sign convention in the paper.
theorem first_bessel_sign (b : Rat) : (mul ⟨0,-1⟩ ⟨-b,0⟩).im=b := by simp only [mul]; grind

theorem count_parity (N k : Nat) (h : k≤N) : (N-k)+k=N := by omega

-- A second small-label population need not be visible weakly even when its
-- coherent energy cost k^2 / N is order one, exemplified by N=s^2 here.
theorem square_root_population (s : Nat) : s*s=s^2 := by grind

-- Two partially covered tiles cost at most twice their maximal capacities.
theorem two_boundary_tiles (l p a b : Nat) (ha : a≤p+1) (hb : b≤p+1) :
 l+a+b≤l+2*(p+1) := by omega

end Bgs.NativeStaticHiddenCanonicalSidebandFinite
#print axioms Bgs.NativeStaticHiddenCanonicalSidebandFinite.unique_harmonic
#print axioms Bgs.NativeStaticHiddenCanonicalSidebandFinite.original_fourier_gap
#print axioms Bgs.NativeStaticHiddenCanonicalSidebandFinite.norm_product
#print axioms Bgs.NativeStaticHiddenCanonicalSidebandFinite.rotate_invariance
#print axioms Bgs.NativeStaticHiddenCanonicalSidebandFinite.bulk_exceptional_expansion
#print axioms Bgs.NativeStaticHiddenCanonicalSidebandFinite.first_bessel_sign
#print axioms Bgs.NativeStaticHiddenCanonicalSidebandFinite.count_parity
#print axioms Bgs.NativeStaticHiddenCanonicalSidebandFinite.square_root_population
#print axioms Bgs.NativeStaticHiddenCanonicalSidebandFinite.two_boundary_tiles

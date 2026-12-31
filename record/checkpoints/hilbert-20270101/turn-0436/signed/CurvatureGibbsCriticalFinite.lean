import Lean

/-! Finite algebra of the circular-Dyson curvature hierarchy and its optimal critical Gaussian comparison.
The path-conditioning, Gaussian concentration, Wick limits and asymptotic TV bounds are analytic, not Lean claims. -/
namespace Bgs.CurvatureGibbsCriticalFinite

def sm : Nat → (Nat → Rat) → Rat
 | 0,_ => 0
 | n+1,f => sm n f+f n

def m (n k : Nat) (f : Nat → Rat) : Rat := sm n (fun i => (f i)^k)

theorem fourthRow (n : Nat) (f : Nat → Rat) (v : Rat) :
 sm n (fun i => (v-f i)^4) = (n:Rat)*v^4-4*v^3*m n 1 f+6*v^2*m n 2 f-4*v*m n 3 f+m n 4 f := by
 induction n with
 | zero => simp only [m,sm]; grind
 | succ n ih => simp only [m,sm] at ih ⊢; push_cast; grind

theorem fourthGrid (n q : Nat) (f g : Nat → Rat) :
 sm q (fun j => sm n (fun i => (g j-f i)^4)) =
 (n:Rat)*m q 4 g-4*m q 3 g*m n 1 f+6*m q 2 g*m n 2 f-4*m q 1 g*m n 3 f+(q:Rat)*m n 4 f := by
 induction q with
 | zero => simp [m,sm]; grind
 | succ q ih =>
   have r:=fourthRow n f (g q)
   simp only [m,sm] at ih r ⊢; push_cast; grind

theorem tracelessPairFourth (n : Nat) (f : Nat → Rat) (h : m n 1 f=0) :
 sm n (fun j => sm n (fun i => (f j-f i)^4)) = 2*((n:Rat)*m n 4 f+3*(m n 2 f)^2) := by
 rw [fourthGrid, h]; grind

theorem curvatureQuadraticSquare (k h : Rat) :
 2*(10*k+h/2)^2+4*k^2=204*k^2+20*k*h+h^2/2 := by grind

theorem curvatureIrreducibleQuartic (k h : Rat) :
 4*k^2 ≤ 2*(10*k+h/2)^2+4*k^2 := by
 have hs : 0 ≤ (10*k+h/2)*(10*k+h/2) := by
   rcases (Rat.le_total : (0:Rat) ≤ 10*k+h/2 ∨ 10*k+h/2 ≤ 0) with hn | hp
   · exact Rat.mul_nonneg hn hn
   · have hn : 0 ≤ -(10*k+h/2) := by grind
     have hs := Rat.mul_nonneg hn hn
     grind
 grind

theorem curvatureOptimalTuning (k : Rat) :
 2*(10*k+(-20*k)/2)^2+4*k^2=4*k^2 := by grind

theorem wickChebyshevFourVariance : (36:Rat)-8*8+16*2=4 := by grind
theorem wickChebyshevCovariance : (8:Rat)-4*2=0 := by grind
theorem centeredQuarticVariance : (36:Rat)+12*8+36*2=204 := by grind

theorem connectedPairingCycleBound (cycles joins edges k : Int)
 (hc : cycles=k+edges-2*joins) (hj : k-1≤joins) : cycles-edges≤2-k := by omega

#print axioms fourthRow
#print axioms fourthGrid
#print axioms tracelessPairFourth
#print axioms curvatureQuadraticSquare
#print axioms curvatureIrreducibleQuartic
#print axioms curvatureOptimalTuning
#print axioms wickChebyshevFourVariance
#print axioms wickChebyshevCovariance
#print axioms centeredQuarticVariance
#print axioms connectedPairingCycleBound
end Bgs.CurvatureGibbsCriticalFinite

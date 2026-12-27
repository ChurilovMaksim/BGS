import Std

/-! Finite and polynomial kernels for the full cyclotomic orbit
result. No analytic specialization, group Fourier estimate or asymptotic
law is asserted by these Lean declarations. -/
namespace Bgs.GaloisCanonicalOrbit
set_option maxHeartbeats 0

def baseIter (N : Nat) : Nat → Nat
  | 0 => 6 % N
  | k+1 => (baseIter N k)^41 % N

def witnessOK (n e g : Nat) : Bool :=
  let N := 41^n
  let z := (baseIter N (n-1))^e % N
  let r := 7*g*z % N
  decide (g % 2 = 1 ∧ g % 41 ≠ 0 ∧ 1000*g < N ∧ N < 3*r ∧ 3*r < 2*N)

def rows : List (Nat × Nat × Nat) :=
  [(3,3,1),(4,5,7),(5,3,19),(6,1,9),(7,5,9),(8,45,1),(9,1,1),
   (10,25,5),(11,5,11),(12,1,15),(13,5,5),(14,3,7),(15,9,1),
   (16,5,5),(17,1,1),(18,5,11),(19,3,5),(20,1,189),(21,35,15)]

theorem finite_arc_guards :
    rows.all (fun r => witnessOK r.1 10 r.2.1 && witnessOK r.1 8 r.2.2) = true := by
  decide

theorem alias_height_guards :
    (5*(14*10^7)^4 : Nat) < 41^21 ∧ (15*10^7*(14*10^7)^28 : Nat) < 41^147 ∧
    (14*10^7 : Nat) < 2^28 ∧ (41^4 : Nat) ≤ 10^7 ∧ (10^7 : Nat) < 41^5 := by
  decide

theorem radius_guards :
    (9/10 : Rat)-1250*(2/1000+1/(2*41^3))^2 > 8949/10000 ∧
    (3798/1000 : Rat)-102*(3/2000+1/(2*41^3)) > 364/100 ∧
    (8949/10000 : Rat)+(4/5)*(364/10000) > 924/1000 ∧
    -(11/10 : Rat)+28/41^3 < -(109959/100000 : Rat) := by
  grind

theorem triangular_tail_margin :
    (1/12000 : Rat) - 2*2006/(9*10^7) > 1/40000 := by grind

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

theorem dominant_native_harmonic :
    (900 : Nat) > 100+50+50+3+6+3 := by decide

end Bgs.GaloisCanonicalOrbit

#print axioms Bgs.GaloisCanonicalOrbit.finite_arc_guards
#print axioms Bgs.GaloisCanonicalOrbit.alias_height_guards
#print axioms Bgs.GaloisCanonicalOrbit.radius_guards
#print axioms Bgs.GaloisCanonicalOrbit.triangular_tail_margin
#print axioms Bgs.GaloisCanonicalOrbit.odd_fold_third_difference
#print axioms Bgs.GaloisCanonicalOrbit.four_fold_samples_not_all_equal
#print axioms Bgs.GaloisCanonicalOrbit.dominant_native_harmonic

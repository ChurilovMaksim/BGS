/-!
Finite Z/10 witness for the four-fibre pair-information obstruction.
These kernel-computable claims check the entire cyclic difference vector
and ordered triple starts, cubic residue counts, and coefficient arithmetic.
They do not formalize Fourier inversion, smoothing, clock lifts, or a physical
spectral law.
-/
set_option autoImplicit false
set_option maxRecDepth 8192
set_option maxHeartbeats 8000000

namespace Bgs.NativeFourFibreHomometryGuard

def rowA : List Nat := [0, 1, 2, 4, 5]
def rowB : List Nat := [0, 1, 2, 3, 6]

/-- Ordered pairs with a prescribed cyclic difference, including zero. -/
def pairCount (xs : List Nat) (k : Nat) : Nat :=
  (xs.filter fun x => xs.contains ((x + k) % 10)).length

def pairProfile (xs : List Nat) : List Nat :=
  (List.range 10).map (pairCount xs)

/-- Each start represents the ordered offset pattern (x,x+1,x+2). -/
def tripleStarts (xs : List Nat) : List Nat :=
  xs.filter fun x =>
    xs.contains ((x + 1) % 10) && xs.contains ((x + 2) % 10)

theorem cyclic_homometry :
    pairProfile rowA = [5, 3, 2, 2, 2, 2, 2, 2, 2, 3] ∧
    pairProfile rowB = pairProfile rowA := by decide

theorem ordered_triple_witness :
    tripleStarts rowA = [0] ∧ tripleStarts rowB = [0, 1] := by decide

/-- After multiplying by four, the fibre mean exceeds the pin by
    18 ordered assignments; each assignment carries d/(5*4^3). -/
theorem four_fibre_assignment_gap :
    6 * (tripleStarts rowA).length + 3 * 6 * (tripleStarts rowB).length =
      4 * 6 * (tripleStarts rowA).length + 18 ∧
    (18 : Nat) * 640 = 9 * (4 * 5 * 4^3) := by decide

/-- Repeated labels are intentional here: this is the three-singleton
    product, after the lower-order trace terms agree by homometry.
    The added 20 avoids truncated subtraction for digits in [0,9]. -/
def cubicResidues (xs : List Nat) : List Nat :=
  xs.flatMap fun x => xs.flatMap fun y =>
    xs.map fun z => (x + y + 20 - 2 * z) % 10

def cubicProfile (xs : List Nat) : List Nat :=
  (List.range 10).map fun k =>
    ((cubicResidues xs).filter fun z => z == k).length

def tableA : List Nat := [11, 12, 15, 12, 14, 14, 14, 12, 11, 10]
def tableB : List Nat := [15, 14, 15, 12, 12, 10, 12, 12, 11, 12]

theorem cubic_residue_profiles :
    cubicProfile rowA = tableA ∧ cubicProfile rowB = tableB := by
  decide +kernel

/-- Coefficients of 1, cos(pi/5), cos(2*pi/5) after pairing
    opposite residue classes and reflecting angles. -/
def cosineTerms : List Nat → Int × Int × Int
  | [a, b, c, d, e, f, g, h, i, j] =>
      (Int.ofNat a - Int.ofNat f,
       (Int.ofNat b - Int.ofNat g) - (Int.ofNat e - Int.ofNat j),
       (Int.ofNat c - Int.ofNat h) - (Int.ofNat d - Int.ofNat i))
  | _ => (0, 0, 0)

/-- Formal coefficients of 1 and sqrt(5) in four times the real part,
    using the trigonometric identities supplied by the analytic proof. -/
def fourReal (xs : List Nat) : Int × Int :=
  let (a, b, c) := cosineTerms xs
  (4 * a + b - c, b + c)

theorem real_bispectrum_reduction :
    cosineTerms tableA = (-3, -6, 2) ∧ cosineTerms tableB = (5, 2, 2) ∧
    fourReal tableA = (-20, -4) ∧ fourReal tableB = (20, 4) := by decide

/-- For either formal coefficient, multiply by (3/4) for the mean,
    (6/4) for the six signed permutations and common test weight,
    1/125 for r^3/N^3, and 1/4 to undo fourReal.  Clearing the
    denominator gives the coefficients of -9*(5+sqrt(5))/500. -/
theorem exact_cubic_gap_cleared :
    (500 : Int) * 3 * 6 * ((fourReal tableA).1 - (fourReal tableB).1) =
      (-9 : Int) * 5 * (4 * 4 * 125 * 4) ∧
    (500 : Int) * 3 * 6 * ((fourReal tableA).2 - (fourReal tableB).2) =
      (-9 : Int) * (4 * 4 * 125 * 4) := by decide

/-- TRACE-005 uses 1/(3! N^3), not the ordered 1/N^3.
    This checks both cleared coefficients of -3*(5+sqrt(5))/1000. -/
theorem trace005_cubic_gap_cleared :
    (1000 : Int) * 3 * 6 * ((fourReal tableA).1 - (fourReal tableB).1) =
      (-3 : Int) * 5 * (6 * 4 * 4 * 125 * 4) ∧
    (1000 : Int) * 3 * 6 * ((fourReal tableA).2 - (fourReal tableB).2) =
      (-3 : Int) * (6 * 4 * 4 * 125 * 4) ∧
    (9 : Nat) * 1280 = 3 * (6 * 640) := by decide

#print axioms trace005_cubic_gap_cleared
#print axioms cubic_residue_profiles
#print axioms real_bispectrum_reduction
#print axioms exact_cubic_gap_cleared

#print axioms cyclic_homometry
#print axioms ordered_triple_witness
#print axioms four_fibre_assignment_gap

end Bgs.NativeFourFibreHomometryGuard

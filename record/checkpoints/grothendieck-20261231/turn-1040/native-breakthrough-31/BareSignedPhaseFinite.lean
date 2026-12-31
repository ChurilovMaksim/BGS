import Lean

-- Exact bounded arithmetic/arc guards only; no native matrix Hessian theorem formalized.
theorem actual_fourier_form (q p : Int) :
  2*(3*q+2*p)^2-(4*q+3*p)^2=2*q^2-p^2 := by grind

theorem extremal_carrier_guard : (2:Int)*9^2=162 ∧ (2:Int)*8^2-1=127 := by decide

def edgeGood (mask j : Nat) : Bool := mask / 2^j % 2 == 1

def arcGood4 (mask t len : Nat) : Bool :=
  (List.range len).all fun j => edgeGood mask ((t+j)%4)

def arcCount4 (mask t u : Nat) : Int :=
  let len := (u+4-t)%4
  (if arcGood4 mask t len then 1 else 0) +
  (if arcGood4 mask u (4-len) then 1 else 0)

def digit4 (code t : Nat) : Int := (Int.ofNat (code / 3^t % 3))-1

def quadratic4 (mask code : Nat) : Int :=
  (List.range 4).foldl (fun s t => s + (List.range 4).foldl
      (fun z u => z + digit4 code t * digit4 code u * arcCount4 mask t u) 0) 0

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem all_four_arc_ternary_quadratic :
  (List.range 16).all (fun mask => (List.range 81).all (fun code =>
    decide (0 ≤ quadratic4 mask code))) = true := by decide

theorem empty_full_arc_diagonal (mask t : Nat) :
  1 ≤ arcCount4 mask t t := by
  simp [arcCount4,arcGood4]
  split <;> omega

theorem adverse_laurent_negative : (-32 : Int) * 1 < 0 ∧ (9:Nat)^4=6561 := by decide

#print axioms actual_fourier_form
#print axioms extremal_carrier_guard
#print axioms all_four_arc_ternary_quadratic
#print axioms empty_full_arc_diagonal
#print axioms adverse_laurent_negative

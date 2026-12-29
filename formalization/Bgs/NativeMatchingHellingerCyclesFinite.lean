import Std
/-! Exact finite Hellinger/MAP and cycle-insertion algebra. Not a formal
proof of physical uptake, operator-norm estimates or the Poisson limit. -/
namespace Bgs.NativeMatchingHellingerCycles

def tot : List Nat → Nat
 | [] => 0
 | x::xs => x+tot xs

def winner : List Nat → Nat
 | [] => 0
 | x::xs => max x (winner xs)

def mins (a : Nat) : List Nat → Nat
 | [] => 0
 | x::xs => min a x + mins a xs

def pairMin : List Nat → Nat
 | [] => 0
 | x::xs => mins x xs + pairMin xs

theorem winner_min_covered (a : Nat) (xs : List Nat) : min a (winner xs)≤mins a xs := by
  induction xs with
  | nil => simp [winner,mins]
  | cons x xs ih =>
    simp only [winner,mins]
    by_cases H : x≤winner xs
    · rw [Nat.max_eq_right H]; omega
    · rw [Nat.max_eq_left (by omega)]; omega

/-- Entire excess over MAP is covered by all pairwise rival masses, ties included. -/
theorem sum_minus_MAP (xs : List Nat) : tot xs≤winner xs+pairMin xs := by
  induction xs with
  | nil => simp [tot,winner,pairMin]
  | cons x xs ih =>
     have h := winner_min_covered x xs
     simp only [tot,winner,pairMin]
     by_cases H : x≤winner xs
     · rw [Nat.min_eq_left H] at h; rw [Nat.max_eq_right H]; omega
     · rw [Nat.min_eq_right (by omega)] at h; rw [Nat.max_eq_left (by omega)]; omega

/-- For square-valued scores the Hellinger arithmetic needs no square root. -/
theorem min_sq_hellinger (a b : Nat) : min (a*a) (b*b)≤a*b := by
  by_cases H : a≤b
  · exact Nat.le_trans (Nat.min_le_left _ _) (Nat.mul_le_mul_left a H)
  · exact Nat.le_trans (Nat.min_le_right _ _) (Nat.mul_le_mul_right b (by omega))

def sumsWith (a : Nat) : List Nat → Nat
 | [] => 0
 | x::xs => a*x+sumsWith a xs
def hell : List Nat → Nat
 | [] => 0
 | x::xs => sumsWith x xs + hell xs

theorem mins_square_le (a : Nat) (xs : List Nat) :
    mins (a*a) (xs.map (fun x => x*x))≤sumsWith a xs := by
  induction xs with
  | nil => simp [mins,sumsWith]
  | cons x xs ih => exact Nat.add_le_add (min_sq_hellinger a x) ih

theorem pair_square_le (xs : List Nat) :
    pairMin (xs.map (fun x => x*x))≤hell xs := by
  induction xs with
  | nil => simp [pairMin,hell]
  | cons x xs ih => exact Nat.add_le_add (mins_square_le x xs) ih

theorem MAP_hellinger (xs : List Nat) :
    tot (xs.map (fun x => x*x))≤winner (xs.map (fun x => x*x))+hell xs :=
  Nat.le_trans (sum_minus_MAP _) (Nat.add_le_add_left (pair_square_le xs) _)

theorem tot_append (xs ys : List Nat) : tot (xs++ys)=tot xs+tot ys := by
  induction xs with
  | nil => simp [tot]
  | cons x xs ih => simp [tot,ih,Nat.add_assoc]

theorem tot_replicate (n v : Nat) : tot (List.replicate n v)=n*v := by
  induction n with
  | zero => simp [tot]
  | succ n ih => simp [List.replicate_succ,tot,ih,Nat.succ_mul,Nat.add_comm]

/-- Insert a new member as its own cycle or at any of the n old slots:
the row is the actual multiplicity list at this insertion step. -/
def ins (n t v : Nat) := v :: List.replicate n (t*v)
theorem ins_sum (n t v : Nat) : tot (ins n t v)=(1+n*t)*v := by
  simp only [ins,tot,tot_replicate,Nat.add_mul,Nat.one_mul,Nat.mul_assoc]

theorem insert_multiset_sum (n t : Nat) (xs : List Nat) :
    tot (xs.flatMap (ins n t))=(1+n*t)*tot xs := by
  induction xs with
  | nil => simp [tot]
  | cons x xs ih =>
    simp only [List.flatMap_cons,tot_append,ins_sum,ih,tot,Nat.mul_add]

def cycleRows (t : Nat) : Nat → List Nat
 | 0 => [1]
 | n+1 => (cycleRows t n).flatMap (ins n t)
def factors (t : Nat) : Nat → Nat
 | 0 => 1
 | n+1 => (1+n*t)*factors t n

theorem cycle_insertion_product (n t : Nat) : tot (cycleRows t n)=factors t n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [cycleRows,insert_multiset_sum,ih,factors]

#print axioms winner_min_covered
#print axioms sum_minus_MAP
#print axioms min_sq_hellinger
#print axioms mins_square_le
#print axioms pair_square_le
#print axioms MAP_hellinger
#print axioms tot_append
#print axioms tot_replicate
#print axioms ins_sum
#print axioms insert_multiset_sum
#print axioms cycle_insertion_product
end Bgs.NativeMatchingHellingerCycles

import Lean

/-! Nicked endpoints, grouped cell masses, and the finite symplectic leakage
control of the native hard bare-register estimate. The analytic approximation,
maximal weak norm, and native quantum dephasing are not formalized here. -/
namespace Bgs.NativeSharpHardBareRegister

def cellMass (c : Nat) : List (Nat × Nat) → Nat
 | [] => 0
 | (k,w)::xs => (if c=k then w else 0)+cellMass c xs

def cross (c : Nat) (ys : List (Nat × Nat)) : List (Nat × Nat) → Nat
 | [] => 0
 | (k,w)::xs => (if c=k then w*cellMass c ys else 0)+cross c ys xs

theorem cross_exact (c : Nat) (xs ys : List (Nat × Nat)) :
 cross c ys xs=cellMass c xs * cellMass c ys := by
 induction xs with
 | nil => simp [cross,cellMass]
 | cons x xs ih =>
   rcases x with ⟨k,w⟩
   by_cases e:c=k
   · subst k; simp [cross,cellMass,ih,Nat.add_mul]
   · simp only [cross,cellMass,if_neg e,Nat.zero_add,ih]

def energy (xs : List (Nat × Nat)) : List Nat → Nat
 | [] => 0
 | c::cs => cellMass c xs*cellMass c xs+energy xs cs

def groups (xs : List (Nat × Nat)) : List Nat → Nat
 | [] => 0
 | c::cs => cross c xs xs+groups xs cs

theorem partition_collision_energy (xs : List (Nat × Nat)) (cs : List Nat) :
 energy xs cs=groups xs cs := by
 induction cs with
 | nil => rfl
 | cons c cs ih => simp only [energy,groups,cross_exact,ih]

def score (p : Nat → Bool) : List (Nat × Nat) → Nat
 | [] => 0
 | (k,w)::xs => (if p k then w else 0)+score p xs

theorem indicator_domination (p q : Nat → Bool) (hp : ∀ k, p k=true → q k=true)
 (xs : List (Nat × Nat)) : score p xs ≤ score q xs := by
 induction xs with
 | nil => simp [score]
 | cons x xs ih =>
   rcases x with ⟨k,w⟩
   cases ep:p k with
   | true => have eq:=hp k ep; simp [score,ep,eq,ih]
   | false => cases eq:q k <;> simp [score,ep,eq] <;> omega

theorem linear_error (a b c d : Rat) :
 (a+b)-(c+d)=(a-c)+(b-d) := by grind

theorem split_sum (a b c : Rat) :
 (a+b)*c=a*c+b*c := by grind

def area (x y : Int × Int) : Int := x.1*y.2-x.2*y.1

theorem pairing_antisymmetric (x y : Int × Int) : area x y = -area y x := by
 simp only [area];grind

theorem pairing_diagonal (x : Int × Int) : area x x = 0 := by
 simp only [area];grind

theorem compared_cell (p d q : Rat) :
 (d*p+(1-d)*q)-q=d*(p-q) := by grind

theorem comparator_error (tail h d p q : Rat) :
 d*tail+((1-d)*q-p)*h = d*(tail-q*h)+(q-p)*h := by grind

theorem two_nodes_each_level (cnt : List Nat) (h : ∀ i ∈ cnt, i ≤ 2) :
 cnt.sum ≤ 2*cnt.length := by
 induction cnt with
 | nil => simp
 | cons a xs ih =>
   have ha : a≤2:=h a (by simp)
   have hx : ∀ i ∈ xs, i ≤ 2:=by intro i hi; exact h i (by simp [hi])
   have hi:=ih hx
   simp only [List.sum_cons,List.length_cons]
   omega
end Bgs.NativeSharpHardBareRegister

#print axioms Bgs.NativeSharpHardBareRegister.cross_exact
#print axioms Bgs.NativeSharpHardBareRegister.partition_collision_energy
#print axioms Bgs.NativeSharpHardBareRegister.indicator_domination
#print axioms Bgs.NativeSharpHardBareRegister.linear_error
#print axioms Bgs.NativeSharpHardBareRegister.split_sum
#print axioms Bgs.NativeSharpHardBareRegister.pairing_antisymmetric
#print axioms Bgs.NativeSharpHardBareRegister.pairing_diagonal
#print axioms Bgs.NativeSharpHardBareRegister.compared_cell
#print axioms Bgs.NativeSharpHardBareRegister.comparator_error
#print axioms Bgs.NativeSharpHardBareRegister.two_nodes_each_level

import Lean

/-! Conditional Boolean inversion and finite packing budget from 2292b08a.
These finite results do not formalize the claimed dynamical W6 analytic inputs. -/
namespace Bgs.ConditionalIsolates

def Cube : Nat → Type
  | 0 => Unit
  | n+1 => Bool × Cube n

-- Vertex/flag subset finite differences on an entire Boolean cube.
def mu : (n : Nat) → (Cube n → Int) → Cube n → Int
  | 0, f => f
  | n+1, f => fun v =>
      if v.1 then mu n (fun y => f (true,y) - f (false,y)) v.2
      else mu n (fun y => f (false,y)) v.2

-- Sum over all submasks of the exposed present subset.
def zeta : (n : Nat) → (Cube n → Int) → Cube n → Int
  | 0, f => f
  | n+1, f => fun v =>
      if v.1 then zeta n (fun y => f (true,y)) v.2 + zeta n (fun y => f (false,y)) v.2
      else zeta n (fun y => f (false,y)) v.2

theorem cubeMobius (n : Nat) (f : Cube n → Int) (v : Cube n) :
    zeta n (mu n f) v = f v := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rcases v with ⟨b,v⟩
    cases b <;> simp [mu,zeta,ih]

theorem muZero (n : Nat) (v : Cube n) : mu n (fun _ => 0) v=0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rcases v with ⟨b,v⟩
    cases b <;> simp [mu,ih]

/-- At fixed observed B the empty-table vanishing hypothesis descends
to every single conditional coefficient. -/
theorem conditionalZero {B : Type} (b : B) (n : Nat) (f : B → Cube n → Int)
    (h : ∀ v, f b v=0) (v : Cube n) : mu n (f b) v=0 := by
  have e : f b = fun _ => 0 := funext h
  rw [e]; exact muZero n v

/-- At a zero interaction site present and absent give the same conditional value. -/
theorem unusedCoordinate (n : Nat) (f : Cube (n+1) → Int)
  (h : ∀ v, f (true,v)=f (false,v)) (v : Cube n) : mu (n+1) f (true,v)=0 := by
  simp [mu,h,muZero]

/-- Tight cyclic trim, with 2 floor(D/2)+1 consecutive edges through any
common surviving edge under both parities of D. -/
theorem centralWidth (D : Nat) : D≤2*(D/2)+1 := by omega

theorem packLower (xs : List Nat) (l q : Nat) (hc : ∀ x∈xs, l≤x) :
    xs.length*(l-q) ≤ (xs.map (fun x => x-q)).sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := hc a (by simp)
    have h' : ∀ x∈xs, l≤x := by
      intro x hx; exact hc x (by simp [hx])
    have hh := ih h'
    have hsub : l-q≤a-q := by omega
    simp [Nat.succ_mul]
    omega

theorem trimmedCount (xs : List Nat) (l q m : Nat) (hql : q<l)
    (hc : ∀ x∈xs, l≤x) (hd : (xs.map (fun x => x-q)).sum≤m) :
    xs.length≤m/(l-q) := by
  apply (Nat.le_div_iff_mul_le (by omega : 0<l-q)).2
  exact Nat.le_trans (packLower xs l q hc) hd

theorem rawFromTrim (xs : List Nat) (q : Nat) :
    xs.sum≤(xs.map (fun x => x-q)).sum+xs.length*q := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    simp [Nat.succ_mul]
    omega

#print axioms cubeMobius
#print axioms muZero
#print axioms conditionalZero
#print axioms unusedCoordinate
#print axioms centralWidth
#print axioms packLower
#print axioms trimmedCount
#print axioms rawFromTrim
end Bgs.ConditionalIsolates

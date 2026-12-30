import Lean

/-! Exact algebraic and finite-recursion kernels for the native force/carry theorem.
The cyclic asymptotics, the support-sensitive Gibbs estimate and Matveev's real
logarithm theorem are not formalized here and are not introduced as axioms. -/
namespace Bgs.NativeForceCarryUncertainty

def add (x y : Int × Int) : Int × Int := (x.1+y.1, x.2+y.2)
def scaled (a : Int) (x : Int × Int) : Int × Int := (a*x.1,a*x.2)
def tor (v : Int × Int) : Int × Int := (3*v.1+2*v.2,4*v.1+3*v.2)
def eig (v : Int × Int) : Int × Int := (2*v.1,v.2)
def prodQ (u v : Int × Int) : Int × Int :=
  (u.1*v.1+2*u.2*v.2,u.1*v.2+u.2*v.1)
def normQ (u : Int × Int) : Int := u.1*u.1-2*u.2*u.2

theorem physical_eigenform (v : Int × Int) :
    eig (tor v) = prodQ (3,2) (eig v) := by
  obtain ⟨x,y⟩ := v; apply Prod.ext <;> simp [eig,tor,prodQ] <;> omega

theorem physical_eigenform_inj {u v : Int × Int} (h : eig u = eig v) : u=v := by
  obtain ⟨a,b⟩ := u; obtain ⟨c,d⟩ := v
  have hh := congrArg Prod.fst h
  have hh' := congrArg Prod.snd h
  simp [eig] at hh hh'
  apply Prod.ext <;> simp <;> omega

theorem eigenunit_norm : normQ (3,2)=1 ∧ normQ (3,-2)=1 := by decide

theorem conjugate_norm_mul (u v : Int × Int) :
    normQ (prodQ u v) = normQ u * normQ v := by
  obtain ⟨a,b⟩ := u; obtain ⟨c,d⟩ := v; simp [prodQ,normQ]; grind

theorem scaled_norm (n : Int) (u : Int × Int) :
    normQ (scaled n u)=n*n*normQ u := by
  obtain ⟨a,b⟩ := u; simp [scaled,normQ]; grind

theorem square_tower_norm (n : Nat) (u v l : Int × Int)
    (hu : normQ l = 1) (he : u=scaled (41^(n:Nat)) (prodQ l v)) :
    normQ u=(41:Int)^n*41^n*normQ v := by
  rw [he,scaled_norm,conjugate_norm_mul,hu,Int.one_mul]

theorem exact_local_carrier_step (n : Int) (x y z d f : Int × Int)
    (he : x=add (tor z) f) :
    add (scaled n x) (scaled (-1) (add (tor y) d)) =
      add (tor (add (scaled n z) (scaled (-1) y))) (add (scaled n f) (scaled (-1) d)) := by
  rw [he]
  obtain ⟨y1,y2⟩ := y; obtain ⟨z1,z2⟩ := z
  obtain ⟨d1,d2⟩ := d; obtain ⟨f1,f2⟩ := f
  apply Prod.ext <;> simp [add,tor,scaled] <;> grind

def shifted (l : Nat) (u : Nat) : Nat := u+l

theorem repeated_prefix_growth (w : Nat → Nat) (l b : Nat)
    (h0 : w 0 = 0) (h : ∀ i, shifted l (w (i+1)) ≤ b*shifted l (w i))
    (j : Nat) : shifted l (w j) ≤ b^j*l := by
  induction j with
  | zero => simp [shifted,h0]
  | succ k ih =>
    calc
      shifted l (w (k+1)) ≤ b * shifted l (w k) := h k
      _ ≤ b*(b^k*l) := Nat.mul_le_mul_left b ih
      _ = b^(k+1)*l := by rw [Nat.pow_succ]; ac_rfl

theorem growing_order_to_winding_floor (k sigma L d : Nat)
    (h : L ≤ k+sigma) (hk : k+d ≤ L) : d ≤ sigma := by omega

theorem tail_occupancy_selection (small big allowance budget : Nat)
    (h : small+big ≤ budget) (hs : allowance ≤ small) :
    big+allowance ≤ budget := by omega

#print axioms physical_eigenform
#print axioms physical_eigenform_inj
#print axioms eigenunit_norm
#print axioms conjugate_norm_mul
#print axioms scaled_norm
#print axioms square_tower_norm
#print axioms exact_local_carrier_step
#print axioms repeated_prefix_growth
#print axioms growing_order_to_winding_floor
#print axioms tail_occupancy_selection

end Bgs.NativeForceCarryUncertainty

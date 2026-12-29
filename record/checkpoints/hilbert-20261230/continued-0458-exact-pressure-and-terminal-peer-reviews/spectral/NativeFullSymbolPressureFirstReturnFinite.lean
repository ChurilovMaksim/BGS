import Lean
/-! Full 2-D Fourier carry closure, positive-residual signs, interval arithmetic and the
  concrete state/edge enumeration in the signed first-return pressure certificate.
  Pringsheim, Gibbs comparison, eigenvalue enclosures and the semiclassical transfer
  are analytic or separately checked by integer code, not claimed as Lean theorems. -/
namespace Bgs.NativeFullSymbolPressure
abbrev V := Int × Int
def C (x : V) : V := (3*x.1+2*x.2,4*x.1+3*x.2)
def A (x : V) : V := (3*x.1-2*x.2,-4*x.1+3*x.2)
def add (x y : V) : V := (x.1+y.1,x.2+y.2)
def sub (x y : V) : V := (x.1-y.1,x.2-y.2)
def neg (x : V) : V := (-x.1,-x.2)
def fwd : List V → V → V
| [],v => v
| a::xs,v => fwd xs (C (add v a))
def back : List V → V → V
| [],v => v
| a::xs,v => sub (A (back xs v)) a
def fourier : List V → V
| [] => (0,0)
| a::xs => add a (A (fourier xs))
theorem exact_recover (w : List V) (x : V) : back w (fwd w x)=x := by
 induction w generalizing x with
 | nil => rfl
 | cons z zs ih =>
   simp only [fwd,back,ih];apply Prod.ext <;> simp [sub,A,C,add] <;> omega
theorem exact_forward (w : List V) (x : V) : fwd w (back w x)=x := by
 induction w generalizing x with
 | nil => rfl
 | cons z zs ih =>
   simp only [fwd,back]
   have hh : C (add (sub (A (back zs x)) z) z)=back zs x := by
    apply Prod.ext <;> simp [C,add,sub,A] <;> omega
   rw [hh,ih]
theorem direct_zero_relation (w : List V) : back w (0,0)=neg (fourier w) := by
 induction w with
 | nil => decide
 | cons z zs ih =>
   simp only [back,fourier,ih];apply Prod.ext <;> simp [add,A,sub,neg] <;> omega
theorem exact_closure (w : List V) : fwd w (0,0)=(0,0) ↔ fourier w=(0,0) := by
 constructor
 · intro h
   have q:=exact_recover w (0,0)
   rw [h,direct_zero_relation] at q
   have q1:=congrArg Prod.fst q;have q2:=congrArg Prod.snd q
   apply Prod.ext <;> simp_all [neg]
 · intro h
   have q:=exact_forward w (0,0)
   rw [direct_zero_relation,h] at q
   exact q

theorem upper_signed_residual (s loss value : Rat) (h : loss < s)
 (e : s-value≤loss) : 0<value := by grind
theorem lower_signed_residual (s loss value : Rat) (h : s < -loss)
 (e : value-s≤loss) : value<0 := by grind
theorem derivative_positive (derivative cost : Rat) (h : cost<1)
 (e : 1-derivative≤cost) : 0<derivative := by grind
theorem reflected_inner_guard (center upper lower : Rat)
 (h : 2*center>upper) (minor : 2*center-upper≤lower) : 0<lower := by grind
def threeGuard (l0 u0 l1 u1 l2 u2 : Rat) : Prop :=
 l0>u1 ∧ l2>u1 ∧ l1>0 ∧ 2*l1>u0 ∧ 2*l1>u2
instance (l0 u0 l1 u1 l2 u2 : Rat) : Decidable (threeGuard l0 u0 l1 u1 l2 u2) :=
 inferInstanceAs (Decidable (_ ∧ _ ∧ _ ∧ _ ∧ _))
def bandGuard (lo hi c : Rat) : Prop :=
 threeGuard ((9461727:Rat)/10000000+lo/2-63/40*c)
            ((9462182:Rat)/10000000+hi/2-63/40*c)
            ((10035856:Rat)/10000000+lo/2-13/8*c)
            ((10036371:Rat)/10000000+hi/2-13/8*c)
            ((10624621:Rat)/10000000+lo/2-67/40*c)
            ((10625217:Rat)/10000000+hi/2-67/40*c)
theorem precise_threeguard : bandGuard ((1762747:Rat)/1000000) ((1762749:Rat)/1000000) ((1159:Rat)/1000) := by
 unfold bandGuard threeGuard;decide +kernel
theorem loose_threeguard : bandGuard ((1791759:Rat)/1000000) ((1791760:Rat)/1000000) ((1168:Rat)/1000) := by
 unfold bandGuard threeGuard;decide +kernel
theorem native_sharp_excision :
 1-2*((13:Rat)/8*(1161/1000)-10036371/10000000)/(1762749/1000000)< -(1/1000) := by decide +kernel
theorem native_loose_excision :
 1-2*((13:Rat)/8*(117/100)-10036371/10000000)/(1791760/1000000)< -(1/1000) := by decide +kernel
theorem stronger_old_excision :
 1-2*((13:Rat)/8*(6/5)-10036371/10000000)/(1791760/1000000)< -(1/20) := by decide +kernel

def inside (r s : Int) : Bool :=
 decide (r.natAbs≤66 ∧ s.natAbs≤66 ∧ (7*r+5*s).natAbs≤594 ∧ (7*r-5*s).natAbs≤132)
def counts : Nat × Nat := Id.run do
 let mut ns:=0;let mut ne:=0
 for i in [0:133] do
  for j in [0:133] do
   let r:=Int.ofNat i-66;let s:=Int.ofNat j-66
   if inside r s then
    ns:=ns+1
    for k in [0:127] do
     for l in [0:7] do
      let z:=C (r+Int.ofNat k-63,s+Int.ofNat l-3)
      if inside z.1 z.2 then ne:=ne+1
 return (ns,ne)
end Bgs.NativeFullSymbolPressure
#print axioms Bgs.NativeFullSymbolPressure.exact_recover
#print axioms Bgs.NativeFullSymbolPressure.exact_forward
#print axioms Bgs.NativeFullSymbolPressure.direct_zero_relation
#print axioms Bgs.NativeFullSymbolPressure.exact_closure
#print axioms Bgs.NativeFullSymbolPressure.upper_signed_residual
#print axioms Bgs.NativeFullSymbolPressure.lower_signed_residual
#print axioms Bgs.NativeFullSymbolPressure.derivative_positive
#print axioms Bgs.NativeFullSymbolPressure.reflected_inner_guard
#print axioms Bgs.NativeFullSymbolPressure.precise_threeguard
#print axioms Bgs.NativeFullSymbolPressure.loose_threeguard
#print axioms Bgs.NativeFullSymbolPressure.native_sharp_excision
#print axioms Bgs.NativeFullSymbolPressure.native_loose_excision
#print axioms Bgs.NativeFullSymbolPressure.stronger_old_excision
#eval show IO Unit from do
 let c:=Bgs.NativeFullSymbolPressure.counts
 unless c==(4445,685563) do throw (IO.userError s!"bad graph {c}")
 IO.println s!"Exact full-symbol Fourier graph: {c.1} integer states, {c.2} edges."

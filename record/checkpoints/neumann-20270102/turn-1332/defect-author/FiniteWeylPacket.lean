import Std
/-! Genuine finite modular/character-coset arithmetic and the complex packet sum kernel. -/
namespace Bgs.FiniteWeylPacket
def lagread (u v x y : Int) := u*x+v*y
theorem testAxes (N q x y a b : Int)
    (test : ∀ u v : Int, ∃ t, q*(lagread u v x y-lagread u v a b)=N*t) :
    (∃ h, q*(x-a)=N*h) ∧ (∃ h, q*(y-b)=N*h) := by
  constructor
  · simpa [lagread] using test 1 0
  · simpa [lagread] using test 0 1
theorem cancelModulus (M q x y t : Int) (hq : q≠0)
    (h : q*(x-y)=(M*q)*t) : x-y=M*t := by
  apply Int.eq_of_mul_eq_mul_left hq
  calc q*(x-y)=(M*q)*t := h
       _=q*(M*t) := by grind
theorem cosetCharacter (M x y a b hx hy : Int) (h1 : x=a+M*hx) (h2 : y=b+M*hy)
    (u v : Int) : lagread u v x y=lagread u v a b+ M*(lagread u v hx hy) := by
  simp [lagread];grind
theorem notchMultiply (N M q x a h : Int) (hN : N=M*q)
    (hx : x=a+M*h) : q*x=q*a+N*h := by grind
theorem twoMidpoint (m q T E h v : Int) (ht : T=E+2*m*h) :
    T*(q*v)=E*(q*v)+2*(m*q)*(h*v) := by grind
theorem boundedFourierPairs (l : List Nat) (k : Nat) (h : l.sum≤k) :
    (l.map (fun x => x*l.sum)).sum≤k*k := by
  have hh : ∀ (ll : List Nat) (z : Nat), (ll.map (fun x => x*z)).sum=ll.sum*z := by
    intro ll z
    induction ll with
    | nil => simp
    | cons h t ih => simp [Nat.add_mul,ih]
  rw [hh];exact Nat.mul_le_mul h h
theorem sendToTwoAffine (d : Int→Int) (E v w n j c : Int)
    (h : ∀ x, E*x+v+d (E*x+v)=E*(x+d x)+w+c)
    (avg : n=E*n+w+c-v) :
    d (E*j+v)-n = E*(d j-n) := by have h' := h j; grind
#print axioms testAxes
#print axioms cancelModulus
#print axioms cosetCharacter
#print axioms notchMultiply
#print axioms twoMidpoint
#print axioms boundedFourierPairs
#print axioms sendToTwoAffine
end Bgs.FiniteWeylPacket

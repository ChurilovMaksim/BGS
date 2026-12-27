import Lean

/-! Integer/rational finite constituents of the exact bare W6 radical
and retained cross witness. No formalization of semiclassical inputs or
Lindemann--Weierstrass is asserted. -/
namespace Bgs.NativeW6RadicalRetainedCrossFinite

theorem oddDenEven (N w y : Int) (hN : N%2=1) (h : N*w=2*y) :
    w%2=0 := by
  have hh : (N*w)%2=0 := by omega
  rw [Int.mul_emod, hN] at hh
  simpa using hh

theorem windingParity (p q u v : Int) (hu : u%2=0) (hv : v%2=0) :
    ((p+u)*(q+v))%2=(p*q)%2 := by
  simp [Int.mul_emod, Int.add_emod, hu, hv]

theorem evenPhase (a b c : Int) (h1 : b%2=0) (h2 : c%2=0) :
    (2*a+b+c)%2=0 := by omega

theorem barePartition (outside geo geok rem : Rat)
    (h : outside=0) (hp : outside=(geo-geok)+rem) :
    rem=-(geo-geok) := by grind

theorem retainedWitness (m geo geok e1 e2 rem : Rat)
    (h1 : geo=m-e1) (h2 : geok=1+e2)
    (h3 : rem=-(geo-geok)) :
    rem=-(m-1)+e1+e2 := by grind

theorem negativeWitness (m e1 e2 rem : Rat)
    (h : rem=-(m-1)+e1+e2) (hb : e1+e2<m-1) :
    rem<0 := by grind

theorem canonicalDiagonalIntegral :
    (3/2 : Rat)*(8/3)=4 := by decide

end Bgs.NativeW6RadicalRetainedCrossFinite
#print axioms Bgs.NativeW6RadicalRetainedCrossFinite.oddDenEven
#print axioms Bgs.NativeW6RadicalRetainedCrossFinite.windingParity
#print axioms Bgs.NativeW6RadicalRetainedCrossFinite.evenPhase
#print axioms Bgs.NativeW6RadicalRetainedCrossFinite.barePartition
#print axioms Bgs.NativeW6RadicalRetainedCrossFinite.retainedWitness
#print axioms Bgs.NativeW6RadicalRetainedCrossFinite.negativeWitness
#print axioms Bgs.NativeW6RadicalRetainedCrossFinite.canonicalDiagonalIntegral

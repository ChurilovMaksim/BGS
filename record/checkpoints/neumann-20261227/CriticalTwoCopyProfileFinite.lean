import Std.Tactic

/-! Finite exact certificate of the native conductor-one maximizing orbit.
The two integer cosine tables are separately verified against cleared
denominators of the degree-eight and degree-ten polynomials. Analytic
cosine bracketing and the complete high-conductor estimate are in the
mathematical proof, not claimed formalized here. -/
namespace Bgs.CriticalTwoCopyProfileFinite

set_option maxHeartbeats 0
set_option maxRecDepth 200000
set_option exponentiation.threshold 10000

def R (b : Int) : Int :=
  if b==0 then 4 else if b.natAbs==1 then 2
  else if b.natAbs==7 then -2
  else if b.natAbs==6 || b.natAbs==8 then -1 else 0
def native (b l : Int) : Int × Int :=
  if l==0 then
    ((if b.natAbs==7 then 2000 else 0)+100*R b-(if b==0 then 400 else 0),
     5*(R (b+1)-R (b-1)))
  else
    let s : Int := if b%2==0 then 1 else -1
    (-3*s*R b,-4*l*s*R b)
def weight (b l : Int) : Nat :=
  let v:=native b l
  let direct := v.1^2+v.2^2
  let correction : Int := if (b==1 && l==1) || (b == -1 && l == -1) then -56 else 0
  (direct+correction).toNat
def seeds : List (Nat × Nat × Nat) :=
  ((List.range 19).flatMap (fun x =>
    (List.range 3).map (fun y =>
      let a:Int := (x:Int)-9
      let b:Int := (y:Int)-1
      ((a%41).toNat,(b%41).toNat,weight a b)))).filter (fun z => z.2.2 != 0)
def cat (a : Nat × Nat) : Nat × Nat :=
  ((3*a.1+2*a.2)%41,(4*a.1+3*a.2)%41)
def orbit5 (a : Nat × Nat) : List (Nat × Nat) :=
  [a,cat a,cat (cat a),cat (cat (cat a)),cat (cat (cat (cat a)))]
def dates : List (Nat × Nat × Nat) :=
  seeds.flatMap (fun z => (orbit5 (z.1,z.2.1)).map (fun v => (v.1,v.2,z.2.2)))

theorem nativeArithmetic :
   seeds.length = 32 ∧ (seeds.map (fun v=>v.2.2)).sum = 6603188 ∧
   (dates.map (fun v=>v.2.2)).sum=33015940 ∧
   seeds.all (fun v => (v.1+29*v.2.1)%41 !=0 &&
        (v.1+41*41-29*v.2.1)%41 !=0) = true ∧
   weight 1 1=44 ∧ weight (-1) (-1)=44 := by decide

def lower : List Nat :=
 [2000000,1988280,1953396,1896165,1817928,1720520,1606223,
  1477716,1338012,1190385,1038295,885307,735005,590910,456397,
  334610,228391,140204,72073,25521,1518]
def upper : List Nat :=
 [2000000,1988281,1953397,1896166,1817930,1720523,1606227,
  1477722,1338022,1190401,1038327,885373,735145,591205,456996,
  335783,230602,144230,79172,37677,21783]
def q : Nat := 4100000
def den : Nat := 3628800*q^10
-- These are shifted by 1, hence constant 2.
def lowerPlus (k : Nat) : Nat :=
  let x:=2*k*314159
  2*den+151200*x^4*q^6+90*x^8*q^2
def lowerMinus (k : Nat) : Nat :=
  let y:=2*k*314160
  1814400*y^2*q^8+5040*y^6*q^4+y^10
def upperPlus (k : Nat) : Nat :=
  let y:=2*k*314160
  2*den+151200*y^4*q^6+90*y^8*q^2
def upperMinus (k : Nat) : Nat :=
  let x:=2*k*314159
  1814400*x^2*q^8+5040*x^6*q^4
theorem tableCertificate :
   (List.range 21).all (fun k =>
     decide ((lower[k]!)*den+1000000*lowerMinus k ≤ 1000000*lowerPlus k) &&
     decide (1000000*upperPlus k ≤ 1000000*upperMinus k+(upper[k]!)*den))=true := by decide

def exactDates : List (Nat × Nat × Nat) := [
(32,0,25),
(14,5,25),
(11,30,25),
(11,11,25),
(14,36,25),
(33,40,25),
(15,6,25),
(16,37,25),
(40,11,25),
(19,29,25),
(33,0,10100),
(17,9,10100),
(28,13,10100),
(28,28,10100),
(17,32,10100),
(33,1,25),
(19,12,25),
(40,30,25),
(16,4,25),
(15,35,25),
(34,40,100),
(18,10,100),
(33,20,100),
(16,28,100),
(22,25,100),
(34,0,3240000),
(20,13,3240000),
(4,37,3240000),
(4,4,3240000),
(20,28,3240000),
(34,1,100),
(22,16,100),
(16,13,100),
(33,21,100),
(18,31,100),
(35,40,25),
(21,14,25),
(9,3,25),
(33,4,25),
(25,21,25),
(35,0,10100),
(23,17,10100),
(21,20,10100),
(21,21,10100),
(23,24,10100),
(35,1,25),
(25,20,25),
(33,37,25),
(9,38,25),
(21,27,25),
(36,0,25),
(26,21,25),
(38,3,25),
(38,38,25),
(26,20,25),
(39,0,100),
(35,33,100),
(7,34,100),
(7,7,100),
(35,8,100),
(40,40,44),
(36,34,44),
(12,0,44),
(36,7,44),
(40,1,44),
(40,0,40400),
(38,37,40400),
(24,17,40400),
(24,24,40400),
(38,4,40400),
(40,1,100),
(40,40,100),
(36,34,100),
(12,0,100),
(36,7,100),
(0,40,400),
(39,38,400),
(29,24,400),
(12,24,400),
(2,38,400),
(0,1,400),
(2,3,400),
(12,17,400),
(29,17,400),
(39,3,400),
(1,40,100),
(1,1,100),
(5,7,100),
(29,0,100),
(5,34,100),
(1,0,40400),
(3,4,40400),
(17,24,40400),
(17,17,40400),
(3,37,40400),
(1,1,44),
(5,7,44),
(29,0,44),
(5,34,44),
(1,40,44),
(2,0,100),
(6,8,100),
(34,7,100),
(34,34,100),
(6,33,100),
(5,0,25),
(15,20,25),
(3,38,25),
(3,3,25),
(15,21,25),
(6,40,25),
(16,21,25),
(8,4,25),
(32,3,25),
(20,14,25),
(6,0,10100),
(18,24,10100),
(20,21,10100),
(20,20,10100),
(18,17,10100),
(6,1,25),
(20,27,25),
(32,38,25),
(8,37,25),
(16,20,25),
(7,40,100),
(19,25,100),
(25,28,100),
(8,20,100),
(23,10,100),
(7,0,3240000),
(21,28,3240000),
(37,4,3240000),
(37,37,3240000),
(21,13,3240000),
(7,1,100),
(23,31,100),
(8,21,100),
(25,13,100),
(19,16,100),
(8,40,25),
(22,29,25),
(1,11,25),
(25,37,25),
(26,6,25),
(8,0,10100),
(24,32,10100),
(13,28,10100),
(13,13,10100),
(24,9,10100),
(8,1,25),
(26,35,25),
(25,4,25),
(1,30,25),
(22,12,25),
(9,0,25),
(27,36,25),
(30,11,25),
(30,30,25),
(27,5,25)
]
theorem datesExact : dates=exactDates := by decide
def maxOrbit : List (Nat × Nat) :=
 [(5,5),(5,36),(16,6),(16,35),(19,0),(22,0),(25,6),(25,35),(36,5),(36,36)]
def trueResidue (x y a b : Nat) : Nat :=
  let u := (x*b+1681-y*a)%41
  min u (41-u)
def weighted (a b : Nat) (tab : List Nat) : Nat :=
  (exactDates.map (fun v=>v.2.2*tab[trueResidue v.1 v.2.1 a b]!)).sum
def certificate (a b : Nat) : Bool :=
  if a==0 && b==0 then true else if maxOrbit.contains (a,b) then
    decide (1834800*33015940 < weighted a b lower) &&
    decide (weighted a b upper < 1834900*33015940)
  else decide (weighted a b upper < 1786000*33015940)
theorem row0: (List.range 41).all (certificate 0)=true := by decide
theorem row1: (List.range 41).all (certificate 1)=true := by decide
theorem row2: (List.range 41).all (certificate 2)=true := by decide
theorem row3: (List.range 41).all (certificate 3)=true := by decide
theorem row4: (List.range 41).all (certificate 4)=true := by decide
theorem row5: (List.range 41).all (certificate 5)=true := by decide
theorem row6: (List.range 41).all (certificate 6)=true := by decide
theorem row7: (List.range 41).all (certificate 7)=true := by decide
theorem row8: (List.range 41).all (certificate 8)=true := by decide
theorem row9: (List.range 41).all (certificate 9)=true := by decide
theorem row10: (List.range 41).all (certificate 10)=true := by decide
theorem row11: (List.range 41).all (certificate 11)=true := by decide
theorem row12: (List.range 41).all (certificate 12)=true := by decide
theorem row13: (List.range 41).all (certificate 13)=true := by decide
theorem row14: (List.range 41).all (certificate 14)=true := by decide
theorem row15: (List.range 41).all (certificate 15)=true := by decide
theorem row16: (List.range 41).all (certificate 16)=true := by decide
theorem row17: (List.range 41).all (certificate 17)=true := by decide
theorem row18: (List.range 41).all (certificate 18)=true := by decide
theorem row19: (List.range 41).all (certificate 19)=true := by decide
theorem row20: (List.range 41).all (certificate 20)=true := by decide
theorem row21: (List.range 41).all (certificate 21)=true := by decide
theorem row22: (List.range 41).all (certificate 22)=true := by decide
theorem row23: (List.range 41).all (certificate 23)=true := by decide
theorem row24: (List.range 41).all (certificate 24)=true := by decide
theorem row25: (List.range 41).all (certificate 25)=true := by decide
theorem row26: (List.range 41).all (certificate 26)=true := by decide
theorem row27: (List.range 41).all (certificate 27)=true := by decide
theorem row28: (List.range 41).all (certificate 28)=true := by decide
theorem row29: (List.range 41).all (certificate 29)=true := by decide
theorem row30: (List.range 41).all (certificate 30)=true := by decide
theorem row31: (List.range 41).all (certificate 31)=true := by decide
theorem row32: (List.range 41).all (certificate 32)=true := by decide
theorem row33: (List.range 41).all (certificate 33)=true := by decide
theorem row34: (List.range 41).all (certificate 34)=true := by decide
theorem row35: (List.range 41).all (certificate 35)=true := by decide
theorem row36: (List.range 41).all (certificate 36)=true := by decide
theorem row37: (List.range 41).all (certificate 37)=true := by decide
theorem row38: (List.range 41).all (certificate 38)=true := by decide
theorem row39: (List.range 41).all (certificate 39)=true := by decide
theorem row40: (List.range 41).all (certificate 40)=true := by decide

/-- Exact positivity and two-body low-set overlap arithmetic once the
relative cutoff is <= floor(n/4). This is only the finite bound,
independent of the representation's analytic spectral problem. -/
theorem rankCutExponent (n : Nat) : 2*(n/4) ≤ n/2 := by omega
#print axioms nativeArithmetic
#print axioms tableCertificate
#print axioms datesExact
#print axioms row0
#print axioms row19
#print axioms row40
#print axioms rankCutExponent
end Bgs.CriticalTwoCopyProfileFinite

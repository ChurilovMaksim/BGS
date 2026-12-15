def r4 (k : Int) : Int :=
  if k == 0 then 4 else if k.natAbs == 1 then 2 else if k.natAbs == 7 then -2
  else if k.natAbs == 6 || k.natAbs == 8 then -1 else 0
def ks : List Int := (List.range 19).map (fun (i : Nat) => Int.ofNat i - 9)
def ax (n : Int) : Int × Int :=
  let js := ks.filter (fun k => k % n == 1)
  (js.foldl (fun s k => s + 100*r4 k + (if k.natAbs == 7 then 2000 else 0)) 0,
   js.foldl (fun s k => s - 5*(r4 (k-1)-r4 (k+1))) 0)
def ay (n : Int) : Int × Int :=
  let s := (ks.filter (fun k => k % n == 0)).foldl (fun a k => a + r4 k) 0
  (-3*s, -4*s)
example : [3,5,7,9,11,13,15,17,19,21,35].map ax =
  [(1900,-15),(100,-35),(0,0),(100,-30),(200,-20),(200,-20),
   (200,-20),(200,-20),(200,-20),(200,-20),(200,-20)] := by decide
example : [3,5,7,9,11,13,15,17,19,21,35].map ay =
  [(-6,-8),(-12,-16),(0,0),(-12,-16),(-12,-16),(-12,-16),
   (-12,-16),(-12,-16),(-12,-16),(-12,-16),(-12,-16)] := by decide

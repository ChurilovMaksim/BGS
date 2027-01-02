# Exact non-self-adjoint chronological entries on the native quantum and corrected graph finite band

This companion to e24fca68/d3c54f33 uses the true chronological scalar history h_a=g∏_{t=−a}^{−1}q(F^t x), not the positive POVM with squared damping. It gives exact telescoping of the *aligned* entry effect, before any proportional delay average. On the corrected graph it gives explicit finite-band matrices for each individual separated marked history word; it does not identify a local splice phase K with the positive POVM, nor evaluate the distinct cubic/J2.

## 1. Exact direct quantum chronology

Let U be the actual unitary, Q=AW_N(q) the real positive contraction of the one-body moving hole, G=I−Q=AW_N(g), D=QU, with ||D^ℓ||=ε=O_D(N^-D) by the admitted actual damped guide argument. Define

    B_a=(UQ)^a U^-a,    E_a=G B_a,    a=0,...,ℓ−1.

These chronological entry matrices need not be Hermitian. They insert a g-mark at the entry anchor and a preceding a-step q-word in the right-to-left ordered trace:

    Tr(E_a U^m)=Tr(G (UQ)^a U^(m−a)).

The exact identity B_{a+1}=U Q B_a U^-1 gives

    E_a=B_a−U^-1 B_{a+1}U,
    Σ_{a<ℓ} U^-a E_a U^a = I−U^-ℓ B_ℓ U^ℓ.                 (1)

Thus the aligned effect is exactly I plus a superpolynomially small norm defect (||B_ℓ||=||D^ℓ||). Even the unaligned source sum has Tr(Σ E_a U^m)=Tr[(I−B_ℓ)U^m] because the coboundary terms telescope under the trace.

For two actual target first entries at dates t1+a and m+t2+b, with d=m+t2−t1+b−a, e=M−d, the correct right-to-left chronological target trace is

    Tr(E_b U^d E_a U^e)
      =Tr(G (UQ)^b U^(d−b) G (UQ)^a U^(e−a)),

where d−b=m+t2−t1−a, e−a=n+t1−t2−b are the actual clean durations. In the admissible disjoint windows these are positive proportional gaps. Cyclically reindexing powers, this equals

    Tr(U^(-b−t2) E_b U^(b+t2) U^m
       U^(-a−t1) E_a U^(a+t1) U^n).

Independently summing a,b invokes (1) at both anchors; independent t1,t2 shifts (including zero) preserve the defect norm. Thus the complete direct chronological target history sum equals Tr U^M+O(Nε), uniformly proportional clocks and allowed delays. This is a direct exact word identity and does not use a quadratic history-discrepancy bound or a spectral count premise. It differs from the positive POVM: E_a are chronology operators, not positive effects.

## 2. Individual actual corrected scalar words on the exact native finite band

Let E be the original corrected real packet transfer of TRACE765/1521. Its genuine annular band projection Π, conditioned finite identification Φ, and B=ΦΠEΠΦ^-1 satisfy ||B−U||≤C N^-2, uniform bounded Φ,Φ^-1 and Π, and ||(I−Π)E^j||_1≤C N 2^-j up to a fixed constant adjustment, as in half 5e55c374 §1. In particular B is invertible, ||B^{±j}||≤exp(C j/N²) for all j≥0, and the same fixed inner resolvent gives ordinary operator exponential decay on the inner subspace. This B is unrelated to the quantum B_a in §1.

Use actual scalar multiplication on the prequantum coordinate: put D_c=M_q E, G_c=M_g. The exact real marked graph trace with a chronology window is a trace of G_c E D_c^a followed by clean powers E, by TRACE1521's scalar graph identity. The corrected ordinary scalar root coefficient (with the exponentially contracting vertical determinant omitted) differs from this exact graph trace only by O_D(N^-D) at proportional clocks, uniformly for these bounded scalar marks; this is the same vertical/half-density estimate in TRACE2133. Define honest compressed matrices

    D_{a,c}=ΦΠ D_c^a Π Φ^-1,
    C_a=ΦΠ G_c E D_c^a Π Φ^-1,
    E_{a,c}=C_a B^(-a−1).

Because G_c E=E−D_c and Π commutes with E, the exact finite-band identity is

    D_{0,c}=I,    C_a=B D_{a,c}−D_{a+1,c}.                    (2)

The graph damped-word theorem f0f0c22a §4 gives ||D_c^ℓ||=O_D(N^-D) for all fixed D with the admitted ℓ; the marked shorter words D_c^a and G_c E D_c^a have bounded norm by the same direct contraction/return proof and fixed positive analytic mark bounds. In particular the actual finite C_a have bounded norm for a≤ℓ and the terminal D_{ℓ,c} is superpolynomially small.

For a fixed source a-history at a proportional clock m, its corrected scalar marked sum has the representation

    Tr(G_c E D_c^a E^(m−a−1))
       =Tr(C_a B^(m−a−1))+O_D(N^-D)
       =Tr(E_{a,c} B^m)+O_D(N^-D).

Indeed insert Π+(I−Π) on the long clean gap m−a−1≥cN and apply the trace norm ideal inequality to the exponentially small inner long power, with marked window norm bounded. The corrected scalar vertical removal error above is included. This is a bound for each individual marked source trace, not just its history sum.

For each fixed target a,b,t1,t2 and exact d,e from §1, the right-to-left chronological marked graph trace is

    Tr(G_c E D_c^b E^(d−b−1) G_c E D_c^a E^(e−a−1)).

Both clean gaps are proportional in the admissible delay schedule. Insert the spectral projections in both clean gaps and expand. Every term with an inner gap is exponentially small by the same trace norm estimate and bounded marked windows/clean powers. The all-outer expression is exactly

    Tr(C_b B^(d−b−1) C_a B^(e−a−1))
      =Tr(E_{b,c} B^d E_{a,c} B^e).

The same corrected scalar vertical removal error is exponentially small. Thus this is a genuine finite-band matrix representation of every separated marked *corrected* scalar target word, with superpolynomial absolute error. It uses no Egorov through the long histories and no comparison of C_a to an independently quantized local classical symbol. The history operators are exact compressed marked graph words, not inferred from positive squared-weight mixing.

## 3. Exact telescoping on this band too

Equation (2) gives the algebraic identity

    B^-a E_{a,c} B^a
        = B^(1−a) D_{a,c} B^-1−B^-a D_{a+1,c}B^-1.

Summing a yields

    W_c=Σ_{a<ℓ} B^-a E_{a,c} B^a
           = I−B^(1−ℓ) D_{ℓ,c} B^-1.                        (3)

The last term has arbitrary inverse-power norm, since B^{±ℓ} bounded. Thus all the aligned source and target word sums telescope exactly on the same true finite band. Additional allowed initial delays merely conjugate (3) by B^{−t},B^t with bounded norms at proportional t. The correct ordered target expression reindexes exactly as §1 with B in place of U. Its complete target history sum is Tr B^M+O_D(N^-D), and similarly source sums. This agrees with the unmarked corrected scalar trace and native unmarked quantum comparison, but is stronger as an individual corrected marked-word representation of §2. It also recovers the scalar forward first-entry telescoping directly on E via E^ℓ−D_c^ℓ.

## 4. Literal W6 and local seam limitations

The exact literal W6/corrected ratio is not replaced coefficientwise on any unsigned exponential half-density library. For full proportional clock, its small Wiener ratio expansion e237bacb gives norm of ratio minus one O(N^-1). Every deck Fourier term is a genuine bounded-digit chronological character word of TRACE1521; the actual norm/trace bound for those words with our finitely many entry/damping windows is O(N), uniformly, using the same direct bounded-mark transfer proof. Hence replacing a literal marked scalar singleton by its corrected scalar representation above can cost O(1) absolute, not arbitrarily inverse powers, even though the graph vertical and band-gap errors are exponentially small. Summation of all histories first can instead use the exact signed deletion and the literal/corrected unmarked comparison; for bounded common-origin products under the already verified cutoff one can invoke the known radial L² transfer. Neither assertion justifies an uncut cubic error bound term by term. The literal ratio must be retained for that stronger comparison or paid by a separate signed estimate.

The direct E_a and compressed E_{a,c} are not a positive POVM. Their algebra removes the chronological history defect without the proportional averaging trick, but does not create self-adjoint local seam symmetry. In particular the inverse-join ratio K of the actual split-root representation is a highly oscillatory physical two-cut mark, and its identification with a fixed local quantum splice frame is still not established by (2). The individual corrected chronological representation above acts before the geometric split; the aggregate equality after summing histories cannot be asserted separately on a selected geometric sector or on the distinct M-orbit pair. Non-Hermitian entries alone do not prove that the local half-density involution commutes with any particular complex frame. This companion supplies the exact history-free effective chronology and a precise remaining marked seam issue, not native full cubic/J2/Sine₂.

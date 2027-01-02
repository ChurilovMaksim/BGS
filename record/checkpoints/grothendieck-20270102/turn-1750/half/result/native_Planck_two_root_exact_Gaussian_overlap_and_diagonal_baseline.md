# Native Planck two-root overlap: exact stable-chirp cancellation and signed diagonal baseline
Companion to c089dbcc and 5e55c374. This evaluates the complete local Gaussian overlap, including finite terminal differential marks, of two actual roots under coherent-center averaging. It determines its leading phase at a genuine Planck encounter and its full diagonal baseline. The *global* signed relative actions of distinct long periodic roots remain in the formula. Neither a positive Gaussian replacement inside an unrestricted signed root sum nor a claim that those actions cancel is made.

## 1. Complete signed coherent frame energy
Keep the true finite-grid coherent vectors ψ_c and define
    q_m(c)=⟨ψ_c,U_N^m ψ_c⟩,
    E_m=N^-2 Σ_c |q_m(c)|² .
Let q_m^corr(c)=Σ_y β_m(y) K^corr_(N,m,c)(y) be the actual signed corrected Gaussian return of c089dbcc. Its uniform ordinary amplitude discrepancy is O_B(1/N) for C_0 logN≤m≤BN. Consequently
    | sqrt(N E_m) − sqrt(N E_m^corr)| ≤ C_B/√N,                  (1)
where the second energy is the full corrected coherent-center average, and either finite-grid or continuous torus average can be used there.

For the last assertion, first retain external |k|≤C sqrt(N logN) in each corrected terminal Fourier series. The product of two such polynomials has no nonzero grid alias modulo N for large N, so discrete and continuous center averages agree exactly. Restore the removed Fourier tails using the whole signed trace estimate of c089dbcc, with C chosen large enough to give any fixed polynomial accuracy. This is a uniform error on q_m^corr as a function of its center, not an absolute error multiplied by an exponentially large unsigned two-root family. The triangle inequality in L² of centers yields (1), without assuming E_m=O(1/N).

## 2. Exact leading two-root overlap
For each true ordinary root y write
    Q_y=sym(P_s(y)J),    A_y=I/2+i Q_y,
with determinant invariant det Q_y=−1/4 as in c089dbcc. Use the corrected mark's leading Gaussian K_(N,y)(y−c). For two roots y,z put d=y−z, B_(y,z)=A_y+overline(A_z)=I+i(Q_y−Q_z). Fourier orthogonality under the continuous center gives exactly
    O_N(y,z)=∫ K_(N,y)(y−c) overline(K_(N,z)(z−c)) dc
       = N^-2 Σ_(k∈Z²) exp(−π k^T B_(y,z) k/N) exp(2π i k·d)
       = N^-1 (det B_(y,z))^-1/2
                Σ_(ℓ∈Z²) exp[−πN(d−ℓ)^T B_(y,z)^-1(d−ℓ)] .    (2)
The last step is the same complex Gaussian Poisson summation with Re B=I. Use the continuous square-root branch at Q_y−Q_z=0. In particular Re B^-1 is uniformly positive by the actual stable cone bounds, and the leading overlap is exponentially localized in d at the Planck scale.

For the full corrected kernel, in the notation of c089dbcc set b_(0,0)(X)=1 and b_(0,ν)=0 for ν≠0. The exact overlap is
    O_N^corr(y,z)=
      Σ_(0≤j,l≤3) N^(-(j+l)/2)
        Σ_(|ν|≤3j, |η|≤3l)
          b_(j,ν)(X_y) overline(b_(l,η)(X_z))
              (2π i sqrtN)^(-|ν+η|) ∂_d^(ν+η) O_N(y,z).         (3)
In the derivative B_(y,z) is held fixed and only the difference argument d varies. Both Fourier factors have the same real K^ν multiplier after conjugating the second one (its Fourier character reverses); hence there is no spurious derivative sign. Formula (3) is the exact integral of the two finite differential corrected kernels, even though their coefficients depend on full finite orbit-relative graph data. Gaussian derivative factors add only fixed relative polynomials in sqrtN dist(d,Z²), with a uniform decaying Gaussian bound from Re B^-1.

Thus the complete signed optical energy is
    E_m^corr=Σ_(y,z∈Fix F^m) β_m(y) overline(β_m(z)) O_N^corr(y,z).
This equality is at fixed N,m, using absolutely convergent Gaussian Fourier series and the finite root family. It retains all distinct and repeated label pairs, no independent root law or selected relative cycle.

## 3. Leading local chirp cancels, full diagonal baseline
The actual stable and unstable tangent lines in TRACE1524 are C¹ with uniform derivatives and angle separation, so ||Q_y−Q_z||≤C dist(y,z). For nearest-lift d=r/√N with |r|≤C sqrt(logN), write ΔQ=Q_y−Q_z. Uniformly there
    B^-1=I−iΔQ+O(|d|²),
    (det B)^−1/2=exp[−(i/2)tr ΔQ+O(|d|²)].
Apart from exponentially small nonnearest lattice terms, (2) becomes
    N^-1 exp(−π |r|²)
     exp[i(π r^T ΔQ r−(1/2)tr ΔQ)+O(|d|²(1+|r|²))].
Thus the leading local relative phase is at most O(N^-1/2(|r|+|r|³)): the two common stable chirps **cancel** at a Planck encounter to leading order, rather than producing a new O(1) oscillatory cancellation between two ordinary long-root phases. The finite corrections of (3) are O(N^-3/2) times fixed relative Gaussian polynomials on this local window (all b coefficient norms are fixed-order bounded). No replacement of (3) by its real leading Gaussian in the complete signed root sum follows from these pointwise bounds.

At equality y=z, B=I. The leading diagonal overlap equals N^-1[1+O(e^-cN)]. Moreover the correction polynomial of order j in the actual ε=N^-1/2 expansion of c089dbcc has parity (−1)^j in K: each phase exponent coefficient at ε^j has K-degree j+2, the half-density degree j, the feedback degree j−2, and all products preserve parity. Hence all terms in (3) with j+l odd vanish at d=0 by the exact symmetric Fourier lattice. The first nonzero correction has j+l≥2 and contributes O(N^-2), uniformly on the diagonal. Summing with the true positive squared half-density mass of TRACE1496,
    Σ_y |β_m(y)|²=1+O(e^-cm),
gives the exact whole diagonal baseline
    Σ_y |β_m(y)|² O_N^corr(y,y)=1/N+O(N^-2)+O(e^-cm/N).          (4)
This includes each actual ordinary rooted point once, including proper-period repetitions if present, with no primitive-orbit reweighting.

## 4. Centered variant and what offdiagonal value is actually needed
The zeroth coherent Fourier mode of the exact corrected mark is 1/N (k=0 has exact terminal ratio one, higher corrections vanish). Thus ∫q_m^corr=N^-1Σ_y β_m(y) and the centered coherent energy has the same exact signed representation with O_N^corr(y,z) replaced by O_N^corr(y,z)−N^-2. Its diagonal baseline differs from (4) only by N^-2 Σ|β|². The same norm error (1) holds after centering.

For an arbitrary unitary V the exact coherent frame identity is
    E(V)=N^-2 Σ_k |G_k|² |Tr(W_k V)|²
        = |Tr V|²/N² + N^-2 Σ_(k≠0)|G_k|² |Tr(W_k V)|² .
Thus the noncentered frame energy is an unknown low-Weyl signed return observable, not just the unmarked trace, and (4) is not by itself its value. As a reference, for Haar conjugation of deterministic V one has E averaged over that conjugation equal to (N+|Tr V|²)/(N(N+1)) by the Haar-sphere second projector moment. For CUE U and m≥N the usual Haar trace second moment yields 2/(N+1), not 1/N (here 2/(N+1) is the natural order 1/N). Therefore a blanket assertion that every noncentered offdiagonal is o(1/N) would even have the wrong CUE target. Centering subtracts the unmarked |Tr U^m|²/N² piece and leaves the centered low-Weyl response.

The local geometry does not itself evaluate the remaining global phase β_m(y) overline(β_m(z)) for y≠z. Nearby roots at a single date need not share an itinerary at most long dates; their full action holonomies cannot be replaced by the local quadratic terminal chirp. Pointwise Gaussian tails also cannot be multiplied by the entire unsigned exponential two-root count. The exact kernel (3) and equivalence (1) state the genuine remaining signed Planck near-root problem. No claim is made that generic distinct-root actions cancel or that the centered/noncentered energy attains its CUE value, nor Sine₂/J₂.

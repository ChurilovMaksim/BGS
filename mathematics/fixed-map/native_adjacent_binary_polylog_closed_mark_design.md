# Polylogarithmic exact native closed-pulse designs using an adjacent binary mark

**Registry:** BGS-TRACE-2046. The analytic proof and finite constituent verification are distinct.

**Scope.** The added observation in the adjacent-offset gap can be realized by one independent binary low-offset choice per mark in the true native product. For any prescribed fixed collection of balanced or mixed tensor degrees, a sufficiently large **fixed** arithmetic residual alphabet and that one bit suffice for superpolynomial Haar-moment comparison in polylogarithmic clock length, even conditional on the **full ordinary native gauge closure modulo \(N\)**, not merely closure modulo the residual alphabet. For all fixed orders simultaneously one may take any diverging residual alphabet however slowly it grows. The extra low bit is essential to this proof; no single deterministic mark path or removal of that bit is asserted.

## 1. Statement

Preserve the literal zero-characteristic \(U_N=e^{iN10^{-80}A_N}M_N\), odd \(N\), raw primitive \(Z=T_N(0,1)\). Let \(K\mid N\) be odd, \(h=N/K\). At each date \(j=0,\ldots,d-1\) prescribe a low offset \(0\le b_j^0<h\), independently draw \(u_j\) uniform modulo \(K\) and \(\epsilon_j\) uniform on \(\{0,1\}\), all independent, and set
\[
 b_j=b_j^0+h u_j+\epsilon_j\pmod N,\qquad
 Y=(Z^{b_{d-1}}U_N)\cdots(Z^{b_0}U_N).
\]
When \(h>1\) these are exactly \(2K\) distinct equally likely physical phases at each date, including the seam \(b_j^0=h-1,\epsilon_j=1\). Retain the originally sampled \(u_j,\epsilon_j\) when later conditioning; no carry is forgotten.

Use the actual native closed Weyl gauge of [TRACE-1967, §1 (1)–(3)](native_closed_weyl_gauge_translated_kick_bridge.md):
\[
 a_0=0,\qquad a_{j+1}=C a_j+b_jv_0\pmod N,\qquad v_0=(0,1),
\]
where \(C\) is the symplectic Weyl-label native cat, with trace 6, determinant 1, and \(v_0,Cv_0\) a basis modulo every odd \(N\). The ending condition is \(a_d=y\), for arbitrary \(y\bmod N\), especially exact closure \(y=0\). There are absolute constants \(c_1,C_1>0\) such that
\[
       \left|N^2\Pr(a_d=y)-1\right|
                     \le C_1N^2 e^{-c_1 d/\log(2N)}
\]
for every \(d\ge2\) (the bound is informative at long enough clocks). For every fixed \(p,q\) with \(p+q\ge1\), there are \(K_0,N_0,c_{p,q},C_{p,q}>0\), independent of \(K\ge K_0\), offsets and target, such that at \(N\ge N_0\) and \(d\gg(\log N)^2\) with the preceding relative closure error at most \(1/2\),
\[
 \left\|\mathbb E[R_{p,q}(Y)\mid a_d=y]-\Pi_{p,q,N}\right\|
             \le C_{p,q}N^2 \exp(-c_{p,q} d/(\log N)^2),
\]
where \(\Pi_{p,q,N}\) is the Haar \(U(N)\) fixed-tensor projection. Balanced degree uses the actual place permutations and fixed unequal degree has zero invariant space for sufficiently large \(N\).

In particular \(d=\lceil(\log N)^4\rceil\) gives a superpolynomial matrix moment comparison for every fixed degree with \(K\ge K_0(p,q)\). At genuinely fixed \(K\), one can choose it to cover any finite preassigned collection of degrees, but this does not assert a universal degree-independent fixed alphabet. Along \(N=41^n\), any sequence \(K_N=41^{k_n}\to\infty\), \(1\le k_n\le n\), however slowly it diverges, works for **every** fixed degree at this same polylog clock. For example eventually choose \(k_n=\lceil\log\log\log(N)/\log 41\rceil\) with lower cutoff 1. No growth lower bound such as \(\exp((\log N)^\gamma)\) is needed.

At target \(y=0\), the actual product \(\widetilde Y_a\) of translated literal kicks, without the inserted phases, satisfies \(Y=\Gamma(b)\widetilde Y_a\) with scalar unit phase by TRACE-1967. Thus \(\widetilde Y_a\) has every asserted **balanced** comparison, in particular provides the shorter exact native preparation of TRACE-2011 and all consequences using its fixed balanced moments. At mixed unequal degrees the statement concerns the marked \(Y\); a quadratic scalar cocycle need not disappear after removing it.

## 2. A contraction for a genuine three-mark block

Denote \(R_{p,q}\) by \(R\). For any high-mark character \(c_j\in\mathbb Z/K\) and any unit-modulus weights \(\chi_j(0),\chi_j(1)\), the one-date weighted expectation is exactly
\[
 A_j=\tfrac12\sum_{\epsilon=0}^1\chi_j(\epsilon)
                R(Z^{b_j^0+\epsilon})P_{c_j}R(U_N),
 \qquad
 P_c=K^{-1}\sum_{a=0}^{K-1}e_K(-ca)R(Z^{ha}).
\]
Weights for the high and low sampled variables may additionally have an overall unit constant per date. This is simply the finite Fourier character identity with independence of those two variables; when \(b_j^0+\epsilon=h\), the exact action of \(R(Z^h)\) on \(P_c\) is retained, not replaced by zero. No phase-weight hypothesis is needed beyond unit modulus.

Restrict to the actual Haar complement; every factor preserves it in balanced degree. In unequal fixed degree work on the whole space. For any unit \(x\) consider the product \(A_2A_1A_0 x\), a weighted average over eight low bit branches. Jensen in Hilbert norm squared gives
\[
           1-\|A_2A_1A_0x\|^2
                   \ge 2^{-3}\sum_{\epsilon_0,\epsilon_1,\epsilon_2}
                        \left(1-\|B_\epsilon x\|^2\right),
\]
where \(B_\epsilon\) is the unweighted branch operator. Unit weights do not affect branch norms. Delete the final unitary \(R(Z^{b_2^0+\epsilon_2})\) and take \(x'=R(U_N)x\) as initial vector. Each branch has exactly the true norm of
\[
  P_{c_2} R(U_N Z^{b_1^0+\epsilon_1})P_{c_1}
        R(U_N Z^{b_0^0+\epsilon_0})P_{c_0}x'.
\]
Moving the intervening unitaries back gives its three common-frame projectors, with the original chronology and actual offsets of TRACE-2043. Take \(\epsilon_1=\epsilon_2=0\) and both \(\epsilon_0=0,1\). Call their squared losses \(L_0,L_1\). If a three-projector branch has loss \(L\), the first projector defect of \(x'\) has square at most \(L\), the second at most \(2L\), the third at most \(3L\), by orthogonal squared losses and Cauchy–Schwarz. Therefore the sum of the four common-frame squared defects needed in TRACE-2043, using the first branch's three and the second branch's second, is at most \(6L_0+2L_1\). The adjacent observer has phase residue \(c_1\), the same high character on both branches. Invariance of the complement under \(R(U_N)\) permits direct use of that theorem.

The positive average gap from TRACE-2043 now forces
\[
              L_0+L_1\ge c/(\log N)^2
\]
on the balanced complement and \(\ge c\) in unequal degrees. Each branch was counted with probability \(1/8\) in Jensen, so
\[
                         \|A_2A_1A_0\|\le1-c'/(\log N)^2
\]
on the stipulated space, uniformly over every exact Fourier calendar and every low bit weight. The unbalanced constant could be taken larger; a common log-squared lower bound suffices. Group into \(\lfloor d/3\rfloor\) disjoint triples; unused factors are contractions. For all sufficiently large \(d\) the resulting bound is \(C\exp(-c_{p,q}d/(\log N)^2)\). This product estimate is for the true independent native marked product, with just one additional bit, not for averaging all low cosets.

## 3. Full modular closure has nearly uniform probability

Here is a self-contained Fourier estimate for the closing condition. Expand
\[
      a_d=\sum_{j=0}^{d-1} C^{d-1-j}v_0 (b_j^0+h u_j+\epsilon_j).
\]
For a character \(\ell\in(\mathbb Z/N)^2\), the high-mark average vanishes unless \(\ell\cdot C^{d-1-j}v_0\equiv0\bmod K\) for every \(j\). Two consecutive exponents suffice since \(v_0,Cv_0\) have unit determinant. Thus only \(\ell=K\ell'\) with \(\ell'\bmod h\) remain. If \(h=1\) there is no nonzero remaining character and closure is exactly uniform. Otherwise for \(\ell'\ne0\) the modulus of the residual product is
\[
                \prod_{j=0}^{d-1} |\cos(\pi x_j/h)|,\qquad
                x_j\equiv\ell'\cdot C^j v_0\pmod h,
\]
where \(x_j\) uses the centered integer representative. The prescribed offsets only contribute a scalar phase and have not been randomized.

Every consecutive block of \(B_h=\lceil A\log(2h)\rceil\) indices for a sufficiently large absolute \(A\) contains \(|x_j|\ge h/16\). Otherwise the congruence \(x_{j+2}-6x_{j+1}+x_j=0\bmod h\), by Cayley–Hamilton, would be equality in integers throughout the block, since the absolute value of the left side is less than \(8h/16<h\). No two consecutive residues both vanish for \(\ell'\ne0\) by the same basis property. Renumber this block from zero. For \(\lambda=3+2\sqrt2>1\) the integer recurrence gives
\[
 x_j=A_+\lambda^j+A_-\lambda^{-j},\quad
 A_+=\frac{x_1-\lambda^{-1}x_0}{\lambda-\lambda^{-1}},\quad
 A_-=\frac{\lambda x_0-x_1}{\lambda-\lambda^{-1}}.
\]
The product \((x_1-\lambda^{-1}x_0)(x_1-\lambda x_0)=x_1^2-6x_0x_1+x_0^2\) is a nonzero integer: otherwise irrationality of \(\lambda\) forces both initial integers zero. The initial centered values have magnitude at most \(h/2\), hence \(|A_+|\ge c_0/h\) and \(|A_-|\le C_0h\) with absolute constants. Taking \(j\le B_h-1\) large enough, the lower bound \(c_0\lambda^j/h-C_0h\lambda^{-j}\) exceeds \(h\) for sufficiently large fixed \(A\), uniformly including the finite smallest odd moduli by increasing \(A\). This contradicts the small representatives in the block.

Each complete disjoint block therefore costs a factor at most \(\cos(\pi/16)<1\) in absolute value; other factors are at most one. Since \(B_h\le C\log(2N)\), the nonzero character modulus is at most \(C_1 e^{-c_1d/\log(2N)}\). Fourier inversion with \(N^2\) possible characters proves the stated relative probability estimate at every target. It used the real cat recurrence, not any prime-field distribution assumption or exponential-length order of the modular cat.

## 4. Exact conditional tensor comparison and the new length scale

Insert the elementary Fourier formula for the indicator of \(a_d=y\) into the operator expectation. For each of the \(N^2\) characters \(\ell\), the date factor weight separates as
\[
 e_N\!\left(\ell\cdot C^{d-1-j}v_0\, b_j^0\right)\,
 e_K\!\left(\ell\cdot C^{d-1-j}v_0\,u_j\right)\,
 e_N\!\left(\ell\cdot C^{d-1-j}v_0\,\epsilon_j\right).
\]
These are exactly the admissible constant, high-character and low-bit weights from §2 (take the high projector index to be the negative of the coefficient in the displayed character). On the invariant complement the product contraction thus applies to every Fourier term, with zero dependence on the conditioning target. The triangle bound including the normalization is
\[
       \frac1{N^2\Pr(a_d=y)}\,N^2 C
                              e^{-c_{p,q}d/(\log N)^2}.
\]
Once \(N^2\Pr(a_d=y)\ge1/2\) this is the claimed estimate. On the balanced invariant span the actual conditional representation is identically the identity, since **every** physical word fixes the span exactly. This is important: for the full closing condition there are many nonzero Fourier characters with zero high calendar; no assertion of a unique surviving zero high character is necessary. For unequal degree the full bound holds, because fixed degrees below \(N\) have no nonzero-charge determinant invariants.

At the displayed polylog clock all relative closure errors and fixed-degree conditional errors decay faster than every power of \(N^{-1}\). Taking traces costs at most \(N^{p+q}\) and yields the mixed marked trace moment \(\mathbf1_{p=q}p!+O_A(N^{-A})\), for each fixed allowed degree and every fixed \(A\); the Haar balanced rank is \(p!\) once \(N\ge p\). Thus along any diverging residual alphabet the marked trace converges in law to a standard circular complex Gaussian, by all fixed moments, their boundedness at higher even degrees and moment determinacy. Along a sufficiently large **fixed** alphabet this conclusion is a comparison of any predetermined finite list of moments; full moment convergence at one fixed \(K\) has not been shown. In the closed translated product, the balanced operator and radial trace comparison remain valid for the scalar-gauge reason in §1.

The same three-block contraction also accommodates an exact separately surjective system of \(k\) high-coordinate affine constraints modulo \(K\) and \(\ell\) binary affine constraints modulo 2, **instead of** the full \(N\)-closure above. Its fibre probability is exactly \(K^{-k}2^{-\ell}\); expanding those characters gives the analogous error \(C K^k2^\ell e^{-c_{p,q} d/(\log N)^2}\), and adding a trace costs \(N^{p+q}\). We do not assert this factorized probability for simultaneous arbitrary high/low constraints and full gauge closure.

**Limits.** This is an exact native auxiliary preparation and a true finite-alphabet moment expansion. Neither its marked trace distribution nor its improved closure-conditioned calibration evaluates the trace of the original deterministic single word. The binary marks are independent inputs, not a phase perturbation sent to zero in operator norm after forming the Heisenberg-time product. No fixed zero-word conditioning, scalar cocycle conditioning beyond balanced gauge invariance, dimension-uniform three-observer gap, BGS limit, or external scientific priority claim follows.

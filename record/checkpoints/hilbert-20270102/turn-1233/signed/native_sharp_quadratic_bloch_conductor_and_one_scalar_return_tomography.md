# The exact quadratic Bloch conductor and one bare-scalar calibration for all true period amplitudes

Fix the actual \(d=41^n\ge41\) and its normalized comb family \(V_{d,\chi}(t)\) as in e14aa73e. Put \(e(z)=e^{2\pi i z}\), and use \(K\subset\overline{\mathbb Q}\), a number field. For any positive integer \(H\), allow all Bloch coordinates in \((H^{-1}\mathbb Z/\mathbb Z)^2\); the integral base permutation and its inverse preserve the set. Let \(\mathscr T_{d,H}\) denote the field over \(K\) of the bare and true entries at only \(0,\tau\), or the larger field allowing all rational time multiples and all coupling derivatives. Then, for either choice and every \(d,H\),
\[
                  \boxed{\quad\mathscr T_{d,H}\cap\overline{\mathbb Q}
                              =K(i,\zeta_{dH^2}).\quad}                   \tag{1}
\]
In particular even if \(H\) and \(d\) are not coprime the conductor here is the **product** \(dH^2\), not their lcm or a linear bound in \(H\). The field description, rather than a minimal conductor if \(K\) already contains extra constants, is meant. Taking any prime set \(P\) (even infinite), all denominators supported on \(P\), and all 41-tower levels gives the exact constants \(K(i,\mu_{41^\infty},\mu_{P^\infty})\). Thus adding all 41-primary Bloch data to the full zero-fibre tower does not enlarge its algebraic constants at all. The bound excluding true critical or full remainder formulas over all prime-to-period probes in f58af47c remains valid; none of these field computations estimates their magnitudes.

**One-scalar physical consequence.** At ANY fixed positive clock \(m\), let \(s=s_m\) be the actual exponent of the returning-sheet group. Besides its complex scalar return traces at \(\tau\) on its own returning sheets, it suffices to measure a **single bare matrix entry on one of those same sheets** to recover each genuine \(\beta_{d,m}(x;\tau)\) and all actual masked pair sums by field arithmetic. No full matrices, derivatives, operator diagonalizations, externally supplied roots of unity or probes on labels not returning at this clock are needed. As usual for pair sums, a complex scalar reading supplies its conjugate (or its two real components; equivalently supply the reverse scalar return on the same sheet). There is no assertion of necessity of all the trace scalars or of numerical conditioning.

## 1. Evaluate the original one-step kernel on the correct rational comb

Write the incoming label \(\chi=(\alpha,\delta)\) in the representatives \(0\le\alpha,\delta<1\). Its outgoing second coordinate is \(\delta'=\{4\alpha+3\delta\}\), since \(T=L^{-T}=S^T\). For input site \(j\) and output site \(l\) set
\[
        r=j+\delta,\quad p=l+\delta',\quad w=p-3r-4\alpha\in\mathbb Z.
\]
Let \(M_{\chi}=V_{d,\chi}(0)\) in the same common normalization that gives the prescribed raw \(M_d\) on the zero fibre. Then exactly
\[
 (M_{\chi})_{lj}=\frac1{\sqrt d}\,
 e\!\left(\frac{3d w^2-(3p^2-2pr+3r^2)}{8d}\right).                    \tag{2}
\]
No continuous choice of independent phases for the various sheets is allowed here. To verify (2), apply the plane kernel \(e(1/8)\sqrt d\,e[-d(3Q^2-2Qq+3q^2)/8]/2\) of the original odd-comb proof (2.8) to the normalized input comb of TRACE1242 §1. Split its integer sum modulo the large period \(B\) chosen there. On the support representative \(Q=p/d\) the phase for its residue \(a\), after removing the factor \(e[-(3p^2-2pr+3r^2)/(8d)]\), is
\[
                         e(-3d a^2/8+a w/4).
\]
It is 4-periodic since \(w\) is an integer. The comb normalizations and coefficient \(4/(dB)\) from Poisson summation therefore reduce the matrix prefactor to \(e(1/8)/(2\sqrt d)\) times the sum over \(a=0,1,2,3\). Common physical zero-fibre normalization multiplies the plane matrix by \(i\), since for \(d\equiv1\bmod8\) its \(00\) plane entry is \(-i/\sqrt d\) (compare also the original odd-comb (4.4)). Directly at the four classes of \(w\bmod4\),
\[
            \frac{i\,e(1/8)}2\sum_{a=0}^3 e(-3d a^2/8+aw/4)=e(3w^2/8),
\]
which proves (2). In particular the eighth-root factor and both half-shift signs cannot be dropped during the computation even though they cancel in the simplified formula. This uses the genuine plane kernel and is not interpolation of a finite table of numerical angles.

Since \(p=3r+4\alpha+w\), the phase in (2) also equals
\[
 \frac{1}{d}\left(\frac{3(d-1)}8 w^2-3r^2-2r(4\alpha+w)-3\alpha w-6\alpha^2\right).     \tag{3}
\]
Here \(8\mid d-1\). Thus for \(H\)-denominator coordinates every normalized bare entry is a \(dH^2\)-th root of unity divided by \(\sqrt d\). The twisted kick entries are in \(\mathbb Q(i,\zeta_{dH^2})\) as well: relative to the zero-fibre raw mode one multiplies by \(e(k\delta/d)\) and a boundary factor \(e(\pm\alpha)\) if the translated site exits the position range. The fixed ordinary-half correction is already included in the zero-fibre dictionary. Finally \(\sqrt d\in\mathbb Q(\zeta_d)\). The finite spectral theorem, the Taylor series in the coupling and Lindemann–Weierstrass first-nonzero Taylor quotient in aae55c19 establish the upper inclusion in (1), allowing poles at zero, conjugates and coupling derivatives. No algebraic closure of the kick spectrum is used for this upper bound.

For the converse, the zero-fibre two-time field supplies \(i,\zeta_d\) already at all levels by the exact unique raw high-frequency coefficient e14aa73e §2. For \(H\ge2\), use the two *bare* entries \(j=0,\ l=\lfloor4\alpha+3\delta\rfloor\) on inputs \((\alpha,\delta)=(0,1/H),(1/H,1/H)\); both indices are legal since \(0\le l\le7<d\), and \(w=0\). After dividing by \((M_0)_{00}=1/\sqrt d\), (3) gives
\[
                          E_1=e(-3/(dH^2)),\qquad E_2=e(-17/(dH^2)).
\]
Therefore \(E_1^6/E_2=e(-1/(dH^2))\), recovering a primitive root exactly. The case \(H=1\) is the already included zero-fibre calculation. This proves (1), as well as the directed-union claims by finite dependence of any field expression.

## 2. A single returning bare scalar is sufficient

For the fixed actual \(m\), f58af47c computes from \(S^m-I\) that the sheet \(\chi=(1/s,0)\) actually returns with maximal order \(s=s_m\) (in this model \(s\ge2\)). Measure just \(z=(M_\chi)_{\lfloor4/s\rfloor,0}\). This time (3) gives
\[
                       z=d^{-1/2}e(-6/(d s^2)),\qquad
                       d z^2=e(-12/(d s^2)).
\]
Hence the ordinary field \(\mathbb Q(z)\) contains the entire group of \(s\)-th roots of unity, including the specific Fourier primitive \(e(1/s)\). Indeed the order of the last displayed root is \(d s^2/\gcd(12,d s^2)\); adjoining the rational root \(-1\) gives a cyclic root group of order the lcm of this integer and 2, divisible by \(s\). For an odd prime dividing \(s\) at most its single factor in 3 is lost from \(s^2\); at 2 the exponent after this lcm is at least \(\max(1,2v_2(s)-2)\), which is at least \(v_2(s)\) for every \(v_2(s)\ge1\). A subgroup of the complex roots of unity of order divisible by \(s\) contains \(\mu_s\). This argument does not assume even that \(\sqrt d\) is supplied.

The genuine twisted return trace at each character of this clock is the finite Fourier transform of the actual grouped physical amplitudes on \(G_m\) (TRACE1242 §1, TRACE1958 §1). The inverse transform uses \(1/|G_m|\) and fixed character values in \(\mu_s\). These have just been recovered inside the same one-scalar field. Therefore the inverse row for every \(x\) is a rational expression in the measured \(z\) and the actual return traces. Products with their conjugates and sums over any fixed original finite sector mask give the claimed pair observables; complex conjugates of elements of \(\mu_s\) already lie in that same group. This sharpens the positive *measurement list* in f58af47c; retain the earlier negative theorem and its independent two-column mechanism. It concerns a fixed known comb gauge and a finite readout experiment, not predictions from the single untwisted cold spectrum or proof of its BGS statistics.

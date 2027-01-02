# Any short real recurrence fails at positive density in every logarithmic sub-half interval of the original flight front

Fix \(p\ge1\) and \(0<a<b<\eta\) in the genuine proportional lower-half strip of 65ef97c7/5cb7581a. For every sufficiently large tower \(N=41^n\) and every actual band clock \(5N/4\le m\le7N/4\), set \(u_l=\Re U(m,l;10^{-80})\), the real part of the unheated, unmarked, once-counted existence of a maximal mutual flight of length at least \(l\) on distinct primitive pair geometries, with no optional radical exclusion. There exist \(c,C>0\) and a fixed integer \(B<\infty\), depending on the fixed parameters but not \(N,m\), as follows. In **every** interval \(I\) of \(L\ge C\log(2N)\) consecutive integer durations with \(-bN\le2l-m\le-aN\) on \(I\), there are at least \(cL\) centers \(l_0\) whose windows \([l_0-B,l_0+B+p-1]\) are pairwise disjoint and contained in \(I\). Each true matrix
\[
           [u_{l_0+t+j}]_{-B\le t\le B,\ 0\le j<p}
\]
has column rank \(p\) over the reals. Consequently, for **every** nonzero real \(\alpha\in\mathbb R^p\), even one depending on the entire observed true array, at least \(cL\) distinct \(l\) in that interval have
\[
                     \sum_{j=0}^{p-1}\alpha_j u_{l+j}\ne0,\qquad
                       l,l+1,\ldots,l+p-1\in I .                          \tag{1}
\]
The same windows work for all filters. In particular no short real constant-coefficient recurrence can even agree on \(1-o(1)\) of the physical thresholds in any such interval. A fixed sufficiently small fraction of arbitrary row erasures still leaves the \(p\) true columns independent. For \(p=2,\alpha=(1,-1)\) this gives positive density of genuinely disjoint nonzero exact duration masses in **every logarithmic interval**, not just on a fixed macroscopic interval. Coefficients in (1) need not be algebraic. These are exact-rank and nonvanishing conclusions. No lower size, conditioning or sign transfers to the native two-body observable.

The source 5cb7581adee17abeb89ce95391faf341397ae732935fc4d6bf950db7896fd5e6 proves one extensive full-rank threshold progression per clock; dad6b450d80aae829a25f508b15e30634cf05d18da6a169171fc498abac1e2b5 proves positive density of individually nonzero exact durations on each fixed proportional interval by fixed-order isolated peaks. Neither one large determinant nor one specified real difference makes every short real filter nonzero at a positive density in every logarithmically long window. The argument here replaces one good scalar with a uniformly injective convolution experiment for each parity, and controls anomalously large competing peaks locally without charging one logarithmic neighborhood separately for every high valuation.

## 1. A finite, uniformly injective sampling of each parity profile

Use the full bare formula (2) in 5cb7581a, including its uniform \(O(e^{-cN})\) error and the actual unmarked roots:
\[
 \Re U(m,(m+q)/2;0)=-\frac{4m^2}{\pi^2N^2}\sum_{d\ge1}K_{d,N}J_d(q)+O(e^{-cN}),
 \quad q\equiv m\pmod2,\quad |q|\le\eta N.
\]
Write \(\lambda=3+2\sqrt2,\ T=\log_\lambda(A N)\) for its fixed positive \(A\), \(T_d=T-\log_\lambda(1-\lambda^{-d})\), and \(H(z)=\int_{z/\lambda}^z\sin(t)/t\,dt\). For \(0\le\theta\le1\) put \(h_\theta(v)=H(\lambda^{\theta-v})\) and \(g_{\theta,s}(t)=(h_\theta*h_\theta)(s+2t)\). These real sequences are uniformly exponentially summable (with a polynomial times an exponential for the convolution), since \(|H(z)|\le C\min(z,z^{-1})\) by the small argument bound and integration by parts. The integer \(s\) will lie in a fixed finite set. Every coordinate depends continuously on \(\theta\), as does each shifted sequence in \(\ell^1(\mathbb Z)\).

Every \(g_{\theta,s}\) is nonzero, including BOTH parities. At an integer \(M\) sufficiently large, the lattice interval \(\theta\le v\le M-\theta\) has at least \(M-2\theta-1\) integers. Both arguments of \(H\) there are at most 1; each annulus integral is at least \((1-\lambda^{-1})\sin(1)\) times its argument. Their product is therefore at least a fixed positive multiple of \(\lambda^{2\theta-M}\). The two exterior tails have total absolute value at most \(C\lambda^{2\theta-M}\), since each gains \(\lambda^{-2r}\) at distance \(r\) outside that interval. Thus \((h_\theta*h_\theta)(M)>0\) for all sufficiently large \(M\), uniformly in \(\theta\). No sign assumption for the large-argument annulus is made.

For any nonzero \(g\in\ell^1(\mathbb Z)\) its \(p\) translates \(g(t+j),0\le j<p\), are linearly independent on \(\mathbb Z\): its continuous Fourier transform is nonzero somewhere (integrate against individual characters to recover the nonzero coefficient), hence on an interval. A vanishing combination would make a nonzero trigonometric polynomial vanish there. Apply this to each \(g_{\theta,s}\), all unit vectors \(\alpha\) on the real Euclidean sphere and all the finitely many \(s\). By compactness, there are a single \(B\) and \(\varepsilon>0\) such that
\[
 \max_{|t|\le B}\left|\sum_{j<p}\alpha_j g_{\theta,s}(t+j)\right|
                  \ge\varepsilon \qquad(\|\alpha\|_2=1).                  \tag{2}
\]
Indeed each instance is nonzero at some finite \(t\); half its attained strictly positive value works in an open neighborhood of that instance, and a finite subcover works simultaneously. This also covers a filter that exactly cancels the leading low-frequency exponential tail: one is not dividing by its value at \(\lambda^{-2}\).

For a slip \(d\) choose \(q_d\) nearest to \(2T-d\) at parity \(m\), with a fixed tie convention. Write \(\theta_d=T_d-\lfloor T_d\rfloor\), \(s_d=d+q_d-2\lfloor T_d\rfloor\). These \(s_d\) are in a fixed finite set, since \(|q_d-(2T-d)|\le1\) and \(T_d-T\) is uniformly bounded for all \(d\ge1\). Directly shifting the summation index in the genuine \(J_d\) gives
\[
              J_d(q_d+2t+2j)=g_{\theta_d,s_d}(t+j).
\]
For \(d'\ne d,\ |t|\le B,\ 0\le j<p\), the global two-sided convolution bound from dad6b450 (3) or \(|H(z)|\le C\min(z,z^{-1})\) yields \(|J_{d'}(q_d+2t+2j)|\le C_{B,p}e^{-\gamma|d'-d|}\) with a fixed \(\gamma>0\) independent of \(B,p\). Thus (2) is a uniform large-peak minor mechanism for the whole compact family, not a numerically guessed preferred minor.

## 2. Positive density of isolated fixed-order peaks in EVERY logarithmic interval

The true bare Gaussian weights are \(K_{d,N}=1\) off \(5\mid d\), and \(K_{d,N}=41^{2\min(n,1+v_{41}(d/5))}\) otherwise. Below \(s\) denotes a fixed chosen valuation order, independent of the previous bounded convolution index \(s_d\). Write \(P=5\cdot41^s\). Consider a consecutive real \(d\)-interval \(J\subset[aN/2,2bN]\) of length \(E\ge C\log(2N)\). We show that at least \(cE/P\) distinct \(d\in J\) of the form \(d=P h,\ 41\nmid h\) satisfy
\[
  \sum_{d'\ne d} K_{d',N}\,e^{-\gamma|d'-d|}\le C_*,                     \tag{3}
\]
with \(C_*\) independent of \(s\) for all sufficiently large \(N\) after \(s\) is fixed. Start with \((40/41)E/P+O(1)\) candidates. For \(0<|e|<41^s\), \(K_{d+e,N}\le C(1+|e|)^2\) by the literal valuation formula. Outside \([aN/4,3bN]\), \(K_{d',N}\le N^2\) and the exponentially decaying total tail is \(o(1)\) uniformly; at the two ends of the interval the distances are at least \(aN/4,bN\).

In the remaining region every \(u=v_{41}(d'/5)\) on \(5\mid d'\) is at most \(U_N=O(\log(2N))\); choose a fixed \(C_0>4\log(41)/\gamma\) and \(R_N=C_0(U_N+1)\). Delete a candidate if a \(d'\) there satisfies \(41^s\le|d'-d|\le C_0(u+1)\). An exclusion is only possible if \(u\ge A_s=\lceil41^s/C_0\rceil-1\). Choose \(E\ge C R_N\) (the stated logarithmic condition ensures this). Let \(u_0=\lceil\log_{41}(E+2R_N+2)\rceil\). Among indices of **all** valuations \(u\ge u_0\), there is at most ONE \(d'\) in the \(R_N\)-enlargement of \(J\): they are all multiples of \(5\cdot41^{u_0}\), whose spacing exceeds the full enlarged length. Such an exceptional center deletes at most \(1+2R_N/P\) candidates, at most \(E/(20P)+1\) if \(C\) is large enough. This simultaneous charge for nested high-order centers is why one loses \(O(\log N)\), not \(O((\log N)^2)\), in localization.

For \(A_s\le u<u_0\), the number of centers at this valuation within distance \(C_0(u+1)\) of \(J\) is at most \(1+(E+2C_0(u+1))/(5\cdot41^u)\). Each forbids at most \(1+2C_0(u+1)/P\) candidates by their spacing. Thus these individual charges total at most
\[
 C E\,41^{-A_s}\bigl(1+(A_s+1)/P\bigr)
       +O\!\left(1+\log(2E)+(\log(2E))^2/P\right).                         \tag{4}
\]
Indeed \(u_0=O(\log(2E))\), the geometric moment sums with no \(E\) are bounded, and the isolated \(+1\)'s cost only the last term. The constants here do not increase with \(s\). As \(P\) grows exponentially in \(s\) but \(41^{A_s}\) is doubly exponential, the first term is at most \(E/(20P)\) for all sufficiently large fixed \(s\). The additive term is \(o(E/P)\) uniformly for \(E\ge C\log(2N)\) as \(N\to\infty\) after that choice. Hence a fixed positive fraction survives in every \(J\), independent of its position. For survivors and \(41^s\le|e|\) the remaining \(K_{d+e,N}\) are at most \(\exp(\gamma |e|/2)\) in the extended region (or are 1). Together with the near and outside bounds this proves (3). No control of the signed observable by a bare or mean absolute weight at the *physical* coupling has been assumed; this is purely a bare arithmetic witness.

## 3. Stable bare blocks, exact native specialization, and order of choices

In a physical interval \(I=[l_-,l_+]\) as in the statement, use the slip interval
\[
 J=[\,2T-(2l_+-m)+D,\ 2T-(2l_- -m)-D\,],\qquad D=2B+2p+5.
\]
It has length \(E=2(L-1)-2D\), eventually comparable to \(L\) and contained in \([aN/2,2bN]\). All centers \(l_d=(m+q_d)/2\) from \(J\) have every \(l_d+t+j\) in \(I\). Fix \(p\); first choose \(B,\varepsilon\) from (2) and the off-peak constant, then choose \(s\) sufficiently large for (4), for \(P>4B+2p+8\), and for
\[
          41^{2(s+1)}\varepsilon>2\sqrt p\,C_{B,p}C_*+2 .
\]
Then choose \(C\) large and \(N\) sufficiently large. The neighborhoods in \(I\) are disjoint because different candidate \(d\)'s differ by at least \(P\) and their rounded \(q_d\)'s differ by at least \(P-2\). For \(n>s+1\), every retained center has \(K_{d,N}=41^{2(s+1)}\). Removing the common nonzero factor \(-4m^2/(\pi^2N^2)\), the **full** bare block differs in each entry from this multiple of \([g_{\theta_d,s_d}(t+j)]\) by at most \(C_{B,p}C_*+o(1)\), by (3) and the unmarked exponential bare error. By (2) the true bare rectangular block is injective: a real unit vector has max output at least \(K_{d,N}\varepsilon-\sqrt p\,C_{B,p}C_*-o(1)>0\). In particular it has an actual nonsingular \(p\)-row minor. Neither these rows nor the values of the minors need be identified with the same rows at different centers.

At fixed \(N,m\) the exact unmarked masks in those rows are functions of raw finite conjugacy labels, independent of the real coupling parameter. Their original real amplitudes and each chosen minor have finite algebraic-frequency exponential-polynomial representations, as checked in TRACE1958/0ebb4245 §4 and 35f649fb/5cb7581a. Conjugation of a real-part expression reverses its frequencies. Nonzero determinant at zero implies nonzero at the literal nonzero algebraic \(10^{-80}\) by the same Lindemann–Weierstrass specialization. Apply to the determinant *before* choosing a real filter: there is no invocation of transcendence with arbitrary possibly transcendental coefficients \(\alpha\). Every one of the \(cL\) true blocks has full rank there. Disjointness gives (1), and deleting fewer output rows than the number of blocks cannot destroy all the minors. A different nonzero filter may even be used in each whole block; no corresponding assertion for a separately chosen filter at each row is intended.

No unrestricted order growing with \(N\), scale below \(C\log N\), numerical rank at the native coupling, universality, or cold total signed band limit is asserted. The positive-density rows measure exact failure of any fixed-width linear prediction, not a quantitative transfer from this flight sector to the full spectral law.

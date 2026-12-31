# Deterministic flux of zeros escaping the circle under attractive secular heat

For the actual finite unheated eigenangles of any \(U\in U(N)\), let \(D^-_{N,s}(w)=\sum_j a_j e^{2\pi^2s j(N-j)/N^2}w^j\) as in the [fixed-age exclusion theorem](native_fixed_age_mean_root_sine_exclusion_and_inverse_mahler.md). Write \(m_N(s)\) for the number of roots strictly inside the disk and \(L_N(s)=\int_0^{2\pi}\log|D^-_{N,s}(e^{i\theta})|\,d\theta/(2\pi)\). Roots are counted with multiplicity. These are deterministic functions of the unheated polynomial. For \(s\ge r\ge0\),
\[
 m_N(s)\ge m_N(r),\qquad
 L_N(s)^2-L_N(r)^2\ \ge\ 4\pi^2\int_r^s (m_N(u)/N)^2\,du
       \ \ge\ 4\pi^2(s-r)(m_N(r)/N)^2.                                \tag{1}
\]
The constant in front of the integral cannot be increased uniformly, including in even dimension: for \(N=2,D_0=(1-w)^2\), \(D^-_{2,s}=1-2e^{\pi^2s/2}w+w^2\), \(m_2(s)=1\) for \(s>0\), \(L_2(s)=\operatorname{arcosh}(e^{\pi^2s/2})\sim\pi\sqrt{s}\) as \(s\downarrow0\). The result itself applies in every dimension, including the odd native tower and N=1.

**Consequence for the actual unheated map.** If the common-origin native spectra converge weakly to unit Sine\(_2\), then there is an absolute \(c>0\) (depending only on that target law and the microscopic time convention) such that, for **every** prescribed sequence \(s_N\to\infty\),
\[
 \liminf_{N\to\infty} L_N(s_N)/\sqrt{s_N}\ge c>0.                       \tag{2}
\]
This is not a switch to evaluating a random comparison. The input to (2) is the exactly computable full original secular polynomial with the displayed one-parameter coefficient weights. Indeed apply (3) of the fixed-age theorem at one single fixed age, e.g. \(r=1\), to get \(\liminf_N m_N(1)/N\ge c_1>0\). Equation (1) now yields (2) with \(2\pi c_1\). Thus an independently established native \(L_N(s_N)=o(\sqrt{s_N})\) along any diverging sequence/subsequence would refute weak Sine\(_2\) on that subsequence. No unheated pair moments are needed for this implication and no such upper estimate is claimed here.

**Proof.** The angular entire lift obtained by factoring out the nonvanishing central harmonic from (2) obeys ordinary heat \(\partial_s F=\tfrac12\partial_x^2F\) up to a scalar. Its complex zeros \(z_j=x_j+i y_j\) (modulo horizontal period \(N\)) correspond to \(w_j=e^{2\pi iz_j/N}\). At regular ages the finite sine factorization and implicit differentiation give
\[
 \dot z_j=-\sum_{k\ne j}(\pi/N)\cot(\pi(z_j-z_k)/N).
\]
Self-inversivity gives conjugation of the lifted zeros and \(L_N=(2\pi/N)T\), \(T=\sum_{y_j>0}y_j\), by Jensen and the unit-modulus endpoints. In \(T'\) all interactions between two upper zeros cancel by oddness. Every remaining term from \(y_j>0\), \(y_k\le0\) is nonnegative, explicitly
\[
 \frac{\pi}{N}\frac{\sinh(2\pi(y_j-y_k)/N)}{\cosh(2\pi(y_j-y_k)/N)-\cos(2\pi(x_j-x_k)/N)}.
\]
In particular the conjugate of \(z_j\), at the same real coordinate modulo \(N\), contributes \((\pi/N)\coth(2\pi y_j/N)\ge 1/(2y_j)\), by \(\tanh v\le v\). Consequently \(2TT'\ge T\sum_{y_j>0}1/y_j\ge m_N^2\) by Cauchy–Schwarz. If there are no upper zeros the inequality is interpreted as \(0\ge0\).

The finite exceptional ages cause no gap. The discriminant of this degree-\(N\) polynomial is a polynomial in \(v=e^{2\pi^2s/N^2}\) because \(j(N-j)\) is integral. It is not identically zero since at \(v=0\) the two endpoint terms give a simple clock. Thus only finitely many exceptional ages occur, and \(T\) is continuous there by continuity of roots and nonvanishing endpoints. Near a real zero of exact multiplicity \(k\ge2\) at age \(s_*\), compare \(s_*+h\) and \(s_*-h\) by the two Gaussian convolutions. On scale \(x=x_*+\sqrt h\,u\), after division by \(h^{k/2}\) the local polynomials converge to a nonzero constant times \(\mathbb E(u+G)^k\) and \(\mathbb E(u+iG)^k\), respectively, by the elementary split in the preceding source. The latter is the probabilists' Hermite polynomial with \(k\) simple real roots: its Rodrigues formula and integration by parts make it a degree-\(k\) orthogonal polynomial for the positive standard Gaussian on the whole line, so it must have \(k\) distinct sign changes. The former is \(i^k\mathrm{He}_k(u/i)\), with all simple pure imaginary roots, of which exactly \(k\bmod2\) are real. Rouché on disjoint disks, conjugation, and a fixed surrounding disk containing exactly the collision multiplicity give that all \(k\) roots before the event are real and only \(k\bmod2\) after it are real. Nonreal collisions remain off the axis locally. Thus \(m_N\) never decreases, with its event-time value equal to its left value for a real collision. The finite discriminant set, continuity of \(T^2\), and integration on the intervening regular intervals establish (1). The coefficient and root formula at the opening double collision gives the stated sharpness.

The nonincrease of real zero counts under one-dimensional real heat is classical; no novelty for the zero-number principle is claimed. The submitted quantitative flux is the conjugate-pair coercivity of the entire lifted physical secular evolution, and its consequence at arbitrary diverging ages is conditional only on the **original weak** limit, not on pair UI or thermalization of a different ensemble.

# A negative two-date layer from genuinely interior resonances

**BGS-TRACE-704.**
Use the original literal physical map, the exact support extraction
(X3), and the actual geometric complementary and translated pairs.
Keep \(N=7^n\), \(q,L=T_n/q\) as in [Y1](physical_native_resonant_active_interior_dates.md), and the same canonical window.
For each \(m\) divisible by L in the band, prescribe the two dates
\[
 t_2=L\left\lfloor \frac{m}{2L}\right\rfloor,\qquad t_1=t_2-L.
\]
Both dates tend to the middle of the clock on the scale N.
All three positive gaps \(t_1,t_2-t_1,m-t_2\) are multiples of L,
and \(t_1>H_k+C\log N\) for any fixed C eventually, since
\(L=o(N)\) and the existing cutoff has a fixed gap from one half.
At the exact support requiring positive order at **both** dates
and nowhere else, the signed canonical complementary limit is
\[
                   -\frac{48755638960}{145385420427}
                     =-0.33535438984737\ldots .
\]
On the translated family it is zero. This negative layer cancels
the positive diagonal sublayer of the growing resonant one-date
sum from Y3. It is not a sum over all two-date or all higher
supports, and not the full required compensation.

## ZD1. Full fold with both available dates

Keep the outer A fixed. With both dates available the principal
trace is
\[
     \tau_N(M^{t_1}K M^{t_2-t_1}K M^{m-t_2}K^{-1}),
\]
apart from the scalar \(O(N^{-1})\) centering term. Each bare factor
has raw Weyl support on the same coarse H and coefficient
\(\ell^1\) norm at most q by C4. In any monomial, move the coarse
Weyls to the right by exact covariance. The product becomes, up
to a unit scalar, two translated \(K\)'s and one translated
\(K^{-1}\), followed by a single centered raw Weyl. Translation
means the real-torus translation of the original ordinary symbol;
no comparison of physical maps has been made.

The first coefficient of its real short-time action is
\(f=g(\cdot+y_1)+g(\cdot+y_2)-g(\cdot+y_3)\). It is uniformly
nonconstant over **all** real translations \(y_i\).
Indeed its coefficients at \((1,0),(2,0)\), divided by the
respective nonzero coefficients of g, are \(z_1'+z_2'-z_3'\)
and \((z_1')^2+(z_2')^2-(z_3')^2\), where here the \(z_i'\)
are the corresponding unit coordinate phases, not the Floquet
centering scalar. The relation between these two differences
gives
\[
  2\le |(z_1')^2+(z_2')^2-(z_3')^2|
           +3|z_1'+z_2'-z_3'|.
\]
The two literal harmonic moduli are at least \(1/20\) and
\(1/400\); hence one action coefficient at first order has
modulus at least \(1/800\). The three-pulse eikonal and
amplitude use the same analytic strip and bounds as in P3's
four-pulse estimate (translations preserve the Fourier norms,
and the frequency one-norm here is smaller). In particular
on the disk \(|\tau|\le10^{-16}\) the action norm is at most
\(100|\tau|\), uniformly in the three translations. Cauchy
there bounds the first-order remainder by
\(10^{20}|\tau|^2\) at the literal coupling, so the surviving
harmonic remains nonzero. Compactness of the translation family
and the dense irrational-line finite-type argument of P4 give
a uniform derivative type for the action.

The normalized trace of the packet with any final raw Weyl mark
is consequently \(O(N^{-\epsilon})\). One may obtain it by exact
ordinary symbol folding and periodic Poisson: the mark adds a
linear frequency and a translation of the analytic amplitude;
there are a bounded number of aliases of size \(O(N)\), all
bounded by van der Corput of order at least two, and the remaining
aliases by repeated integration by parts. The conclusion is
uniform in the three translations and in the mark. Paying the
three coarse \(\ell^1\) factors gives \(O(q^3N^{-\epsilon})\).
For sufficiently small fixed \(\delta\) the squared sum of
these hybrids over \(O(q)\) choices of m tends to zero, with
centering included.

## ZD2. Actual geometry without changing the midpoint label

The two dates are both before \(k/2\), with a separation L.
At each compatible return character rotate the same self-fibre
prefix as in X4. Its bare field is evaluated at integer labels
\[
     Z=n+T^{t_1}v_1+T^{t_2}v_2
\]
with absolute coefficient weight
\(|a_n\kappa_{v_1}\kappa_{v_2}|\).
The \(\kappa\) are the exact original kick coefficients; their
retained radius is \(.06N\) as in Y2. The tail costs only
polynomial factors by the unique-offset-residue bound of X6,
not the number of deck classes. The full root product bounds
with coefficient \(\ell^1\) at most \(CN^3\) leave all R5
collision and primitive deletes exponentially small.

For a forward translated strip, the exact bare quotient
closure forces
\[
  Nw+n'-T^{-j}n
   +T^{t_1}v'_1+T^{t_2}v'_2
   -T^{t_1-j}v_1-T^{t_2-j}v_2=0.
\]
Indeed the left side belongs to the quotient lattice and its
eigen-coordinate product is \(O(N^2\lambda^{t_2+j})=o(\lambda^k)\).
All four exponential dates are positive and
\(t_1-j\gg\log N\) throughout \(j\le H_k\).
Choose \(J=C_0\log N\). If \(j>J\) and \(|j-L|>J\), the four
positive exponents are mutually separated by at least J.
Starting at the largest, compare unstable coordinates to force
that integer coefficient zero by the binary norm; repeat in
decreasing order. All four v labels vanish.

If \(j\le J\), form the two clusters
\(v_i'-T^{-j}v_i\) at exponents \(t_i\).
Their stable coordinates are bounded by \(CN\lambda^J\).
The \(t_2\) cluster's unstable coordinate is at most \(CN\lambda^{-L}\)
by the separation, hence its product is smaller than the nonzero
binary norm. Remove it, then use \(t_1\gg J\) to eliminate the
other cluster. Thus \(v_i'=T^{-j}v_i\), and Cauchy applies to
both exact Weyl coefficient pairs.

Finally if \(|j-L|\le J\) and \(j>J\), \(t_2\) is separated
above the cluster at \(t_1\) and forces \(v'_2=0\).
The sole potentially paired cluster is
\(v'_1-T^{L-j}v_2\) at \(t_1\), with stable coordinate
\(O(N\lambda^J)\) separated from the bottom \(t_1-j\)
by \(j\gg J\); its product again forces it zero. Thus
\(v'_1=T^{L-j}v_2\) and the bottom \(v_1=0\).
In every case the remaining n' is the unique centered residue
for n and w unique, so all these lags have tested subtotal
at most a fixed constant by Cauchy in n and each independent
paired kick label. The transpose is its conjugate. For deck
zero at lag zero, the same separated exponents force equality
of both kick labels and \(n=n'\), giving normalized HS bound
one for the bare root square sum plus an exponentially small
tail. Thus O(N) same-orbit lags have O(N) subtotal before
normalization. In all, there are \(O(q)\) clocks, so translated
and same-orbit removals cost \(O(q/N)=o(1)\). The unrestricted
imprimitive shores are exponentially small by W17 and the uniform
bare all-character bound at every inserted integer label, as in C3.
Therefore the both-available hybrid is negligible on the actual
complement as well.

## ZD3. Exact support and the diagonal one-date mass

Exact support is both-available minus the two singleton-available
profiles plus empty, by (X3), on each actual geometric pair set.
The repeated empty band here is negligible. The two
singleton-available profiles are the corresponding cases of Y1–Y2,
since both gaps around either date lie in the same resonant list.
When \(m/L\) is odd, the two gaps about \(t_2\) differ by L, and
the two around \(t_1\) differ by 3L. Since 3 is a unit modulo 7,
at least one of either gap pair has bare energy at most \(q^{-2}\);
the same holds for \(t_1\) when \(m/L\) is even (difference 2L).
The sum of these errors over \(O(q)\) clocks is negligible.
For even \(m/L\) the gaps at \(t_2\) are equal, and the surviving
singleton contributes \(|z_{m/2}^0|^4\).
The omitted bare valuations outside the resonant list are
summable as in Y3, so its limit is the positive diagonal
\[
 D=\lim_{n\to\infty}\sum_{a>0}w_*(2a/7^n)|\tau_{7^n}(M^a)|^4.
\]
The same valuation decomposition now has deficit weights \(7^{-4r}\).
For odd \(u=7^{r+1}\) the even inner indices carry exactly half of
\(S(u)\), because \(v\mapsto u-v\) flips parity and preserves
\(w_*(3v/u)\). Subtracting the multiples of seven between valuation
levels gives
\[
 D=\frac12(1-7^{-4}) B(7^{-4})
   =\frac{48755638960}{145385420427},
\]
with \(B\) from Y3. The minus in the displayed theorem is the
exact support subtraction, not a phase-averaged convention.

## ZD4. Match the entire resonant one-date layer, not just its diagonal

There is also a geometric matching of the **whole** growing one-date
resonant list \(\mathscr T_N\) for which the opposite two-date
contribution has limit exactly minus the positive constant of Y3.
For each resonant clock m, split its positive multiples t of L
at \(k/2\), \(k=m+1\). Within each half pair adjacent dates (gap L).
If a half has odd cardinality, leave the extreme closest to its
endpoint unpaired: the first left date \(L\) or the last right
date \(m-L\). The selected two-date supports are distinct, the
paired dates always lie on the same side of the midpoint, and
the number of supports over the band is \(O(q^2)\).
The unpaired one-date *bare* product has a gap L and thus one
factor \(|z_L^0|^2=q^{-2}\); there are \(O(q)\) clocks. Its
total is \(O(1/q)\), with the true-geometric replacement error
already controlled by Y1–Y2.

The full folded both-available energies are power-small after
summing \(O(q^2)\) tests, by exactly ZD1, shrinking \(\delta\)
if needed. The leading nonconstant phase estimate is uniform over
the two dates because all three gaps are multiples of L, including
the middle gap L, and translations do not affect the action bounds.
The centering correction is negligible. We give the geometric
argument where these dates might lie before some translated lag.

On the first half, write \(t_2=t_1+L\), and use ZD2's exact bare
strip equality. Every term's positive unstable date is among
\(t_1,t_2,t_1-j,t_2-j\); the latter two can now be negative.
All positive exponents away from the listed close pairs are removed
successively by the same quadratic norm. In particular at
\(j>J\), \(|j-L|>J\), the two primed coefficients vanish after
removing any larger, separated positive powers; those primed
exponents exceed \(L\gg J\), so low exponents near zero do not
interfere with their deletion. Away in addition from the
\(J\)-neighborhoods of \(t_1,t_2\), each surviving unprimed label
has negative exponent \(\le -J\), or is zero. In that case all
finite matches lie in the whole strip: their extra unstable
coordinates are bounded by \(.12N\lambda^{-J}\), and their
stable coordinates by \(.12N\lambda^j\), with the two exterior
centered labels still leaving a fixed margin below 4. Thus the
complete finite signed fold is bounded in absolute value by
\(C|\kappa_0|^2\), by unitarity and the two vanished primed kicks.

At the \(O(J)\) lags near \(t_1\) or \(t_2\) but not near L,
both primed kicks still vanish; simply charge
\(C N^2|\kappa_0|^2\) per lag, summing the up to two free kick
labels by their \(\ell^1\) norms and using the single centered
residue for n' at fixed n and kick labels. At \(j\le J\)
the two close-pair equations are as in ZD2, giving cost at
most one. In the lags \(j\) within J of L, the highest primed
label \(v'_2\) vanishes and the cluster at \(t_1\) forces
\(v'_1=T^{L-j}v_2\); the unrelated \(v_1\) may simply be
charged its \(\ell^1\) norm O(N) if it is close to the origin
in exponent. The coupled kick coefficients cost at most one
by Cauchy; even without the factor \(|\kappa_0|\) the subtotal
is \(O(N)\). These statements hold for the suffix upon exchanging
stable and unstable, exactly as Y2. The same-orbit rotor diagonal
and global imprimitive argument are unchanged. Total translated
and same-orbit cost for all paired supports, after dividing by
\(N^2\), is at most
\[
  C q^2 N^{-2}\bigl(N|\kappa_0|^2+
             N^2(\log N)|\kappa_0|^2+N\log N\bigr)=o(1),
\]
since \(\kappa_0=O(N^{-1/9})\) and \(\delta\) is small. R5
collisions and nonprimitive exclusions are exponentially small.

Now apply exact-support inclusion--exclusion on each actual
geometric pair set. The both-available term and repeated empty
term have vanishing total energy. The two negative singleton
terms cover every resonant interior date except for the harmless
two extreme possibilities per clock. Hence the selected matched
two-date signed true-complement subtotal tends to
\[
                  -\frac{80600387828744}{10071566693925}.
\]
It cancels the entire positive growing one-date subtotal of
Y3 at leading order. This particular pairing selects only
\(O(q^2)\) of the many double supports; the full true remainder
is not the sum of these selected families.

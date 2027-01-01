# A single real bounded same-height observation recognizes the original unmarked cold law

For an arbitrary deterministic circular N-spectrum (with multiplicities), root it by one uniform common angle and unfold to radian spacing 2 pi. Denote by X_N the resulting periodically extended unweighted counting measure. For the true unweighted normalized trace put
\[
 m_N(z)=i\,\operatorname{tr}_N[(I+q_N(z)U_N^*)(I-q_N(z)U_N^*)^{-1}],\qquad
 q_N(z)=\exp(i\theta+i z/N),\quad \Im z>0.
\]
This is a nonconstant upper-half-plane Herglotz function even at repeated labels. Define a *single real bounded profile* by
\[
 b_m(z)=\frac{m(z)-m(i)}{m(z)-\overline{m(i)}},\qquad
              O_m(t)=\Re\big[b_m(t+i)\overline{b_m(1+i)}\big].                  \tag{1}
\]
Every value uses only three actual normalized scalar traces at the **same radius** exp(-1/N) and unfolded offsets 0,1,t. No auxiliary direction is sampled, no anchor denominator tending to zero is inverted after observing (1), and no phase or vertical derivative is measured. The unweighted statistic is invariant under every fixed real Möbius automorphism of the target upper half-plane: the two b-values rotate by the same phase. Schwarz--Pick gives \(|O_m(t)|\le |t|/[\sqrt{5}\sqrt{t^2+4}]\).

**Recognition theorem.** Let Y be *any* stationary simple point process of two-sided component density 1/(2 pi) almost surely (in radians). For every fixed finite interval I of positive length, however short, including intervals not containing the auxiliary offset 1,
\[
  X_N\Rightarrow Y \quad\Longleftrightarrow\quad
  (O_{m_N}(t))_{t\in I}\Rightarrow (O_{m_Y}(t))_{t\in I}.                        \tag{2}
\]
Here Y's observable uses its own ordinary unmarked real meromorphic Cauchy transform normalized arbitrarily by real affine changes of its chart, explicitly below; right convergence is weak law in the real uniform norm on the compact closure of I. Rational dense finite-dimensional observations suffice by bounded analytic equicontinuity. In particular (2) applies verbatim to the literal fixed-strength unheated BGS tower and Y=unit Sine_2 in radian units. It is not a claim that the actual bounded profile matches Sine. It does not impose a separate native density, no-collision, pair-UI, escaped-phase or reflection assumption.

The mechanism is a global rigidity statement: if two infinite simple two-sided finite-positive-density unmarked Cauchy transforms differ by a nonaffine target Möbius transformation, their pole configurations are two translates of **the same regular clock**. Mere interlacing does not usually have this consequence; the second list of *unit residues* forces a constant-coefficient second-order linear ODE for the entire canonical product. For general native subsequential inputs the required simplicity and rate of the original labels follow *inside* the inverse proof rather than being assumed.

## 1. Normalization is continuous even at vacuum

For any stationary locally finite integer counting measure X of finite intensity, its point count in [-R,R] is O_X(R) almost surely for R large by the ergodic theorem. For X nonempty define a real anchored chart
\[
    m_X(z)=2\int_{\mathbb R}\big[(x-z)^{-1}-x/(1+x^2)\big]\,X(dx).
\]
The integral away from bounded sets converges absolutely and locally uniformly off the real poles since the subtracted kernel is O_z((1+x²)^-1). It is upper Herglotz and real meromorphic across the line, with residue -2 times the multiplicity at each site. A real additive constant is immaterial. On vacuum prescribe \(m_\varnothing(z)=z\), the projective limit chart, **not** a proposed physical pole at the origin.

For the periodic finite counting measure in this unfolding, the finite normalized chart
\(\widetilde m_N=(m_N-\Re m_N(i))/\Im m_N(i)\) has the identity
\[
 \widetilde m_N(z)=\int_{\mathbb R\cup\{\infty\}}\frac{1+xz}{x-z}\,d\nu_N(x),\qquad
 \nu_N(dx)=\frac{(1+x^2)^{-1}X_N(dx)}{\int(1+s^2)^{-1}X_N(ds)}.                 \tag{3}
\]
Each circular log kernel is a cotangent: \(N^{-1}\cot[(x-z)/(2N)]\), with residue -2 and all translated poles spaced 2 pi N. The symmetric cotangent partial fraction expansion, after subtracting the real part at i, gives (3); equivalently its positive Herglotz measure consists of precisely those atoms, and it has no linear term since each finite cotangent remains bounded as the height tends to infinity. The integrand in (3) is continuous on the one-point compactification for every upper z and equals z at infinity; convergence is uniform on compact z-sets.

The uniform origin gives exactly \(E X_N(dx)=dx/(2\pi)\); hence the original X_N are locally tight and all sublimits are stationary with expected intensity at most 1/(2 pi). The *unnormalized* weighted measures in (3) have expected tail at most C/R outside [-R,R], even if local counts lose first moment. Thus on a joint subsequence their finite-measure limit equals precisely \((1+x^2)^{-1}X\) with no mass at infinity (test continuous cutoffs, then Markov). On outcomes where X is nonempty the denominator limit is strictly positive, giving its normalized chart (3). On vacuum, local vague convergence of integer counting measures to zero means no finite labels remain on each fixed compact eventually in a pathwise realization of a converging subsequence. Every normalized probability sublimit in (3) is then supported only at infinity, giving exactly z. These arguments can be made in a joint Skorokhod realization of local counts, weighted measures and normalized compactified probabilities, or by subsequential uniqueness of their joint laws. Thus on every weak unmarked subsequence the profiles converge jointly with X to those of m_X, locally uniformly, even through vacuum. No continuity of a ratio of two zero weights is presumed. Schwarz--Pick/Cauchy on larger compact sets yields common local Lipschitz bounds for the bounded b_N, hence for (1).

In fact \(O_m(1)=|b_m(1+i)|^2\le1/5\). In every stationary finite-intensity limit one has the precise atom detector
\[
                 \Pr(O_{m_X}(1)=1/5)=\Pr(X=\varnothing).                         \tag{4}
\]
The vacuum chart z attains equality. Every nonempty stationary configuration has almost surely infinitely many distinct sites in both directions (the distinct-site stationary process on any zero-density component is empty), so its real meromorphic m is not an automorphism with at most one pole. Strict Schwarz--Pick between i and 1+i gives strict inequality. This is a true positive scalar detection of vacuum, not an estimate of whether the literal large-N tower actually has vacuum mass.

## 2. A real profile on any short interval recovers the target Möbius orbit

For any nonconstant upper Herglotz m set \(C_m(z)=b_m(z)\overline{b_m(1+i)}\). If two profiles (1) coincide on I then their real-analytic real traces \(\Re C_m(t+i)\) coincide for all real t by uniqueness for real-analytic functions. The bounded harmonic extension of that horizontal-line trace to the higher half-plane is unique (shift the Poisson formula for bounded harmonic functions, or use the disk and ignore the single point at infinity). Hence the two bounded analytic functions have identical real parts there, and differ by an imaginary constant only. Analytic continuation to i and \(C_m(i)=0\) fix the constant. If \(C_m(1+i)>0\), both \(|b_m(1+i)|\) are the same nonzero number. Consequently the original b's differ exactly by a unimodular constant and the m's differ exactly by one real Möbius automorphism. Conversely the automorphism changes b only by a target rotation, so (1) is unchanged. This recovers the projective class without knowing a hidden absolute holomorphic phase.

For the specified Y, \(m_Y(1+i)=m_Y(i)\) has probability zero. For a fixed configuration the analytic function \(m_Y(z+1)-m_Y(z)\) has isolated zeros unless it is identically zero. In the latter case its pole list, with multiplicities, is 1-periodic. A nonempty 1-periodic unweighted simple counting measure has a positive integer number of sites per radian interval of length 1; this contradicts Y's pathwise density 1/(2 pi). Under horizontal translation m_Y changes covariantly up to a real anchor, which drops out of equality of its two values. Stationarity and Fubini over one shift therefore give the zero probability. This uses the offset 1 strictly smaller than the target mean radian spacing 2 pi. We do not make a blanket assertion for arbitrary high-density periodic comparison inputs.

## 3. Automatic de-collision and the two-flat-spectra ODE

Suppose the profile law of an extracted stationary limit X of mean label intensity <=1/(2 pi) equals Y's on I. By disintegration over the common profile on standard Borel spaces, couple two complete configurations with exactly the same profile. The target's anchor is nonzero almost surely, and §2 implies \(m_X=\phi\circ m_Y\) for a sample-dependent real upper-half-plane automorphism. Vacuum is impossible, since composing a Möbius automorphism with another cannot produce a function with Y's infinitely many poles. For an affine \(\phi\) the two distinct support lists are identical. For a nonaffine \(\phi\), X's distinct support is exactly the set where \(m_Y\) takes the finite real value mapped to infinity; every old Y pole is now removable. Between successive Y poles the real derivative \(m_Y'(t)=2\sum_{s\in Y}(s-t)^{-2}\) is strictly positive and the limits at the two ends are minus and plus infinity. Thus exactly one X site lies in each Y gap, including both unbounded *directions* of this two-sided list. In either case X distinct-site density is 1/(2 pi) almost surely. By stationarity and its finite first intensity the spatial ergodic theorem identifies the expected distinct-site intensity with that value. Since X's total label intensity is at most that value, the nonnegative stationary excess multiplicity measure has mean zero and vanishes almost surely. Thus X is simple without assuming a native pair bound, and has full unit component density. The argument does not require the auxiliary coupling itself to be stationary, only the true stationary marginal laws.

For a simple real locally finite two-sided pole list Z with O_Z(R) count up to radius R, the real genus-one product
\[
   P_Z(z)=z^{\mathbf1_{0\in Z}}
          \prod_{x\in Z\setminus\{0\}}(1-z/x)e^{z/x}
\]
has only its designated simple real zeros and order at most one. For clarity, its maximum logarithmic modulus on radius R is O_Z(R log(2+R)): sum the elementary log upper bounds on |x|<=2R using linear growth and partial summation, and on |x|>2R use \(O(R^2\sum |x|^{-2})=O_Z(R)\). Its logarithmic derivative differs from \(-m_Z/2\) by a real constant since the differences of the two regularizing terms are O(|x|^-3). The ordinary entire derivative of the product has order at most one by Cauchy's estimate.

Write P=P_Y and Q=P_X. A nonaffine real Möbius relation between these logarithmic derivatives can be written
\[
      Q'/Q=\frac{aP'+bP}{cP'+dP},\qquad c\ne0,\quad ad-bc\ne0,                   \tag{5}
\]
with constant coefficients. At a zero of P the entire denominator \(D=cP'+dP\) is nonzero by simplicity. Away from the zeros of P, D vanishes at the real level of m_Y. There are no nonreal such points, since m_Y maps the upper half to the upper half and the lower to its reflection. These zeros are simple by the strict real derivative already proved, and they coincide with X. Thus D and Q, both of order <=1, have exactly the same zeros with multiplicity. Hadamard factorization gives \(Q=e^{\alpha z+\beta}D\). Substituting into (5) yields
\[
               cP''+(d+\alpha c-a)P'+(\alpha d-b)P=0 .                           \tag{6}
\]
A repeated characteristic root gives an exponential times an affine polynomial and cannot give infinitely many real zeros. Thus P is a sum of two different exponentials with both coefficients nonzero. Its infinitely many roots are all real only if the two characteristic exponents differ by a nonzero pure imaginary number and the exponential-coefficient ratio has modulus one. Its roots are then a full regular clock. D, being a fixed constant combination of P and P', is a sum of the same two exponentials; neither coefficient can disappear since it has infinitely many zeros. Its real zeros form another translate with the same spacing. This proves the claimed rigidity. In an affine case the supports already agree, so the two simple configurations coincide.

On the regular-clock event the spacing must be 2 pi in these units. By stationarity of each marginal, conditional on being such a clock its phase is uniform modulo 2 pi. The coupling has either the same nonclock configuration at both sides or two such clocks; hence the marginal laws coincide, including clock mixtures. This completes the inverse in (2). The forward implication was §1. Without the upper mean bound, integer repetition of every site changes m by a positive scalar and is exactly invisible to (1); without stationarity two translates of the same regular clock can be indistinguishable. These are genuine sharp restrictions. The observation equivalence on a short interval is exact, with no numerical inverse-conditioning bound.

For an actual scope check, the nonzero shrinking arithmetic 41-adic corridor has proven weak limit of distinct-site density \((5/41)/(2\pi)\) and genuinely repeated labels. By the same interlacing and nonnegative-excess argument its profile law on every fixed positive-length interval must differ from the simple Sine target. Compactness of (1) and determination by bounded finite-coordinate polynomials imply the existence of a bounded finite-offset test distinguishing those limits. No numerical value of a new fixed-strength detector or literal asymptotic equality is being manufactured. Prior Clark curvature/flat-seed papers concern their own scalar or finite spectral inverses; the observation here uses the raw closed unmarked trace and discards its *entire* target Möbius orbit.

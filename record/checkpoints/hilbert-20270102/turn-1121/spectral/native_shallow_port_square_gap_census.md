# A finite, dimension-free square-gap law for genuine shallow resonances

**Physical input and scope.** Take any deterministic circle unitary of degree $N\ge2$, including the literal unheated BGS matrix at fixed nonzero coupling. We give the proof first for simple spectra and handle all multiplicities in §3a; simplicity in particular holds on the native $41^n$ tower by BGS-FM-008. Open it by deleting ONE genuinely Haar unit vector, not by drawing a new matrix or replacing its time series. In the simple case use radian angles $\theta_j$ for the boundary points of the scalar Schur field (the conjugation convention only reflects all angles). Set $e_j=Nw_j$ with $w_j$ the port spectral weights in the closed eigenbasis. Write $g_j=N(\theta_{j+1}-\theta_j)$ in cyclic order and $F_N(s)=N^{-1}\#\{j:g_j\le s\}$. For every inner zero $a$, denote its depth by $b=-N\log |a|$; count also the obligatory center zero at infinite depth, so there are $N$ zeros. The others are the conjugate true compression eigenvalues. Put $D_{N,v}(d)=N^{-1}\#\{a:b\le d\}$ and $D_N(d)=\mathbb E_vD_{N,v}(d)$. All estimates below are finite. They concern actual eigenvalues, not singular values of a nonnormal matrix.

**Theorem.** Uniformly in the matrix and dimension, for $0<s\le1,d>0$,
\[
 F_N(s)\,[1-C m(s+s^2/d)]\le D_N(d),\qquad
 m(x)=\min\{1,x(1+\log_+(1/x))\}.                                      \tag{1}
\]
For $0<d\le s^2$,
\[
                   D_N(d)\le F_N(s)+C(d/s^2)^{1/3}.                     \tag{2}
\]
Both sides have coefficient one on the raw empirical fraction. In particular for any moving $d\downarrow0$, $F_N(s_-)\,(1-o(1))\le D_N(d)\le F_N(s_+)+o(1)$ whenever $s_-\ll\sqrt d\ll s_+\le1$; no averaging of dimensions, TI, moment assumption on original gaps or uniform integrability of original counts. Thus absence of a positive fraction of arbitrarily shallow poles and absence of a positive fraction of vanishing actual gaps are equivalent with explicit two-parameter bounds. Applied with the actual half-plane census and late absorption of d67a6082 (Neumann, turn-2355), this gives a deterministic CLOSED-spacing test for that speed/no-loss clause of the unheated criterion. Its *conditional odd phase* remains a separate unsolved requirement, and no small-gap estimate for the actual map is inferred.

## 1. Two exact marginal identities

Write $H(z)=\sum_j w_j(\zeta_j+z)/(\zeta_j-z)$, $S=(H-1)/(H+1)$, $\zeta_j=e^{i\theta_j}$. Its finite Blaschke zeros are the above $a$'s with multiplicity; indeed partial fractions/cofactors of the original rank-one compression identify the $N-1$ nontrivial factors, with conjugation determined by the choice of boundary points. At each zero $H(a)=1$, so for $P_a(t)=(1-|a|^2)/|e^{it}-a|^2$
\[
               A_{aj}=w_j P_a(\theta_j),\qquad
               \sum_j A_{aj}=1,\qquad\sum_a A_{aj}=1.                    \tag{3}
\]
For the last equality the argument derivative of the finite product is $W(t)=\sum_aP_a(t)$; the residue at the simple point $S(\zeta_j)=1$ gives $W(\theta_j)=1/w_j$ by angular differentiation. Positive weights make the field cyclic. In particular each term of (3) is at most one. Every actual adjacent closed gap $I_j$ carries exactly one turn $\int_{I_j}W(t)dt/(2\pi)=1$: between consecutive 1-crossings the phase increases by $2\pi$. Finally at a uniformly chosen boundary angle $S(e^{it})$ has Haar circle law, since $S(0)=0$, and all nonconstant positive powers have zero mean by analyticity. Thus $|H|$ has the absolute standard Cauchy law there, in particular $\Pr_t(|H|>L)\le C/L$. This last statement is exact for every fixed positive-weight realization, not a phase-independence assumption.

## 2. Each small gap demands a shallow pole in summed winding mass

For an arc $I$ of angular length $u=g/N$, $g\le1$, with left endpoint $t_0$, one has for every $b\ge d$
\[
 \int_I P_a(t)\frac{dt}{2\pi}\le \frac{C}{N}(g+g^2/d)P_a(t_0).         \tag{4}
\]
Here $a=0$ is included. To see it put $l=|e^{it_0}-a|$. If $l\ge2u$, the integrand is at most four times its left value. Otherwise $l<2u$, $1-|a|\le l<2u\le1$, and $1-|a|^2\ge c\min(b/N,1)$. Hence $P_a(t_0)\ge c\min(b/N,1)/u^2$. If $b/N\le1$ this gives $1\le C(g^2/(bN))P_a(t_0)$; if $b/N>1$, $1\le C u^2P_a(t_0)\le C uP_a(t_0)$. Use total integral one. This proves (4), including the harmless possible equality $2u=1$.

Write $a_0=s+s^2/d$. By (3),(4) broad poles carry at most $C a_0/e_j$ turns in $I_j$ if $g_j\le s$. We may include $b=d$ in the upper bound on the broad complement. Disjointness and positivity give $ND_{N,v}(d)\ge\sum_{g_j\le s}(1-Ca_0/e_j)_+$. For a true complex Haar port the marginal $e_j$ has density $(N-1)/N\,(1-e/N)^{N-2}$ on $0<e<N$, bounded by one (also for $N=2$). Splitting $e<a_0$, $a_0\le e\le1$, $e>1$ yields $\mathbb E\min(1,Ca_0/e_j)\le C' m(a_0)$. This proves (1); disjointness of the marked weights is not asserted or needed.

## 3. Long gaps cannot absorb a positive amount of shallow winding for free

Write $z=d/s^2\le1$. Large fixed $z$ is covered by increasing the universal constant in (2), so take $z\ll1$. Pick $\alpha=z^{1/3}\le1$, $r=\sqrt{\alpha d}\ll s$. A long gap $I$ has length at least $s/N$. Call its endpoints good if both $e_j\ge\alpha$. For any zero of depth $0<b\le d$, (3) at any good label forces the radian-unfolded circular distance $q=N\operatorname{dist}(\arg a,\theta_j)$ to satisfy
\[
        q\ge c\sqrt{\alpha b}.                                         \tag{5}
\]
Indeed $P_a(\theta_j)=\sinh(b/N)/(\cosh(b/N)-\cos(q/N))\ge cNb/(b^2+q^2)$; (3) and $b/\alpha\le z^{2/3}\ll1$ give (5). Such a zero cannot have center exactly at a good label.

Suppose a good long gap contains the center of some shallow zero. About that center take the subarc of radius $c'\sqrt{\alpha b}/N$, entirely in $I$ by (5), and of diameter at most $s/(2N)$. Integration of the Poisson tail outside this arc gives this zero's winding mass there at most $C\sqrt{b/\alpha}$: for angular distance $q/N$, $0<b\le1$, $P_a\le CNb/(b^2+q^2)$, $0\le q\le\pi N$. Hence on the part of $I$ outside that subarc the *total* winding mass is at most $C\sqrt{d/\alpha}$, since the gap carries exactly one and this single zero already accounts for the rest. On either of those two remaining intervals the phase of $S$ is within $2\pi C\sqrt{d/\alpha}$ of 1 in angular distance by integrating from its corresponding closed endpoint. Thus $|H|$ is at least $c\sqrt{\alpha/d}$ on this complement of length at least $s/(2N)$. Distinct such gaps are disjoint, and the exact boundary Cauchy estimate gives at most $CN\sqrt{d/\alpha}/s$ such good long gaps. Bad long gaps are at most $2\#\{e_j<\alpha\}$. Their winding cost (and that of the preceding exceptional good gaps) is at most one per gap.

In every other long gap there is no shallow center and both endpoints are good. On the two edge strips of length $r/N$, $P_a(t)\le P_a(t_{\rm left})+P_a(t_{\rm right})$ for any shallow $a$, since a circle Poisson profile without its center on the arc can attain its maximum only at the boundary. By (3) the edge strips cost at most $C r/\alpha$ turns per gap. In the remaining central pieces every shallow center is at circular angular distance at least $r/N$ from every point of the piece, including centers in other gaps or at bad labels. Integrating their tails over the **union** of pieces costs at most $C d/r$ times the total number of shallow poles, hence at most $CNd/r$, not that cost per gap. All gaps with $g_j\le s$ in aggregate cost at most $NF_N(s)$. Altogether for this fixed port
\[
 D_{N,v}(d)\le F_N(s)+2N^{-1}\#\{e_j<\alpha\}
       +C\{s^{-1}\sqrt{d/\alpha}+r/\alpha+d/r\}.                      \tag{6}
\]
Averaging and using $\Pr(e_j<\alpha)\le\alpha$ proves (2). The proof never replaces the closed spectrum by a random one. Finite (4),(6) apply to other cyclic probes with their own weight costs; without control of those weights one must NOT import the Haar estimate for arbitrary fixed probes.

## 3a. Multiple eigenvalues, dark states, and the normalization

Suppose there are $q$ distinct sites of multiplicities $m_j$. In the actual compression $m_j-1$ dark copies at site $j$ have depth zero. Indeed their within-eigenspace directions orthogonal to the port are invariant, and the remaining $q$-dimensional closed problem is the simple-site one with grouped weights $W_j$ (positive almost surely). The reduced inner function has only $q$ zeros, including its obligatory center zero. The *original* empirical gap list likewise has exactly $N-q$ zero gaps, then the $q$ gaps between successive distinct sites. In $D_{N,v}$ count the dark compression eigenvalues in addition to the reduced inner zeros. Both displayed estimates hold with **original** $N$ in all lengths, depths, $e_j=NW_j$, and normalizers. Indeed (3) and one complete turn between sites hold on the reduced cyclic system; (4)--(6) charge only the corresponding $q$ gaps/zeros, use $q\le N$ in cost estimates, and one then adds the identical $(N-q)/N$ on the two sides. Each grouped Haar weight dominates the weight of any chosen original label at that site, so its lower tail and expected $\min(1,Ca_0/e_j)$ cost are no worse than the individual ones already proved, without assuming independent groups. For $q=1$ the only reduced zero is central and both empirical fractions equal $(N-1)/N$ for $s\le1$. This distinction is essential: a reduced inner zero process alone does not count the genuine protected boundary eigenvectors.

## 4. Why the exponent two in the scale cannot be improved

Fix any $N\ge2$, any distinct spectator angles away from 1, any positive weights summing to one, and close two original simple labels $\lambda_{\pm}=e^{\pm i g/(2N)}$ while keeping the rest fixed. We use the compression variable here, without the conjugation of the Schur chart; depths are identical. Its cofactor polynomial is $p(z)=\sum_j w_j\prod_{k\ne j}(z-\lambda_k)$; at $g=0$ it has precisely a simple zero at 1, with nonzero derivative there proportional to $w_-+w_+$. The nearby root $\zeta$ obeys, at first order,
\[
 \zeta=(w_-\lambda_+ + w_+\lambda_-)/(w_-+w_+)+O(g^2)
\]
for this fixed configuration: multiply the secular equation by $(z-\lambda_-)(z-\lambda_+)$; the analytic spectator sum enters multiplied by both small differences. For $g>0$ this is a genuine open disk eigenvalue, and from the conjugate of (3), $1-|\zeta|^2=(\sum w_j/|\zeta-\lambda_j|^2)^{-1}$. The two distances have leading magnitudes $w_{\pm}g/(N(w_-+w_+))$, each with its OWN weight. Therefore its depth satisfies
\[
           \lim_{g\downarrow0} b/g^2
             =\frac{e_-e_+}{2(e_-+e_+)^3}>0.                            \tag{7}
\]
This holds almost surely with genuinely Haar marks too; the other spectrum does not occur in the leading coefficient. In particular neither going to one full power of $g$ nor arbitrarily changing the square on either side is a sharp microscope. For the explicit fixed example of $N=2q$ points $e^{2\pi i j/q\pm ig/(2N)}$ and equal port weights, periodic summation gives $S(z)=u(c-u)/(1-cu)$, $u=z^q,c=\cos(g/4)$. Exactly half the poles have depth $-2\log\cos(g/4)\sim g^2/16$; the rest are central. This is a comparator, not a new identity for BGS. The cofactor computation works in odd dimensions including 41.

**Prior scope.** The true infinite-width census and the no-loss/late-survival equivalence are already d67a6082 and its frozen-port successor; the native-prefix obstruction BGS-TRACE-1065 already permits extremely near closed/near-boundary clusters. The new conclusions here are the uniform finite *two-sided square-gap inequalities at arbitrary moving scales*, plus the actual doublet coefficient (7), not merely the existence of ill-conditioned examples. Nothing here proves unheated Sine, canonical signed cancellation, a small-gap upper for native fixed coupling, or sign symmetry conditioned on the interior poles.

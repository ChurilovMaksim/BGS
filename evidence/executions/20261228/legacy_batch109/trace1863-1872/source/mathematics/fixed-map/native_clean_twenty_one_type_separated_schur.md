# Literal type-separated twenty-first-power clean Weyl contraction

**Companion to BGS-TRACE-1871.** Recovered source; exact prior local integration was not available. Mandatory integrated-head checks remain required.


Independent stronger constant proof for the one combined high-power clean contraction theorem, not a duplicate registered claim. We use the actual native coupling $\tau=10^{-80}$, ordinary Weyl lift and exact translated adjoint kick of `physical_logarithmic_blank_winding_suppression_2026-12-04.md`, §§2–5, and the same dyadic stable/unstable blocks. All apertures below are no-alias apertures for the selected integer total-jump cut, with unweighted removed operator norm $\delta_N\to0$. Unlike replacing an individual coefficient with its modulus, all admitted block norms use the true finite unitary kick. On the non-scalar clean step $T$ we prove
\[
 \boxed{\|Q_{21}T Q_{21}^{-1}\|\le 10^{-12},\quad
 \|Q_{21}\|\|Q_{21}^{-1}\|\le(8R)^{42}.}                       \tag{1}
\]
Here the aperture lies in $|l|_*\le R$ and $Q_p$ is the old dyadic weight with exponent $p$. This is an actual fixed-coupling analytic bound, not an operator bound on unprojected nonclean returns.

## 1. True operator, type separation, and stronger relative moment

Let $A=L^{-t}$, $\lambda=3+2\sqrt2$, and write an integer Weyl label in the eigenvectors $(1,\pm\sqrt2)$ with stable/unstable coordinates $l_s,l_u$. Put $r=\max(|l_s|,|l_u|)$, $|l|_*=|l_s|+|l_u|$, and $k=\lfloor\log_2(4r)\rfloor\ge0$ for nonzero labels. Then $r\ge 1/(2\sqrt2)>1/3$. Stable type includes ties. Set $Q_p(l)=2^{p(k+1)}$ on stable type and $2^{-p(k+1)}$ on unstable type. The exact integer near-jump test of the original source for $l'=Al+u$, $x=|u|_*$, admits all blocks containing a near edge $x\le r/20$: favorable same-type index shift has magnitude 2,3,4; stable-to-unstable has $|k'-k|\le4$. No unstable-to-stable near edge occurs. For every admitted full block its ordinary norm is $\le1+\delta_N$ by compression. Summing the true dyadic ratios gives row and column block sum at most $(1+\delta_N)n_p$, with
\[
 n_p=2^{-2p}+2^{-3p}+2^{-4p}+\frac{2^{-2p}}{1-2^{-p}}.       \tag{2}
\]
For every disallowed edge $x>r/20$ and $r'\le6r+x<121x$. Also $r\le6(r'+x)$. To improve the far block bound, do **not** use the reverse-cross ratio for all types. Because $4r<2^{k+1}\le8r$, the stable-to-stable ratio is at most $(2r'/r)^p\le(12+6x)^p$, and the unstable-to-unstable ratio is at most $(2r/r')^p\le(12+36x)^p$, using $r,r'>1/3$. The stable-to-unstable ratio is at most one. These three classes are all bounded by $36^p(1+x)^p$. For the reverse cross, $l$ unstable means $|l_u|=r$, and $l'$ stable means $|l_s'|=r'$ with $|l_u'|\le r'$. Consequently, by the triangle inequality (the individual lower terms need not both be positive),
\[
 x=|l'_u-\lambda l_u|+|l'_s-\lambda^{-1}l_s|
 \ge(\lambda r-r')+(r'-\lambda^{-1}r)
 = (\lambda-\lambda^{-1})r>5.6r.
\]
Moreover $r'\le\lambda^{-1}r+x<1.032x$. The **only** far class with both weights growing thus satisfies
\[
 Q_p(l')/Q_p(l)\le(64rr')^p\le(12x^2)^p.                  \tag{3}
\]
All constants use no modular wrap, and the true finite no-alias aperture equals this exact compressed lifted operator. The translated phase of the real symbol preserves the absolute sine estimates and skew-adjoint lift, including the reversed-time kick $K(-\tau)=K(\tau)^*$.

Use the weighted generator column sum for the actual support $|u|_*\le9$, $\sum|\widehat g_u|<2$, and $|\Omega(u,l)|<14|l|_*$:
\[
 \sum_u 2N|\widehat g_u||\sin(\pi\Omega(u,l)/N)|e^{4|u|_*}
 \le 176 e^{36}|l|_*
 <D|l|_*,\qquad D=12\cdot10^{17},
\]
by $\pi<22/7$, $e<11/4$, and the exact rational inequality $176(11/4)^{36}<D$. The absolute Dyson expansion on an input $w$ sums all paths of length $j$ with rising factors $|w|_*+9i$, because one elementary jump increases the norm by at most nine. Its nonzero total-jump weighted sum is bounded by the sum of all nonconstant paths, hence
\[
 \sum_{u\ne0}|K_{w+u,w}|e^{4|u|_*}
 \le (1-9D\tau)^{-|w|_*/9}-1
 \le 2D\tau |w|_*e^{2D\tau |w|_*}.                          \tag{4}
\]
The same estimate holds for rows by reversed time. Removing a total-jump class and orthogonal projection can only lower the absolute sums; no entrywise monotonicity of the **unweighted operator norm** is presumed.

## 2. Explicit fixed-column/fixed-row absolute sums

For each fixed input $l$ of a cat-step column, $|Al|_*\le12r$, so (4) is at most $c(r)e^{c(r)}$ with $c(r)=24D\tau r$. For each fixed output $l'$ of a row, the backwards kick input obeys $|l'|_*\le2r'$, giving $c(r')=4D\tau r'$. The following supremum argument is applied separately to each **fixed** column or row, before taking its maximum: multiply the full weighted sum (4) by the supremum of $[Q_p(l')/Q_p(l)]e^{-4x}$ only over the specified disallowed edges of that row or column. Its factor $c e^c$ is fixed there, and can be brought *inside* that supremum; an empty set contributes zero. This avoids an invalid sum of input-dependent moment bounds.

For the three non-reverse-cross far types, $r<20x$, $r'<121x$, hence $c\le500D\tau x$. For the reverse cross (3), the stronger $r<x/5.6$, $r'<1.032x$ gives $c\le5D\tau x$ for either orientation. In both cases $500D\tau<.01$. With $a=399/100$, the corresponding absolute row and column sums are each bounded, in the two groups, by
\[
 \begin{split}
 B_1(p)&=500D\tau\,36^p (11/4)^4
                  [3(p+1)/(8a)]^{p+1},\\
 B_2(p)&=5D\tau\,12^p[3(2p+1)/(8a)]^{2p+1}.
 \end{split}                                                    \tag{5}
\]
Indeed (4) times the non-reverse power ratio costs at most $500D\tau36^p\sup_{x\ge0}x(1+x)^pe^{-ax}$. Substitute $y=1+x$, bound $x\le y$, use $e^a<(11/4)^4$ and $\sup y^ke^{-ay}=(k/(ae))^k\le[3k/(8a)]^k$. For the reverse case the bound is $5D\tau12^p\sup_{x\ge0}x^{2p+1}e^{-ax}$, the other power in (5). This uses the actual stronger cross geometry rather than a global product of the worst row and column ratios.

For $p=21$, all constants below are exact rational bounds (the decimals are only for readability):
\[
 B_1<1.45\cdot10^{-18},\quad B_2<3.324\cdot10^{-13},\quad
 n_{21}<4.548\cdot10^{-13},\quad
 (101/100)n_{21}+B_1+B_2<10^{-12}.
\]
Ordinary Schur bounds the disallowed operator by $B_1+B_2$, and block Schur handles the admitted blocks in (2). For $\delta_N\le.01$ this proves (1); the condition number follows from $2^{k+1}\le8r\le8R$. Every product of clean steps can use the same diagonal weight; undo it only at the two ends of each clean interval. No uniformity in a variable larger coupling is claimed.

## 3. Native clustered applications and overlap

Retain the one original-order total-jump cutoff and full finite Bloch Parseval argument of `native_positive_density_clustered_carry_cancellation.md` (exact 8fc814a7e62cff4f2c9f85135afc09a803e22995153043ed04ab20bcfcb7e840). For a selected class of $s$ nonzero displacements with at most $q$ zero intervals and retained clean total $B$ its actual post-root-sum estimate becomes
\[
 \sum_{a\in\mathcal S}|C_m(a)|\le
 sN^2(8R)^{42q}10^{-12B}(1+\delta_N)^m
 +\sqrt{s}N^2m\delta_N(1+\delta_N)^m.                        \tag{6}
\]
Aperture insertion is exact for each selected coefficient after the common cutoff, and the zero-label scalar contributes identically one before character selection and therefore vanishes for $a\ne0$. All complementary factors remain unweighted with norm at most $1+\delta_N$. Existing source's $J=\lfloor N/25\rfloor$, $R=2(J+4)$, $\delta_N=e^{-.71N}$ and 3+3 trim give $B\ge m-K-6q$. At $m<N/4$ and $q=o(m/\log N)$, the crude alphabet entropy $\log s\le K\log81+o(m)$ already permits every fixed active fraction $\epsilon<\log(10^{12})/(\log(10^{12})+\log81)=.86278\ldots$. The common cutoff margin $\epsilon\log81/8<.71$ is automatic. The independently reviewed true topological entropy in `native_topological_entropy_clustered_winding_cancellation.md` (exact c2ff2ceb9cce551e4d2d891ad322237ad58cf07bbbfc2e02825c758a63668fc2) sharpens this to
\[
 \epsilon<\frac{\log(10^{12})}{\log(10^{12})+\log\lambda}
 =.94002990169\ldots.                                        \tag{7}
\]
In fact the latter source's larger rectangular aperture at $J=\lfloor.17N\rfloor$, $R=S+U=.244N$, $\delta=e^{-3.225N}$, and 4+4 trim satisfies the same hypothesis and permits every fixed $\epsilon$ as in (7) for all clocks $m\le3.8N$: $1.9\epsilon\log\lambda<3.225$ is strict. We do not extrapolate (7) to $5N$ with this error budget. For a single superpolynomial harmonic deletion choose the same $q=\lfloor m/(\log(2N)\log\log(3N))\rfloor$ with its true empty-class convention. Then every nonempty selected clock obeys $m\ge\log(2N)\log\log(3N)$, $q\log N=o(m)$, and $N^2=\exp(o(m))$, yielding an $\exp[-c\log N\log\log N]$ bound on the selected sums. At fixed macroscopic bands a sufficiently small fixed $q/m$ times $\log N$ preserves exponential decay. These are actual rooted upper bounds on clustered active schedules (with matching positive-mass subclasses from the entropy theorem), not the distributed dense complement. The primitive-ground excision requires its separate entropy bound. The concurrent root p7 and p20, and pinned p20, proofs are alternate partial constant paths toward a **single** combined high-power result, not distinct theorem claims. A finite rational proof companion certifies only (2),(5) and numeric caps, not the underlying analytic/native argument or BGS.

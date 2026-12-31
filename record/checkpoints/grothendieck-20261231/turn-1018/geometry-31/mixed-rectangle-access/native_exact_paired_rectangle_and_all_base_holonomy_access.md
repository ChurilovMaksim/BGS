# Exact mixed-library extraction of every contractible true rectangle and parallel-transported all-base paired holonomy

Use the actual scalar-free U(x), stable and unstable relative transports and deformed Weyl family of geometry sources SHA81400a4538307d3de6fc3b711b7cc427568dc9987e0c028a533fdddb5bf51743 and SHA74d30afcc1b2d4a277622b7d8bc3913035fb04a6243f9fb828055dffdc1179d3. In this gauge physical label z relates to true dual winding l by z=Jl (coordinate dictionary SHA6f79c90d…). Work with the paired mixed family $\mathscr E_z(x)=\operatorname{Ad}H_z(x)\otimes\operatorname{Ad}H_{-z}(-x)$, and if needed swap its tapes to match the actual native mixed leg order. The opposite sign refers to the true negative winding at the opposite base, not inversion of a large loop. This result is an exact algebraically phase-sensitive extension of the boosted library; it does not identify a true stable/unstable holonomy rectangle with the different one-step fractional kick plaquette, nor assume a critical curvature symbol or prove the missing mixed gap.

**Theorem.** Suppose a unit vector X in the actual paired Hilbert space has uniform defect at most $\epsilon_N$ under $\mathscr E_z(0)$ for all integer z in every fixed polynomial-size box (with constants allowed to depend on its exponent). For every fixed $A,K>0$ the same vector has defect at most $C_A\epsilon_N+C N^{-K}$ under (i) every paired true holonomy at arbitrary real opposite bases $(x,-x)$ with $|x|,|z|\le N^A$, parallel transported back to (0,0) along a fixed stable-then-unstable rectangular path; and (ii) every paired actual contractible stable/unstable holonomy rectangle at those bases with real stable a and unstable b, $|a|,|b|\le N^A$, likewise transported back. Constants and the required polynomial box exponent depend on A,K. The same holds for affine eigenphase defects $\mathscr E_z(0)-e(z\cdot y)$: transported winding z has the same phase, while every contractible rectangle has phase exactly one. In particular with the static native log/boost quasimode hypotheses, the defects on this expanded physical library are $O(\log^2 N(\delta_N+\varepsilon_N))+O(N^{-K})$ for each fixed polynomial range; the problem reduces to a uniform gap for this larger genuinely actual paired curvature library. No such gap is asserted here.

## 1. Exact rectangle as multiplication defect, with all scalar conventions harmless only after Ad

At real base x let $s_z=P_s z$, $u_z=-P_u z$, so $z=s_z-u_z$. The transports S(x+a,x) and T(x+b,x) map the first lift to the second in the common gauge. Use
\[
 H_z(x)=S(x+s_z,x)G_zT(x+u_z,x)^*,
\]
and the based rectangle (ordered operator composition, rightmost first)
\[
 \mathcal W(a,b;x)=T(x+b,x)S(x+a+b,x+b)T(x+a+b,x+a)^*S(x+a,x)^*.               \tag{1}
\]
For any integer z,w, take a=s_z,b=u_w. By exact deck covariance and line composition,
\[
 S(x+a+b,x+b)=G_{-w}S(x+a+s_w,x+s_w)G_w,
\quad T(x+a+b,x+a)^*=G_z T(x+u_z+b,x+u_z)^*G_{-z}.
\]
Insert these into (1). The left prefix $T(x+b,x)G_{-w}S(x+a+s_w,x+s_w)$ becomes $H_w(x)^*S(x+a+s_w,x)$ by adding the stable segment from s_w to the base. The right suffix $T(x+u_z+b,x+u_z)^*G_{-z}S(x+a,x)^*$ becomes $T(x+u_z+b,x)^*H_z(x)^*$ by adding the unstable segment from u_z to the base. The middle $G_wG_z$ equals $\omega(z,w)G_{z+w}$ in the exact ordinary deck convention. Hence
\[
 \boxed{\mathcal W(s_z,u_w;x)=\omega(z,w) H_w(x)^* H_{z+w}(x)H_z(x)^*.}            \tag{2}
\]
This is the actual full stable/unstable rectangle, not adjacent one-step relative kick factors. Apply the same identity to −z,−w at base −x. After forming adjoint tensors every ordinary scalar disappears exactly and one obtains
\[
 \mathscr W(s_z,u_w;x)=\mathscr E_w(x)^*\mathscr E_{z+w}(x)\mathscr E_z(x)^*,
\quad \mathscr W(a,b;x)=\operatorname{Ad}\mathcal W(a,b;x)\otimes\operatorname{Ad}\mathcal W(-a,-b;-x).           \tag{3}
\]
Thus a mixed holonomy near-invariant vector is near-invariant under paired rectangles; if the winding phase is a torus character, the phases in (3) cancel identically. Note that the second rectangle has simultaneous reversed sides, not the inverse of the original rectangle. This is the exact relation that can encode a same-sign curvature constraint if actual rectangle curvature has the requisite parity; no such parity is assumed for large sides.

## 2. Exact stable AND unstable translated base conjugations

Besides the stable concatenation already proved in the boosted source,
\[
 H_{z+w}(x)=\omega S(x+s_z,x) H_w(x+s_z)S(x+s_z,x)^* H_z(x),
\]
there is the complementary exact identity
\[
 H_{z+w}(x)=\omega' H_w(x)T(x+u_w,x)H_z(x+u_w)T(x+u_w,x)^*.                  \tag{4}
\]
Indeed multiply $H_w(x)T(x+u_w,x)=S(x+s_w,x)G_w$ and push $G_w$ through $S(x+u_w+s_z,x+u_w)$ by deck covariance, replacing its two arguments by the translates with s_w. Stable composition gives $S(x+s_z+s_w,x)$. Multiply the ordinary decks up to their known scalar, and combine the unstable adjoints by same-line composition to $T(x+u_z+u_w,x)^*$, proving (4).

Define paired transports $\mathscr S(x+a,x)=\operatorname{Ad}S(x+a,x)\otimes\operatorname{Ad}S(-x-a,-x)$ and similarly $\mathscr T$. Scalar-free paired versions of the two identities read
\[
 \begin{split}
 \mathscr S(x+s_z,x)\mathscr E_w(x+s_z)\mathscr S(x+s_z,x)^*&=\mathscr E_{z+w}(x)\mathscr E_z(x)^*,\\
 \mathscr T(x+u_w,x)\mathscr E_z(x+u_w)\mathscr T(x+u_w,x)^*&=\mathscr E_w(x)^*\mathscr E_{z+w}(x).
 \end{split}                                                     \tag{5}
\]
Both preserve the affine character phase of the transported winding: e.g. $e((z+w)\cdot y)e(-z\cdot y)=e(w\cdot y)$. Thus from the base-zero library one first obtains stable translated-base loops at x=s_z, with transport $\mathscr S(x,0)$ and defect at most a constant times the base-zero bound, by unitary telescope. From that base apply the second identity for the unstable shift u_w, with transport $\mathscr P(x+u_w)=\mathscr S(x,0)\mathscr T(x+u_w,x)$ (here the notation simply means the paired path from the new opposite bases back to zero). The defect after these two fixed operations is still at most an absolute constant times the original bound. Every index needed is a sum of at most three supplied winding labels, so a fixed enlarged polynomial box suffices. At that translated base (3) similarly gives rectangles with the same transported phase one. These arguments use actual unitary identities and a bounded number of products, not a long propagator approximation.

## 3. Dense projections within polynomial labels and quantitative real-base extension

The stable and unstable eigenlines of the fixed Pell matrix have irrational quadratic slopes in the physical integer lattice. In adapted unit vectors, each scalar projection $P_s z$ and $P_u z$ is a fixed nonzero constant times an integer linear form $z_1+\alpha z_2$ with quadratic irrational $\alpha$. Its continued-fraction denominators have bounded successive ratio. For completeness choose a convergent $p/q$ with $c M\le q\le M$ for large M (bounded ratios for $\sqrt2$ and its fixed rational fractional transforms). The q points $j p/q$, $0\le j<q$, cover the circle grid exactly since p,q are coprime. The corresponding $j\alpha$ differ from those points by at most $q|\alpha-p/q|\le1/q$. Hence any target fractional part is within $C/M$ of some $j\alpha\bmod1$; adjust the first integer to the needed real target. Thus any real stable (or unstable) target of size at most $N^A$ can be approximated within $N^{-M_0}$ by an integer projection with $|z|\le C(N^A+N^{M_0})$ for arbitrary fixed $M_0$. The negative sign convention in u_z does not affect density. This applies independently to the target base's two projections and to arbitrary rectangle sides.

We must control actual relative transports while approximating these projections. Fix real bases/displacements bounded by a fixed polynomial $N^A$, and perturb their respective stable/unstable vectors by at most $N^{-M_0}$. Truncate the exact relative forward or backward products at p. The tail of a transport with displacement a is at most $C\tau |a|\lambda^{-p}$ (or the same bound for b), uniformly arbitrary real base, by exact shifted-symbol Lipschitz and one-sided hyperbolicity. The finite product difference at neighboring real bases is at most $C\tau N^{-M_0}\sum_{j\le p}\lambda^j$ by telescoping the actual translated unitary factors, because the two base lifts/displacements are at most a constant times $N^{-M_0}$ apart at date zero. This also applies to the adjoints and to both orientations. Choose $p=\lceil(A+K+2)\log_\lambda N\rceil$, then choose $M_0>A+2K+4$. The combined error is $O(N^{-K})$ for each transport. A bounded number of products, including a rectangle or the back-transport from a base, has the same order error. For comparing a fixed target holonomy label l of size $N^A$ at neighboring bases, its two real leaf displacements have the same polynomial size and its integer deck factor is unchanged, so the same comparison applies. Crucially this continuity argument compares only the **target** holonomy/rectangle/back-transport with their polynomial-sized real sides. It does not compare the huge approximating integer loop labels themselves at perturbed bases; doing so could introduce a circular loss in the approximation exponent.

Approximate an arbitrary real base x by $x'=s_{z_0}+u_{w_0}$ and choose the prescribed paired back-transport
\[
 \mathscr P(x)=\mathscr S(x_s,0)\mathscr T(x_s+x_u,x_s),
\]
where $x_s=P_s x$, $x_u=P_u x$. The exact transport comparison of §2 applies at x' with $\mathscr P(x')$; compare it to $\mathscr P(x)$ and the target loop at x by the preceding $O(N^{-K})$ estimate. Similarly approximate desired rectangle sides a,b by s_z,u_w while x' is fixed, apply (3), and compare the actual real rectangle products. All required integer labels have size bounded by a fixed polynomial (with larger exponent depending on A,K). Applying the uniform library bound gives the theorem. No independent absolute path variation or long-time symbol comparison is used, and the pair transport at −x has the same bounds because all relative shifts and base signs are reversed consistently.

## 4. Consequence for the actual half-clock survivor and boundary

The native logarithm theorem SHA1faef8b04609f7bf573f5454238bc1e52ed7d9016d377832f8db5c42824c70c2 yields summed fixed-anchor defects $O(D+o(1))$ on proportional zero-center half-clock intervals for the true broad monitor, using fast fixed multiplicativity. Its taper/Parseval quasimode on the actual all-traceless flags has common-clock defect and fixed-anchor defect $\delta_N=O(\sqrt{(D+o(1))/N})$. The boosted digit theorem produces uniform error $O(\log^2 N(\delta_N+\varepsilon_N))$ on every fixed polynomial winding box in the actual mixed-negative family. The coordinate dictionary rotates z=Jl and interchanges mixed tapes if necessary (the paired trace/marginal norms are unchanged). The present theorem transfers this error, up to fixed constants and arbitrary $N^{-K}$, to true transported holonomies at all polynomial real opposite bases and contractible paired rectangles with polynomial sides. Thus a gap on any such family larger than $\log^2 N/\sqrt N$ is a sufficient quantitative obstruction to norm survival in the broad monitor. A stronger rate may be necessary to control the full signed trace prefactors; the norm obstruction alone is not that trace estimate.

For clarity, exact common-clock covariance of the relative transports gives $\mathcal W(La,Lb;Lx)=U(x)\mathcal W(a,b;x)U(x)^*$; both sides of the rectangle are moved synchronously. It does not extract the single-step changed-base factor $U(x+w+r)U(x+w)^*U(x)U(x+r)^*$ of the separate critical fractional rectangle source. At critical or balanced scales the actual full holonomy curvature may be asymptotically scalar even though the single-step fractional plaquette has nonconstant tangent phase. No comparison of these different quantities is silently used. A real quantitative simultaneous mixed-sign gap on the actual expanded library remains necessary. The theorem supplies exact access to the relevant noncentral contractible loops, not their signed W6 sum or the original BGS law.

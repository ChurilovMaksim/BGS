# Exponential residual but inverse-rank distance from exact finite character covariance: homoclinic scattering obstruction

**Independent finite-dimensional theorem; a boundary to the bounded-Schmidt structural strategy, not an actual native counterexample.** Use the same hyperbolic integer matrix B=[[3,2],[4,3]] and dual L=B^{-T}=[[3,-4],[-2,3]] as in `native-bounded-schmidt-collective-joint-gap.md`. The finite-character rounding stage there seeks exact commuting diagonal characters and a block-permuting unitary close to an approximate covariant triple. We prove that in general an exponentially accurate approximate covariance cannot be corrected to an exact commuting covariant triple with polynomial-in-rank times positive-power-of-residual accuracy. The counterexample has exactly commuting character matrices already, uses genuine toral periodic points arbitrarily close to a fixed point, and a single nontrivial coherent mixing at the near encounter. The restriction is on **this general finite algebraic correction step**; there is no assertion that these triples can be obtained from compression of the actual native Q,R. Thus a direct native trajectory argument avoiding exact correction, or additional native structure, is not excluded.

Let lambda=3+2 sqrt(2)>1. For all sufficiently large integers p there exist unitary operators U,C_1,C_2 on C^(p+1), with C_1 C_2=C_2 C_1 exactly, for which

    eps_p=max_i ||U C_i U* - C_1^(B_{1i}) C_2^(B_{2i})|| <= C lambda^(-p/2).

Nevertheless, for **every** triple of unitaries (U',C'_1,C'_2) on this same space satisfying exact commutativity and exact B-covariance,

    max(||U-U'||,||C_1-C'_1||,||C_2-C'_2||) >= c/p,

with absolute positive c,C independent of p (given this fixed B). In particular there is no uniform correction estimate C0 K^A eps^alpha for K=p+1, fixed A<infinity and alpha>0, which would hold for arbitrary finite triples of this type. This is stronger than exhibiting exponentially nearby distinct periodic characters: the quantitative obstruction comes from incompatible transported rank-one spectral subspaces.

## 1. Uniformly isolated far character on an exponentially close periodic encounter

Fix integer v=(1,0) and decompose v=v_u+v_s into the real L eigenspaces for lambda and lambda^-1. Both components are nonzero and the stable line has irrational slope. For p>=1 define in R²

    x_{0,p}=(L^p−I)^(-1)v,
    x_{j,p}=L^j x_{0,p},  j=0,...,p−1.

The inverse exists by hyperbolicity. Their classes on T² form a periodic orbit (period dividing p), since L^p x_{0,p}=x_{0,p}+v. In the fixed eigenframe,

    x_{j,p}=lambda^j/(lambda^p−1) v_u
                    +lambda^(−j)/(lambda^(−p)−1) v_s.              (1)

For k=floor(p/2) this gives ||x_{k,p}|| <= C lambda^(−p/2), absorbing the at-most-half-step factor into C. Also x_{0,p}→−v_s mod Z². Write eta=−v_s mod Z²; eta is nonzero, because the stable line contains no nonzero integer vector, and v_s≠0. Its forward L^j images converge to 0 as j→+infinity. Its backward images also converge to 0: for any j in Z, L^j v is integral (unimodular), so L^j eta = L^j v_u mod Z², which converges to zero as j→−infinity. Therefore eta is a nonzero homoclinic point, not periodic, and all its nonzero signed-date images L^j eta differ from eta.

We need **uniform isolation** of x_{0,p} from every other point of its p-orbit, not merely distinctness. For j and p−j both >=J, the two terms in (1) are O(lambda^-J), uniformly p>=2J (denominators normalized by 1−lambda^-p). Thus all these classes are as close to zero as desired by increasing fixed J. For bounded j>=1, x_{j,p}→L^j eta; for j=p−s with bounded s>=1, x_{p−s,p} mod Z²→lambda^-s v_u = L^(−s) eta mod Z². Each of the finitely many limiting signed-date points with 1<=|j|<J differs from eta. Choose J large enough for the central orbit points to stay strictly within a small ball about zero disjoint from a ball about eta, then use the positive minimum of the finite remaining separations and convergence. It follows that for some d_*>0 independent of sufficiently large p,

    dist_T²(x_{0,p},0) >= d_*,
    min_{1<=j<p} dist_T²(x_{0,p},x_{j,p}) >= d_*.                (2)

In particular the orbit has exact period p eventually: otherwise a return to x_{0,p} before p contradicts (2). No prime subsequence is necessary.

Now define y_j=L^j x_{k,p} mod Z², j=0,...,p−1, and t=p−k. Then y_0 has distance O(lambda^-p/2) to 0, and y_t=x_{0,p} mod Z² has the uniform isolation (2). For p large, 0<t<p.

## 2. A finite unitary with exponentially good covariance and genuine scattering

Use orthonormal basis f_*,f_0,...,f_{p−1}. Give f_* the character at 0 and f_j the character y_j. For l in Z² define the commuting diagonal unitaries

    C_l f_* = f_*,
    C_l f_j = e(l . y_j) f_j,  e(u)=exp(2 pi i u).

Write C_i=C_{e_i}. Let P be the cyclic permutation f_j→f_{j+1 mod p}, P f_*=f_*. Since L=B^-T,

    P C_l P* = C_{B l}                                           (3)

exactly. Let H act as a real Hadamard on span(f_*,f_0) with

    H f_*=(f_*+f_0)/sqrt2,   H f_0=(f_*−f_0)/sqrt2,

and as identity on every other f_j. Set U=P H. The only possible change to conjugation by P comes from that 2x2 block. There C_i=I+(e(e_i . y_0)−1) |f_0><f_0|. Therefore

    ||U C_i U*−C_{B e_i}||
       =||H C_i H*−C_i||
       <=|e(e_i . y_0)−1|
       <= C lambda^(−p/2).                                       (4)

No group-law approximation or rounding needed for C_l: they already form an exact ordinary character representation, including all powers and negative labels.

However, if F=|f_t><f_t| is the rank-one joint spectral projection of the isolated character y_t, exact permutation paths avoiding the scattering block until the final date give

    U^(p−t) f_t = f_0,
    U^(−t) f_t = H f_0=(f_*−f_0)/sqrt2.                           (5)

For the positive path through input f_t,...,f_{p−1}, none lies in the Hadamard plane. For inverse dates U^-1=H P^-1, the reverse path first hits f_0 after t steps and only this last output is Hadamard-mixed. Thus the two transported rank-one projectors F_+=U^(p−t) F U^−(p−t), F_−=U^(−t) F U^t have vector overlap magnitude exactly 1/sqrt2. Their commutator is supported in the Hadamard plane and has norm 1/2 (direct 2x2 multiplication). This is a fixed order-one noncommuting observable, despite (4). It is coherent scattering between two nearly coincident characters, not a mistake in tracking their periods.

## 3. Quantitative obstruction to exact correction

Let (U',C'_1,C'_2) be exact commuting unitary B-covariant on the same dimension, with max operator distance eta_0 from U,C_1,C_2. Write C'_l=(C'_1)^(l_1)(C'_2)^(l_2). Commutativity and exact primitive covariance give U' C'_l U'^* = C'_{B l} for every integer l, and B unimodular gives the analogous inverse covariance. Consequently U' conjugation in both directions preserves the entire commutative finite C*-algebra generated by C'_1,C'_2.

To transfer the isolated rank-one projection F, put a_i=e(e_i . y_t) and define

    A = sum_i (C_i−a_i I)^*(C_i−a_i I),
    A'= sum_i (C'_i−a_i I)^*(C'_i−a_i I).

By (2) and the chord lower bound on T (for centered distance d<=1/2, |e(d)-1|>=4d), A has simple zero eigenspace F and other eigenvalues >=g>0 uniformly p (e.g. any g<=min(1,16 d_*²)). Moreover ||A'−A||<=8 eta_0, by the difference of two squares and ||C_i−a_i I||,||C'_i−a_i I||<=2. If eta_0<g/32, the spectrum of A' has exactly one eigenvalue below g/4 and all others >=3g/4 by the selfadjoint eigenvalue min-max inequality (non-strict endpoints do not matter). The small-spectrum projection F' of A' belongs to the commutative algebra above, is rank one, and

    ||F'−F|| <= (32/g) eta_0.                                     (6)

For an explicit justification, integrate the resolvent identity on the complex circle |z|=g/2. Resolvent norms for A,A' at most 2/g,4/g respectively, the integrand norm at most (2/g)(8 eta_0)(4/g), contour length divided by 2pi is g/2. Constants independent of p.

Define F'_+=U'^(p−t) F' U'^−(p−t), F'_−=U'^−t F' U'^t. Both are in the same commuting algebra, so [F'_+,F'_−]=0 exactly. Unitary telescoping gives ||U^n−U'^n||<=|n| eta_0 for signed integers n. Thus

    ||F'_+−F_+|| <= (32/g)eta_0 + 2(p−t)eta_0,
    ||F'_−−F_−|| <= (32/g)eta_0 + 2t eta_0.

Every projector has norm <=1. The commutator difference bound and (5) now give

    1/2 = ||[F_+,F_−]||
        <= 2||F'_+−F_+|| + 2||F'_−−F_−||
        <= (128/g + 4p) eta_0 .

Consequently eta_0 >= c/p. In the excluded case eta_0>=g/32 the same conclusion follows after reducing fixed c. This proves the claimed lower bound for all exact commuting covariant corrections, with no choice of their common eigenbasis, orbit structure or character phases imposed. Exact correcting matrices are allowed arbitrary degeneracies; the transferred projection is obtained by uniform spectral isolation, not by an unjustified eigenvector correspondence.

If a fixed A,alpha estimate C0 K^A eps^alpha were valid, (4) with K=p+1 would make its right side exponentially small in p, contradicting the lower bound. Equivalently, no merely polynomial loss in K for such a power-of-defect correction step is available from the abstract finite equations used in approximate-invariant-subspace extraction.

## 4. Consequence and limits for the native research problem

The earlier fixed-dimensional character-cycle construction is logically consistent: its constants may depend arbitrarily on fixed K. The explicit approximate triples here satisfy exactly commuting characters, exact signed ordinary group powers, and exponentially tiny B-covariance defects, but no high-accuracy exact finite character-cycle correction. In particular periodic pseudo-orbit shadowing by itself (indeed every periodic character in this example is already exact) cannot remove the exponential K sensitivity of a general correction argument. The obstruction consists of coherent unitary mixing at an exponentially close homoclinic encounter; after bounded-by-K times it becomes order-one incompatible spectral projections. This distinguishes geometric rounding of **centers** from coherent conversion of an **operator** into exact block-permuting evolution.

This finite theorem does not show these triples arise as compressions of the literal physical U and W, nor that sufficiently long actual broad monitored near-invariant vectors exist with polynomially small residual. It does not disprove the actual growing-K Schmidt theorem if proved by a different native mechanism, because that theorem need not produce a globally close exact finite representation. It specifically rules out arguments which try to derive polynomial-rank stability solely by high-accuracy correction of the finite approximate covariance equations. A direct finite-family of actual physical moving-tube tests, more constraints on multi-time holonomy correlations, or a mechanism controlling respectively these scattering encounters could go beyond the boundary. The genuine broad entangled joint gap remains open.

Independent finite targets: exact rational x_{j,p} and periodic orbit/isolation for growing finite p, exponentially near encounter, exact index trajectories (5) and rational 2x2 commutator. These tests are ancillary to the analytic uniform isolation and projection perturbation argument; do not claim formal Lean proof of the latter.

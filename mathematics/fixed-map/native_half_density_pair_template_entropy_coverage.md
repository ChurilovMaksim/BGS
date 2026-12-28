# Actual half-density pair population: entropy cost of covering generic W6 pairs by affine template libraries

**Companion to BGS-TRACE-1956.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion coverage theorem, not a phase-cancellation extrapolation.** On the exact native W6 canonical band N<m<2N retain the original absolute weights \(|\beta_{N,m}(x)|\) on G_m, total \(Z_{1,m}\), and normalized primitive half-density root probability \(\omega_m(x)=|\beta(x)|/Z_{1,m}^{\rm prim}\) on P_m. The corresponding independent two-root positive probability describes exactly the absolute primitive pair mass normalized by \((Z_{1,m}^{\rm prim})^2\), not a phase ensemble. Use the actual fixed Hölder potential \(\psi=p_0/2\), its pressure P>0 and equilibrium μ_1. Define the actual half-density entropy rate
\[
                    h_1=P-\int\psi\,d\mu_1>0 .                           \tag{1}
\]
This is the Gibbs entropy by the pressure variational identity, close to the bare H. The result quantifies how much of the genuine positive pair population the previous approximate affine-template absolute deletion can cover, and why its exponential library cost cannot be ignored.

## 1. Exact half-density AEP

The maintained actual half-density pressure normalization of TRACE625 and TRACE1921 gives \(|\beta(x)|=e^{S_m\psi(x)}(1+O(1/N))\) uniformly on the band and \(Z_{1,m}=e^{Pm}(1+O(1/N))\). The true primitive restriction removes exponentially small relative mass (known absolute proper-root mass O(1), P>0). The normalized potential ψ−P has pressure zero and the fixed mixing coding; its periodic partition estimate is exponentially accurate uniformly on a small complex perturbation ball, exactly the maintained weighted-periodic theorem's general pressure-zero Hölder input. Equivalently, writing \(F(t)=P_L(t\psi)\), for t near1 the full periodic sum is \(e^{m F(t)}(1+O(\rho^m))\) locally uniformly, from the same analytic pressure normalization after subtracting P at t=1. The primitive correction remains relatively exponentially small near this temperature: the crude improper-root count ≤m e^{H m/2}, each weight \(\le e^{-t(H-\kappa)m/2}\) (for real t near1, actual tiny \(\kappa\ll H\)) grows at most e^{o(m)} there, while F(t) stays close to H/2>0. Thus the usual pressure derivative and Chernoff argument at 1 gives for any fixed δ>0
\[
     \omega_m\left\{x: \left|-m^{-1}\log\omega_m(x)-h_1\right|>\delta\right\}
                        \le C_\delta e^{-c_\delta m}.                     \tag{2}
\]
Indeed −log ω=mP−S_mψ+O(1/N), the mean pressure derivative F'(1)=∫ψ dμ_1, and mgf of S_mψ−mF'(1) under the exact positive law is bounded by C exp(Cm t²) for fixed sufficiently small ±t via analytic F(1+t)−F(1)−tF'(1)=O(t²). This uses the half-density equilibrium (not the area/squared-density equilibrium) and the true original modulus comparison. In particular typical positive half-density roots have maximum point weight ≤e^{−(h_1−δ)m}.

## 2. Arbitrary template-library coverage bound

For the time-dependent affine approximate relation (2) of the preceding actual partner theorem, fix the tolerance ε and physical cell partition with K cells used in its multiplicity proof, and a failure fraction η<1/2. For any one prescribed template, **irrespective of whether its Fourier centers mismatch**, each fixed x permits at most
\[
        \sum_{k≤\eta m}\binom mk K^k
            \le(m+1)e^{m b_\eta},\qquad b_\eta=H_2(\eta)+\eta\log K       \tag{3}
\]
distinct y's. Indeed fix the bad date set, then y's good half coordinates are ε-close to prescribed functions of x, while the labels of its k bad dates in fixed physical cells determine it uniquely by periodic expansivity. Unknown bad sets sum as before. This argument uses neither signed phases nor any Gibbs independence across dates.

For an arbitrary deterministic library \(\mathcal L_m\) of at most exp(s m) such templates (with the same tolerance, η and fixed finite Lipschitz bounds, but arbitrary time-dependent shifts), take the union of their pair events. For every fixed x, the number of admitted y is at most (m+1)e^{m(s+b_η)}. Restrict y to the good typical set in (2), where its probability ≤e^{−(h_1−δ)m}; include the probability of bad y only once, not once per library template. Integrating x under its actual independent half-density law therefore gives
\[
 (\omega_m\otimes\omega_m)\{\text{some template in }\mathcal L_m\text{ matches}\}
       \le C_\delta e^{-c_\delta m}
            +(m+1)e^{-(h_1-\delta-s-b_\eta)m}.                           \tag{4}
\]
Whenever s+b_η<h_1 this is exponentially small for a fixed sufficiently small δ. This controls the positive absolute pair population, and the same conclusion holds for its fraction conditional on *any* true dense-pair subevent of probability bounded below: divide the bound by that probability. No lower bound on the mass of such a dense subevent is assumed here.

If each template has the actual uniformly informative Fourier discrepancy of the preceding theorem, that stronger absolute product bound ≤Ce^-cm per template and the true pressure growth give the additional normalized estimate
\[
              (\omega_m\otimes\omega_m)(\text{union})
                         \le C e^{-(2P+c-s)m}.                           \tag{5}
\]
Thus a library with subcritical entropy cannot cover any positive fraction of the true generic half-density pair population; even for full informative templates, positive coverage forces s≥2P+c asymptotically (with c the fixed gap exponent proved for those template parameters). This does not contradict the previous exponential absolute deletion: it identifies why its uniform per-template gain cannot simply be summed over a library representing most pairs.

There is an exact complementary ceiling in the simplest literal informative normalizer: choose B_j=−I, v_j=L^j v for all j and all v∈G_m. Each pair x,y is in exactly one exact template, with v=x+y. The family has |G_m|=e^{Hm+O(e^{-Hm})} members and is informative by the literal −I Fourier separation. This finite explicit library covers every pair, but its entropy rate H is far too large to sum the previous exponential absolute per-template bound without checking the exponent. Equation (5) is a genuine statement of the required entropy cost, not a dismissal of possible signed cancellation across such templates. The pressure law total e^{2Pm} itself constrains any universally valid per-v bound e^-cm to c≤H−2P for this particular full family (by summing over v), so there cannot be a purely absolute per-template exponent larger than that margin for all v.

An even simpler specialization for bare displacement libraries A_m⊂G_m of size ≤e^{s m}: for each fixed x, potential y with y−x∈A_m are at most |A_m|. Therefore by the same typicality argument as (4), with b_η=0,
\[
      (\omega_m\otimes\omega_m)\{y-x\in A_m\}
          \le C_\delta e^{-c_\delta m}+e^{-(h_1-\delta-s)m}.              \tag{6}
\]
This is the entropy lower threshold of the **positive** primitive-pair displacement population, not the diagonal reroot law of entropy χ (different Gibbs temperature and correlated pair). Both facts explain why the remaining dense displacement/affine families matter. None evaluates the complex relative phases of different primitive orbits there, and a small positive *fraction* of an exponential mass is not a trace-scale bound. In particular (4),(6) do not themselves give absolute or signed O(1) mass, while the informative absolute deletion theorem does give its stronger bound only for sufficiently small template libraries. The canonical pinned compensation and BGS remain unresolved.

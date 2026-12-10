# Actual Floquet endpoint readouts versus jittered positive transport

**BGS-TRACE-424 (scoped).**

This note specializes the [one-copy Gaussian cutoff](physical_edge_predictive_gaussian_cutoff.md) and its [finite predictor and spectral erasure law](physical_edge_predictor_erasure_experiment.md) to the **actual unitary endpoint** and to the Heisenberg readout. It does not assert a spectral form factor, a microscopic Floquet eigenangle law, or a late-time Weyl Egorov theorem. In particular no dynamical cancellation in the Floquet unitary is presumed: choosing it as one decoder is enough for the limitations below.

Let \(\chi=e^{i\Phi_\tau}\), \(E=E_{N,+}\). For a real continuous score \(s\) on the circle, put \(f=s\circ\chi,\ \mu=\int fdx,\ \nu=f_*dx,\ V=\operatorname{Var}_{dx}(f)\), and let
\[
  B_{N,j}=U_N^{-j}s(E)U_N^j,\qquad
  T_{N,j}=N\int f(F_\tau^j x)P_{q_N(x)}\,dx .
\]
\(T_{N,j}\) averages the exact transported function over each nearest-grid square before applying the native positive frame; it is **not** the unjittered grid sample and is not the Weyl quantization. The [single-clock individual packet calculus](physical_edge_functional_calculus.md) gives the empirical spectral law of \(s(E)\) tending to \(\nu\). Indeed tests by real/imaginary trigonometric polynomials in \(E\) follow by norm approximation on each packet and the tight resolution; uniform approximation then treats continuous tests. Thus all \(B_{N,j}\) have this same limiting marginal exactly independently of \(j\).

## A sharp positive-transport failure in Schatten norms

For every sequence \(\liminf j/j_0>1,\ j_0=\log N/(2h_\tau)\), and every fixed \(1\le r<\infty\),
\[
 \left(\mathrm{tr}_N|B_{N,j}-T_{N,j}|^r\right)^{1/r}
        \ \longrightarrow\ \left(\int|f-\mu|^r dx\right)^{1/r}.              \tag{1}
\]
In particular the normalized Hilbert–Schmidt discrepancy tends to \(\sqrt V\), and \(\liminf\|B_{N,j}-T_{N,j}\|\ge\|f-\mu\|_{L^\infty(dx)}\). These statements are uniform if the true unitary \(U^j\) is replaced by **any** sequence of unitaries. To prove them, the spectrum of \(T_{N,j}\) tends to \(\delta_\mu\) by the cutoff, and \(T_{N,j}\) is uniformly bounded, hence \(\|T_{N,j}-\mu I\|_{S_r,N}\to0\). Apply both triangle inequalities to \(\|B_{N,j}-T_{N,j}\|_{S_r,N}\); finally send finite \(r\to\infty\) for the operator-norm lower bound. This includes every Heisenberg sequence \(j\asymp N\); it does not identify the operator-norm limit or rule out useful late-time estimates for unrelated quantities.

At critical clocks write \(p=\mathcal N(t)\), \(\nu_p=(1-p)\nu+p\delta_\mu\). For any Hermitian \(B=s(E)\), at each finite \(N\) one has the exact rearrangement identity
\[
 \inf_{W\ {\rm unitary}}\|W^*BW-T_{N,j}\|_{2,N}
         =W_2(\nu_B,\nu_{T_{N,j}}).                                         \tag{2}
\]
For Hermitian eigenbases the matrix of squared change-of-basis overlaps is doubly stochastic and gives a coupling with exactly this squared Hilbert–Schmidt cost; pairing the two ordered eigenlists is a unitary achieving the one-dimensional optimal transport. Therefore the left side in (2) tends to \(W_2(\nu,\nu_p)\); the actual \(U_N^j\) has at least this limiting lower bound, but need not attain it. It is strictly positive when \(p>0,\ V>0\), since the two variances differ. In particular it is \(\ge (1-\sqrt{1-p})\sqrt V\).

## The actual spectral outcome no longer tracks its labeled classical target

Prepare one tent at the nearest grid point of a **continuous** uniform \(x\), evolve by \(U_N^j\), measure \(E\), and call the circle outcome \(Z_N\). When \(\liminf j/j_0>1\), the joint law of \((F_\tau^j x,Z_N)\) tends weakly to the product of area and \(\chi_*dx\). For every fixed continuous test pair \(a\) on the torus, \(b\) on the circle, the centered correlation is
\[
 \int (a(F^j x)-\langle a\rangle)
       \operatorname{Tr}\{P_{q_N(x)}U^{-j}b(E)U^j\}\,dx=o(1)
\]
by the full-ensemble version of (8) in the cutoff proof, treating real and imaginary parts. The tracial marginal of \(Z_N\) tends to \(\chi_*dx\); finite sums of product tests are uniformly dense on the compact product. Consequently the labeled error of the actual readout, not the optimized decoder, is
\[
 {\mathbb E}\big[(s(Z_N)-s(\chi(F^j x)))^2\big]\ \longrightarrow 2V.    \tag{3}
\]
At the critical window, the exact finite identity (1) of the predictor note gives
\[
  \mathrm{Risk}(\operatorname{PVM}(B_{N,j}))
       = R_{N,j}(f)+\|B_{N,j}-T_{N,j}\|_{2,N}^2 .
\]
The sharp lower bound over all conjugate PVMs thus tends to
\(pV+W_2^2(\nu,\nu_p)\), with the actual \(U^j\) subject to the same lower bound. The extra term arises because a quantum outcome with its fixed spectral marginal cannot simply return the constant \(\mu\) on the erased class.

For example, choose any threshold \(s_0\in(.1,.3)\) of the [scaled-sine detector](physical_edge_clock_capacity.md) for which the physical area law has no atom. Let \(D_N=\mathbf1_{\{\operatorname{Im} E/(16\pi\tau)>s_0\}}\), where \(\operatorname{Im}E=(E-E^*)/(2i)\) and the displayed notation denotes its spectral projector. Set \(J=\mathbf1_{\{\operatorname{Im}\chi/(16\pi\tau)>s_0\}}\), \(d=\int Jdx\in(0,1)\). Continuity of the threshold ensures \(\mathrm{tr}_N D_N\to d\); the cutoff accommodates the bounded measurable target \(J\). Here \(\nu\) is Bernoulli(\(d\)) and \(W_2^2(\nu,\nu_p)=p\,d(1-d)\): after pairing the common masses at 0 and 1, send \(p(1-d)\) of the atom at \(d\) to 0 and \(pd\) to 1. Thus the mismatch probability of the physical projected readout is at least \(2p\,d(1-d)\) in liminf; this is the exact asymptotic minimum over all conjugations, and every conjugation gives \(2d(1-d)\) at supercritical clocks. This tests single-copy labeled prediction, not quantum ergodicity of eigenstates or any unconditioned trace correlation of \(U_N\).

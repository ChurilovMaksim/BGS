# Polynomial-width stationary contact: external random-walk multiplier calculus and collective IBP

**Native conditional strip upgrade of cff81cda/7d42c6e5.** Keep their complete opposite ordinary Weyl shifted source pair, exact state permutations T_j and relative increments 1+d_j=e(e_j·w)exp(r_j), w=x−y+v, ||r_j|| in a fixed independent-date strip ≤C/N. Here use L=floor(N^{1−a'}) with small fixed a'>0, ε=N^-1/2, and full relative-date algebra strip ρ_N=N^-a, where 0<a'<a<(1−a')/2. Assume the actual signed translated-word bound in this polynomial strip from the explicit variable recurrence adaptation of 5d9ba97a; its small/large threshold δ must satisfy the Taylor and budget inequalities there (in particular δ>a and a+δ(2b−1)<1 for the fixed exponent b used in that recurrence). The pure old guiding marks remain exact boundary translations. We prove that the *large contact power* can be retained as a finite seam external Fourier multiplier with uniformly bounded scaled moments, and each discrete IBP gains N^-a'. We do NOT put this polynomial power into the full A_{ρ_N} norm. The resulting soft contact has physical width N^{-(1−a')/2} (larger than stationary N^-1/2), suited to subsequent relative analytic stationary evaluation. No native scalar cubic value follows.

## 1. Lazy random walk finite seam Fourier calculus

As in 7d42c6e5,

    D=Σ d_j d_j^#,
    P=1−D/16=P₀(w)+Δ,
    P₀=3/4+(1/16)Σ_{j=1,2}(e(w_j)+e(−w_j)),   ||Δ||_fixed≤C/N.

P₀ is the characteristic function of the symmetric lazy nearest-neighbor walk on Z² with mass 3/4 at zero and 1/16 at each ±e_j. Write p_t(l)≥0 for the coefficient of P₀^t, i.e. its t-step distribution, including t=0. For every fixed external exponent C, scaled degree d≥0, and 0≤t≤L,

    Σ_l p_t(l) e^{C ε|l|₁}(1+|l|₁/√L)^d ≤ C_d,
    Σ_l |p_t(l−e_j)−p_t(l)| e^{C ε|l|₁}(1+|l|₁/√L)^d
                    ≤ C_d (1+t)^−1/2.                     (1)

Proof: dominate the scaled polynomial by C_d exp(|l|₁/√L), and split absolute coordinate exponent into the four signs. For each resulting tilt τ with |τ|≤C ε+C_d/√L, the symmetric single-step moment generating function satisfies M(τ)≤exp(C|τ|²), so M(τ)^t≤C for t≤L and ε√L=N^-a'/2≤1. Under exponential tilt, p_t(l)e^{τ·l}=M(τ)^t p_{t,τ}(l). The first bound follows. For the second, the tilted single-step law still assigns a uniformly positive fixed mass to both 0 and e_j (for sufficiently large N; small N absorbed in constants). Decompose it into a fixed-mass mixture of the equiprobable {0,e_j} Bernoulli and a residual positive law. The number B of such choices in t steps is Bin(t,λ_0) with fixed λ_0>0. Conditional on B, the convolution contains the length-B one-dimensional binomial distribution; its l1 adjacent-shift difference is exactly twice its maximum point mass, ≤C/sqrt(1+B) by unimodality and Stirling. Convolution by any probability law does not increase l1 difference. Averaging over B gives C(1+t)^−1/2 by the elementary binomial lower-tail estimate. After undoing tilt, the extra factor exp(τ_j) in the translated density costs O(|τ|)≤C/√(1+t), since t≤L. Summing the four signs proves (1).

In particular for the external functions

    b_j^0=(e(−w_j)−1) Σ_{t=0}^{L−1} P₀^t/16

the same weighted scaled Fourier norm is ≤C_d √L. This is the derivative improvement over a coefficientwise O(L) bound: the external character times the walk kernel acts as its adjacent difference.

## 2. External–internal norm class and the actual exact b_j

Represent a mark as an absolutely convergent sum of terms f(w)S(X,Y,v), with f a finite seam-variable function (or its absolutely convergent Fourier series) and S a full independent-date analytic relative function. For fixed d and C define the projective bound of such a representation by

    Σ_terms [Σ_l |fhat(l)| e^{C ε |l|₁}(1+|l|₁/√L)^d] ||S||_{ρ}.

The shifted signed trace bound of 5d9's exceptional-mode proof (at its separately justified polynomial strip adaptation) pays this norm: each e(l·w) contributes only one exceptional scalar mode at each of the two source terminal dates, plus a real scalar e(l·v); the remaining S is expanded in the full-date strip. The large label exponential is the actual exceptional exp(Cε|l|), not exp(ρ|l|). Multiplication is submultiplicative at each fixed d,C, by the ordinary convolution inequalities.

Write ar d_j=d_{0,j}^#+δ_j^#, with d_{0,j}=e(e_j·w)−1 and ||δ_j||≤C/N in a fixed strip. In the exact definitions

    χ=P^L,    b_j=(d_{0,j}^#+δ_j^#) Σ_{t<L}(P₀+Δ)^t/16,

use the finite binomial expansion in Δ. In the norm of the preceding representation, χ costs O_d(1): for each b≤L, use (1) on P₀^(L−b) and ||Δ||^b≤(C/N)^b, so the sum is ≤C(1+C/N)^L. For the d_{0,j}^# term of b_j, (1) gives at t−b a cost C(1+t−b)^−1/2 times (C/N)^b binom(t,b). For b≤t/2 this sums over b to C(1+t)^−1/2 exp(Ct/N); for b>t/2 use the bound C on the external term and the binomial tail ≤C(2e C/N)^(t/2), summable (small t absorbed). Summing t<L yields C√L. The δ_j^# term costs C L/N, smaller. Thus uniformly in the full analytic norm strips within the fixed radius,

    ||χ||_mixed ≤ C_d,     ||b_j||_mixed ≤ C_d √L.            (2)

The fixed d refers to the scaled moments; constants may grow with d but J below is fixed. The same proof applies with larger fixed C in the external weight. This avoids any exponentially large norm of P₀^L in A_{ρ_N}.

## 3. Exact shifted difference in the mixed class

A one-grid transported state changes all independent date coordinates by full algebra O(1/N) and changes w=x−y+v by an analytic increment η of that same size (the pure shift in real v may be folded modulo the lattice since f is periodic). On a fixed-fraction loss of the polynomial full-date strip, the difference of S costs at most C N^{a−1}||S||_ρ by the same Fourier monomial argument as cff81cda (3).

For the external part, use the exact Fourier expansion

    f(w+η)−f(w)=Σ_l fhat(l) e(l·w) [e(l·η)−1].

The bracket is a full-date analytic coefficient with norm ≤C |l|/N exp(C|l|/N). Pay the last factor by increasing the fixed external exp(C' ε|l|) budget (since N^-1≪ε), and pay |l| by one more scaled moment times √L. A shift without a difference has the same representation with bracket e(l·η), bounded by the same slightly increased external budget. Thus the exact shifted product difference fS∘T_j^-1−fS has mixed bound, in the next smaller full-date strip and next lower scaled moment/weight budget,

    C [√L/N + N^{a−1}] ||fS||_mixed,higher.

This extends by summing representations; only finitely many IBP steps are taken, so begin with sufficiently large fixed scaled moment degree and fixed external exponent margin. No pointwise replacement of a complex coefficient is used.

Multiplication by b_j then gives for the exact divergence operator 𝒟 of cff81cda

    ||𝒟 R||_mixed,next
       ≤ C [L/N+√L N^{a−1}] ||R||_mixed,higher
       ≤ C N^−a' ||R||_mixed,higher,                       (3)

because a<(1−a')/2 and L≈N^{1−a'}. In particular R_0=1 has bounded mixed norms to every required fixed order and R_J=𝒟^J1 has mixed bound O_J(N^-a' J) after the fixed decreasing strip schedule. This is the full coefficient iteration, with the exact finite state relabeling/permutation already established in cff81cda; no modular boundary is differentiated.

## 4. Collective signed identity and precise contact scale

Iterate the exact discrete identity

    Σ C R=Σ C χ R+Σ C 𝒟R

on the full state set. The remainder is paid by the signed product word estimate in this mixed class, uniform over the actual old Weyl grid, not the unsigned root mass. After the N² labels and twirl factor 1/N, its bound is O(N^C N^-a'J), with C fixed by the signed word and label normalization (unmarked corrected words C=3 suffices up to possible polylog). For arbitrary D choose fixed sufficiently large J>D/a'+O(1). Thus

    (1/N)Σ C = (1/N)Σ C χ Σ_{j<J} R_j + O_D(N^-D).

On real states χ=(1−D/16)^L, with D determined by the exact full coefficient increments. From d_j=d_{0,j}+O(N^-1), on the physical torus D is comparable to |w|² up to O(N^-2) for small w, and uniformly ≥c away from any fixed neighborhood of w=0. Quantitatively D≥c dist_T(w,0)^2−C/N². Hence

    0≤χ≤C exp[−c L dist_T(w,0)^2]

with the harmless exp(CL/N²) absorbed. Its natural stationary contact width is L^-1/2=N^{-(1−a')/2}≫N^-1/2. This is a soft analytic Gaussian-scale contact, not a hard indicator; no unsigned deletion at its boundary is made in this source. In the critical joined coordinates, the *fixed full algebra* O(N^-1) relative increment and the bare phase curvature suggest a Banach analytic Morse stationary analysis on this Gaussian contact. The necessary signed stationary remainder/Poisson closure is separate.

This proves a genuine arbitrarily power-small collective nonstationary remainder at polynomial contact width under the explicit native polynomial-strip word adaptation, not just a pointwise stationary estimate. It is the unmarked corrected twirl version; actual long chronological source histories need their finite differential shifts in this polynomial external norm, and the exact literal W6 ratio on shifted branch labels must not be silently replaced. The complete scalar exceptional cubic and native J2/Sine2 remain open.

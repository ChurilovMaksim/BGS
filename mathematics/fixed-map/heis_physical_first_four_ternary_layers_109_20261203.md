# Negative full signed window at 3^109, with the original fixed physical kick

At exactly N=3^109, τ=10^-80, the original signed Q_N/W is <−0.024. Together with the preceding ternary finite results this extends the run of negative physical original-window certificates from j=8 through j=109. It is not a limiting claim or an additional new infinite subsequence at fixed coupling. The proof uses the stronger original sinc-majorant and fractional transport kernel from [fractional spectral transport](heis_physical_fractional_transport_ternary_20261203.md); the arithmetic of the original mask is checked by 800-cell rational intervals. No use is made of the hole-gradient identity that required correction in the separate ternary void proof.

## Quantities and transport area

Let r=4N/3, e(x)=exp(2πix), a=10753/10^6 and b=4684/10^6. If (θ,φ) are a true physical and a bare eigenphase paired with probability |<u_i,v_h>|²/N, δ is their principal angle in turns and ℓ=||δ||≤1/2, then d_k²=E|e(kδ)−1|². The public chronological bound for k≤r gives d_k²≤a²(k/r)+20ab(k/r)^{3/2}+(20/7)b²(k/r)². This gives d_r≤d=sqrt(a²+20ab+20b²/7)<0.034434. Write P=Pr(ℓ≥1/(2r)), L=N E[ℓ;ℓ≥1/(2r)].

The geometric sum gives, for any ℓ≥1/(2r),
  r^−1 Σ_{k=1}^r |e(kδ)−1|² = 2+1/r−sin((2r+1)πℓ)/(r sin(πℓ)) ≥1.36.
Indeed r sin(π/(2r))>25/16 by the cubic Taylor lower bound at this r. Right Riemann sums for powers x^s on [0,1] exceed integrals by at most 1/r. Thus P≤[a²(1/2+1/r)+20ab(2/5+1/r)+(20/7)b²(1/3+1/r)]/1.36<0.000355.

Now the Bernoulli B₂ Fourier series, equivalently Parseval for a translated sawtooth, gives exactly Σ_{k≥1}|e(kδ)−1|²/k²=2π²ℓ(1−ℓ). One elementary proof uses the indicator of an interval of length ℓ: Parseval for its variance ℓ(1−ℓ) sums twice the positive frequencies |e(kℓ)−1|²/(4π²k²). Restrict to long ℓ, bound the omitted Fourier tail by 4/r, and retain global d_k² on the positive partial sum. Since ℓ²≤.01ℓ+.5ℓ·1_{ℓ>.01}, this gives
  L ≤ [M+4(N/r)P]/[2π²(.99)] + .5 L_far/.99,
where M=NΣ_{k≤r} d_k²/k² ≤ (3/4)(122a²+40ab+20b²/7), L_far=N E[ℓ;ℓ>.01]. For ℓ>.01, J=floor(1/(2ℓ))≤50 and J≥1/(4ℓ); summing |e(kδ)−1|²/k²≥16ℓ² for 1≤k≤J, we get L_far≤(N/4)Σ_{k≤50} d_k²/k² ≤T/4 with
  T=(3/4)[4.51a²+40ab sqrt(50/r)+(20/7)b²(50/r)].
Indeed H_r≤1+log r<122 (e>2.718, (2.718)^121>r) and H_50<4.51. This yields L<0.000726. The improvement on the earlier absolute estimate comes from the complete Fourier weights in the long sum: the elementary short chord estimate alone loses too much near kℓ≈1.

For t=m/N let the Fourier error be Δ_m=(Tr U^m−Tr M^m)/N. From the fractional short/long random-bin proof in [fractional spectral transport](heis_physical_fractional_transport_ternary_20261203.md), preserve the short derivative contribution, but on long pairs use the better separate mass fraction P (the former proof replaced it by 2rL/N). Long start cells have total sum of squared cell masses ≤2NP and long end cells ≤(1+2r/N)NP+4rL. Hence
  E²=Σ_{N<m<2N}(w(m/N)/W)|Δ_m|²,
  E ≤ 2π√24·(3/16)d + √8 (√(2P)+√((11/3)P+(16/3)L)) <0.477423.
The dimension factor is correct: here intervals have unscaled length 1/N and the coupling probabilities have total mass 1. In the cited crowding inequality the fractional masses themselves were unnormalized, of total N. The corresponding remainder polynomials in the companion replay use π≥3.14 and π≤22/7.

For every individual frequency there is also a quite different bound:
  |Δ_m| ≤ (d+0.30 d²) (m/r) + 2P =: B_m.
On short pairs set C=|e(rδ)−1|, so rℓ=arcsin(C/2)/π. By positivity of the arcsin power series, arcsin v ≤ v+(π/2−1)v² for 0≤v≤1. Therefore E[rℓ;short]≤d/(2π)+(1/2−1/π)d²/4, using E[C;short]≤d and E[C²;short]≤d². Multiplication by 2πm/r gives the displayed upper since (π−2)/4<.30, and each long pair costs at most 2. This only bounds the complex difference; no assumption on the phase of a bare trace is used.

## Pay the primary peak and only the deepest tail by their appropriate estimates

Set S(M)=Σ_{N<m<2N}(w/W)|Tr M^m/N|². Exact previous replay gives S(M)<.558784+20/N. For dindex=1,2,3,4 consider all original atoms m/N=4k/3^dindex with 3^dindex/4<k<3^dindex/2 and 3∤k. At dindex=1 this is just m=r and |Tr M^r|/N=1; unitarity prohibits any increase in its squared trace. For dindex=2,3,4 the normalized bare amplitudes have modulus c_d=3^{1−dindex}, as follows from the actual scalar linear cat trace square. The cross contribution on these atoms is at most C_4=Σ (w/W)·2 c_d B_m. Let T_4 be the bare sum of squares in every other frequency, including all 4∤m times. Nonresonant regular times have total ≤w(1)/(NW) and are paid by the old replay. Cauchy–Schwarz bounds the remaining cross contribution by 2 E √T_4. The full quadratic difference term ≤E² can be paid over all frequencies, even though no change at all was charged to the principal peak. Thus (subtracting the same entire background, cost 20/N relative to W)
  Q_N/W ≤ S(M)+C_4+2E√T_4+E²−1+20/N.
The companion replays the original 547-atom audited upper sum BU; by construction this is the first seven layers of hi[floor(800t)] times c_d² plus explicit positive tails (including the regular term 1/3^81, bigger than the needed 1/N). To bound T_4 subtract the same upper summands of the first four levels from BU, **not** undecorated lower or sampled values; remaining upper terms still cover the entire complementary set. Thus the original conservative BU includes even the tiny finite-size term in the displayed S(M) bound. All divisions by W use the positive interval lower WL. The resulting bounds C_4<.076396, T_4<.013841 and the joint exact rational upper −.02455663800027067 prove the stated margin. This is the actual full signed post-Heisenberg observable at one further finite size. A numerical floating evaluation of the physical matrix is neither needed nor justified.

Reproducibility: run [the exact replay](../../computations/verification/heis_physical_first_four_ternary_layers_109_replay_20261203.py) in normal and optimized Python. The combined effect is a rigorous bound under fixed pin through this exponent, not a basis for extrapolation beyond it.

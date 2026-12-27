#!/usr/bin/env python3
"""Standalone explicit local integration of reviewed TRACE-1770--1777 after TRACE-1765.

No git commit, push, merge, or artifact publication. Exact immutable reviewed
proof/audit/replay/Lean SHA manifest preflight; local --apply only.
"""
from __future__ import annotations
import argparse, ast, hashlib, json, os, re, subprocess
from pathlib import Path

D = '2026-12-27'
TEX = 'manuscript/unified_sections/fixed_map_frontier.tex'
E = Path('evidence/research/neumann_native_inverse_coherent_winding_20261227')
M = Path('mathematics/fixed-map')
PRIMARY_SHAS = {'ArbitraryCalendarTubeArithmetic.lean': 'a4684e33ac06bacc9437de1205bad26c70f86ea9a5d0339b21cee8b1d5b56878',
 'ArbitraryWordOptimalWindingFinite.lean': '5322fbb00270f5f02b47b9b674d35618f7c35e79152672b55d183140af3d9f8c',
 'NativeFixedPhysicalCouplingInverseFinite.lean': 'de647c80aa4c27684a6fa87dc9d2058cfd1330013194381f007664e0c0c6b206',
 'NativeSeparatedOneStepLinearFinite.lean': '786c93cb1f5e271dafdcf97e20a9a0a79c231c647f2a2e47a7b774bc022e9928',
 'PrimeOrbitGibbsTransportFinite.lean': '8d40a943042f556755785559c7acf4e8cee61a5296ad6201986c311be1049377',
 'SpectralPowerComparatorFinite.lean': '31011e1ed73ce45b6c4d9f38d81a59135b0c557f13422c2967cda173443c050b',
 'ThreeMomentLinearInverseArithmetic.lean': '6cfe10b7aaa9843005c8661d54a3e2e46cae5ddb7bef38f314f1148935263b66',
 'UnshadowedOddWindingFinite.lean': 'befd7c63bc1e295986004236f1960c68ac1c77a9a0eb616e366a296586374042',
 'anchored-arbitrary-word-and-blank-operator-extension.md': '1f2c4ea8025efcf656d6a8023d5e1d9b5f8e7a60fc48a66a841b7297abff21df',
 'arbitrary-calendar-convex-tube-replay.py': 'f91a71b515c07abf7ce80d3c93b3800c6b88fef82a7bcc6cb34a8cc97b4c7c0d',
 'arbitrary-calendar-convex-tube-winding.md': '977ee1686648669acbcb11ac270ad6758e0bcc29ccc8f42e52e2c6a2ef6fdb60',
 'arbitrary-word-block-signed-union.md': '3a42e1843cb8fcb2b47309777a578e5a03108d995eda718fd9959457eab160a1',
 'arbitrary-word-optimal-winding-replay.py': '7f3156d9eab7ea8b639b8cf847c2f1881014b32da9b3af2f9b6ee146d7b155da',
 'audit-circular-gibbs-transport-dense-replay.py': '915029cdee17a1aa4cfa20a98105015bf20ef175c577b9e92f334f8c25f44e73',
 'audit-circular-gibbs-transport-dense.md': '539261fa35e0ee697ae686909d89f0a074afe8d7ce0c75c85793c2da0bd14eac',
 'audit-final-inverse-winding-exterior.md': '925b73e18bf8f8d00d7c22d6642cf8c0cbee1511a59acc3d9f5105e7392a1570',
 'audit-linear-inverse-refinements-exterior.md': '97d9c7ff3238ab614ce0da67ec62331a597c6faab11999ecb3472609b04dfea5',
 'audit-native-fixed-physical-calibrated-inverse-alt.md': '994a17c071bde75e85952ad2adf3f0f14e7a1a37ace9700bb61d886270c55e79',
 'audit-native-one-step-calibrated-inverse-alt.md': '3b4a3db63d11e5c1469dbb67289697d25e3786033f7db187be26beabdb3b5266',
 'audit-native-three-moment-linear-inverse.md': '3852c9953e29e2a5f92b5a10cc3a42f1c89a96f8bea4546f48fa7b242163749b',
 'audit-native-three-moment-linear-replay.py': 'a2636dcb58d53abdee9420aa9b28a2bdb7d5567f0a083cf87ed14497c80d259c',
 'audit-one-step-calibrated-inverse-replay.py': 'b4e9ed44843d47839fa1c64501aadf4c12b8a1776f0d5276714c886b93840a62',
 'audit-one-step-calibrated-inverse.md': '8e3c4676c08fb34617bce12c3d8e1e39d5e9133094bd6ea2394983a9d0afd207',
 'audit-prime-clock-dense-replay.py': 'ee3f68f84d2748e8381903c630c69cf2b03c233c9e173b28c2ccd7d8ead0efad',
 'audit-prime-clock-projective-dense.md': '4334c382dad13b57795bf15132fbd9f6f4bfc824d34af3a603514fe983fba1c4',
 'audit-symbolic-prime-orbit-frobenius-alt.md': 'd0a9c1b1223ed443e2c4de4f1819dcd8433cdb885763f95f65b154baba3abd7c',
 'audit-unshadowed-odd-winding-dense.md': '0818dc58eae3a8cebd28474b148635ea71842c6bbcbd1b8d4bbf66e62113118d',
 'circular-gibbs-microscopic-transport-stability.md': 'd8e5bec0bdac5fbabd5a8be26f8ebf3d2349266726a3bdc9663930918a4899d2',
 'native-finite-feature-calibrated-inverse.md': '2a743a243fb6a5236563a749bd798bf1593472ed074df318bcce4bdf3aee401e',
 'native-fixed-physical-coupling-calibrated-inverse.md': 'c077bc7ee78ae1b50870ffd157be03fcdbba1c3eb3a30e8a50529d60e9dbe8dd',
 'native-fixed-physical-coupling-inverse-replay.py': 'd227c53aa217793cbe9f72d842ef5295a26c8cde3ed34e3a7965de520a483092',
 'native-one-step-calibrated-inverse.md': '2c06595060238275bd9e65661e402d2b8709e31f5ca8fd7417d87a89094b1917',
 'native-prime-clock-projective-pin-extraction.md': '9c036a94d294fc40e5c525c6fab77b0b48cae5b0c94bff8af6ffbb732d54fc2f',
 'native-separated-one-step-linear-inverse.md': 'a8aa93287618fe0de5f299dddc20b76a5db7d5f4519ff54c3759247a7ad36916',
 'native-separated-one-step-linear-replay.py': 'be5f57e5cf0bf89a405bff7223a268251fac3959ad0a8b31d70868bda938e2e4',
 'native-spectral-power-comparator.md': '2a7fefff6d1bd6358f93e16b7424433335515b7118c796f68b5954f0fac24d7d',
 'native-symbolic-prime-orbit-frobenius.md': '8faacfca5177047c9e99b5365ebd4c967eaac9c3be8e3df4ff5836632f0a21e0',
 'native-three-moment-full-adjoint-inverse.md': '4af6c9d746333b8358322ec086401025bd5191630c05d4b71439678f8d5ca43d',
 'native-three-moment-linear-inverse.md': '0f1f98456de80c7bdd2f6c07d06d6e7b80fb27d02af81c46e5ac8dec6172e0b1',
 'native-three-moment-linear-replay.py': '6e186030addfe351a62ceaa120e84dd2580ba3e8f054c8f85c071a84a66b98df',
 'optimal-deleted-winding-large-sieve-obstruction.md': '93c393744d06b26c9618398c3c360e569095feb827c781e38abec322317c7737',
 'spectral-power-comparator-replay.py': '88f7e6a41750270f4f177a7fbe1b5385a5b7862708187131b33f7806ccc5c979',
 'symbolic-prime-orbit-frobenius-replay.py': '5cedb2f22e247ec7ca1c647d3a6c7bdf08a9ddac4d6387e6f825b9f2c4d53752',
 'unshadowed-odd-winding-operator-obstruction.md': 'ffc122f082141efe77855f30cdd54c42413420dc1013403572699c6f73940921',
 'unshadowed-odd-winding-operator-replay.py': 'c8e595c7f04e5399d48d105be9488774ab9ced09f2eca97c507e750e704993dd'}
SPEC = [('1770',
  'native-one-step-calibrated-inverse.md',
  'native-one-step-calibrated-inverse.md',
  'Exact calibrated fixed-support one-step native inverse and dimension-uniform finite-feature physical-time metric',
  ['522', '826', '1609', '1740'],
  'Exact first four complete balanced one-step h=0 moments determine centered fixed-support algebraic scores modulo four half-shifts at '
  'any nonzero algebraic beta=N tau. Two nonzero parity calibration coefficients select actual pin. Quantitative four-atom Hausdorff in '
  'full adjoint norm O(eps^(1/4)); at fixed small physical tau (including literal 10^-80) exact scaled Weyl probe metric controls '
  'coefficient l2 even for unbounded N tau. Full-adjoint canonical square-root/absolute precision o(N^-6)/o(N^-8), local weak transfer '
  'o(N^-4); dimension-independent 4s real scalar feature tensor contractions of degrees <=4 give score inversion only, canonical '
  'o(N^-10)/o(N^-12), local weak o(N^-8). Neither input follows from existing long-time conditional estimates, and no comparator with '
  'known literal pin statistics supplied. Separated actual four reference atoms (only two nonzero independent calibrated parity blocks '
  'required) improve to linear error in eps via a=sigma0/72, 35000 a^-6 eps once 32(147 eps)^(1/4)<=a/4. Full-adjoint canonical root/add '
  'and W1 precisions o(N^-3/2), o(N^-2), o(N^-1); projected feature precisions o(N^-5/2), o(N^-3), o(N^-2).',
  ['verify_neumann_one_step_inverse.py', 'verify_neumann_fixed_physical_inverse.py', 'verify_neumann_separated_one_step_linear.py'],
  ['NativeFixedPhysicalCouplingInverseFinite', 'NativeSeparatedOneStepLinearFinite'],
  ['audit-one-step-calibrated-inverse.md',
   'audit-native-one-step-calibrated-inverse-alt.md',
   'audit-native-fixed-physical-calibrated-inverse-alt.md',
   'audit-final-inverse-winding-exterior.md',
   'audit-linear-inverse-refinements-exterior.md'],
  ['EXT-POPESCU-2023']),
 ('1771',
  'native-prime-clock-projective-pin-extraction.md',
  'native-prime-clock-projective-pin-extraction.md',
  'Exact rare prime-clock orbit and integer tomography inverse of the four physical projective pin spectra',
  ['522', '1005', '1609', '1740', '1770'],
  'Exact h=0 physical spectral-class law at primes p>5: orbit multiplicities modulo p reveal four fixed half-character powered spectra '
  'despite arbitrary primitive collisions. Nonresonant intensity separation matches lanes; integer tomography from 2^(k-1)>N³ distinct '
  'prime clocks determines unordered projective spectra, with optional two-clock simple-lane rigidity. Qualitative PNT gives O(log N) '
  'clocks in fixed positive-width proportional band eventually. Requires exact atom identification and counts (rounding accuracy <1/(2 '
  'Delta_p)), not conditional Haar moments, or approximate spectral measures; unmarked data leave four-lane permutation, no scalar pinned '
  'limit.',
  ['verify_neumann_prime_clock_projective.py'],
  ['PrimeOrbitGibbsTransportFinite'],
  ['audit-prime-clock-projective-dense.md'],
  ['EXT-POPESCU-2023', 'EXT-ZAGIER-1997']),
 ('1772',
  'native-symbolic-prime-orbit-frobenius.md',
  'native-symbolic-prime-orbit-frobenius.md',
  'Exact marked symbolic prime-orbit Frobenius recovery of individual native pin intensities',
  ['522', '1609', '1740', '1770', '1771'],
  'Same-support two-parameter symbolic deformation makes p-adic spectral projectors integral at all rational compatible points for good '
  'primes p>N; formal characteristic-zero frequency labels retained under coefficient reduction. Primitive orbit mod-p cancellation, '
  'matrix trace Frobenius and four Walsh marks recover each half-pinned trace intensity modulo p, with labels. At fixed N infinitely many '
  'exact marked symbolic clock data determine characteristic-zero coefficients of finite targets and permit analytic undeformation to '
  'actual literal tau. Counterexamples rule out unproved plain numerical projector integrality/divided-power reduction. Not a finite '
  'practical CRT bound, numerical Heisenberg reconstruction, or Gibbs/pinned limit.',
  ['verify_neumann_symbolic_prime_frobenius.py'],
  ['PrimeOrbitGibbsTransportFinite'],
  ['audit-symbolic-prime-orbit-frobenius-alt.md'],
  []),
 ('1773',
  'circular-gibbs-microscopic-transport-stability.md',
  'circular-gibbs-microscopic-transport-stability.md',
  'Deterministic full circular Gibbs heat-bath residual stability for every fixed positive Dyson beta',
  ['1571', '1555', '1584', '1770'],
  'General deterministic N-label circular arrays with arbitrary multiplicities, fixed Dyson beta>0: common-origin mean unfolded circular '
  'W1 transport W→0 transfers full count-preserving exterior Gibbs Laplace residual; for compact absolutely continuous test quantitative '
  'bound O_{A,beta}(W^(1/3))+2||phi′||_1 W without spacing or count/moment assumptions. This extends arbitrary positive beta, not improved '
  'beta=2 (TRACE-1571 W^(1/2) is stronger there). Full calibrated one-step moment error o(N^-4) or finite-feature error o(N^-8) suffices '
  'for weak/residual transfer conditionally on a solved comparator; no native W→0 or residual vanishing established.',
  ['verify_neumann_circular_gibbs_transport.py'],
  ['PrimeOrbitGibbsTransportFinite'],
  ['audit-circular-gibbs-transport-dense.md', 'audit-final-inverse-winding-exterior.md'],
  []),
 ('1774',
  'arbitrary-calendar-convex-tube-winding.md',
  'native-arbitrary-calendar-convex-tube-winding.md',
  'Actual fixed-coupling signed real-calendar convex tube and disjoint-block winding library deletion',
  ['1254', '1613', '1701', '1702', '1703', '1763'],
  'Literal tau=10^-80, N=41^n, canonical m, arbitrary real torus templates. Nonempty witness gives exact two-ended real polygon; '
  'polynomial Fourier Wiener complexity by convex arrangement disjointification. Once-counted signed same-calendar union with arbitrary '
  'multiplier and full observed characteristic obeys explicit K^3 polynomial times exp(-cH/log²N) bound, and positive squared Fourier mass '
  'deletion allows unrelated calendars. Across disjoint ordinary H-edge blocks with H=o(m), H>=C_D log³ N and log(2N)+log(2L_max)<=sigma_D '
  'H/log²N, true signed union, old-blank intersection and difference O_D(N^-D) using adaptive exact cutoff and dominant budget rather than '
  'overlapping contractions. Includes arbitrary high-conductor words, with permitted sliding-library enlargement only; entropy covers '
  'vanishing fraction, no uncontrolled signed subset or actual pin law.',
  ['verify_neumann_arbitrary_calendar_tubes.py', 'verify_neumann_arbitrary_word_winding.py'],
  ['ArbitraryCalendarTubeArithmetic', 'ArbitraryWordOptimalWindingFinite'],
  ['audit-final-inverse-winding-exterior.md'],
  []),
 ('1775',
  'unshadowed-odd-winding-operator-obstruction.md',
  'native-unshadowed-odd-winding-operator-obstruction.md',
  'Actual anchored odd Fourier operator obstruction after rational, arbitrary-word and old-blank coherent deletion',
  ['1254', '1613', '1701', '1702', '1703', '1763', '1774'],
  'Actual anchored unitary-valued characteristic function and exact Fourier operators L_a whose ordinary traces equal true scalar winding '
  'coefficients, exact half-character odd-sector identity and parity-memory unitary blocks. Uniform signed rational-shadow and new '
  'arbitrary-word/old-blank/intersection operator deletions use unwrapped terminal endpoint, fixed seam guard and controlled block '
  'projections. On at least one of every two consecutive canonical clocks residual odd complement has op and normalized Schatten2 norms '
  '>=c, ordinary Schatten1>=cN²; original scalar trace can cancel and no scalar lower bound follows. Exact finite phase parity, not '
  'generic operator comparator or failure of BGS.',
  ['verify_neumann_unshadowed_odd_winding.py', 'verify_neumann_arbitrary_word_winding.py'],
  ['UnshadowedOddWindingFinite', 'ArbitraryWordOptimalWindingFinite'],
  ['audit-unshadowed-odd-winding-dense.md', 'audit-final-inverse-winding-exterior.md'],
  []),
 ('1776',
  'optimal-deleted-winding-large-sieve-obstruction.md',
  'optimal-deleted-winding-large-sieve-obstruction.md',
  'Optimal finite deleted Fourier comparator and common-native spectral-field power obstruction (both nonnative)',
  ['504', '1005', '1089', '1347', '1474', '1701', '1702', '1743', '1745', '1765', '1774', '1775'],
  'NONNATIVE arrays on true winding group: for any specified inversion/time-invariant deleted library B with N²|B|/Delta→0, exact zeros on '
  'all nonzero B and its subsets, identical complete Fourier magnitudes under half-shift, exact deck means and optional mixed Weyl '
  'marginals, asymptotically Cauchy-optimal l2 residual, but pin values N² and 0. No time-consistent native word or Haar law. Separate '
  'NONNATIVE one-step spectral powers xi U^k of actual native map preserve exact determinant, eigenspaces, full common splitting field, '
  'secular S_N, and relative independence only to unchanged alternate families, with op O(log N/N), unnormalized short-prefix o(1), '
  'targeted finite rare-powers arbitrary proximity in high comparator; one canonical energy tends 8/3, other diverges >=c log N. No '
  'bounded required exponent, exact nontrivial rare equality, prescribed native one-step factorization, or literal pin conclusion.',
  ['verify_neumann_arbitrary_word_winding.py', 'verify_neumann_spectral_power_comparator.py'],
  ['ArbitraryWordOptimalWindingFinite', 'SpectralPowerComparatorFinite'],
  ['audit-final-inverse-winding-exterior.md'],
  []),
 ('1777',
  'native-three-moment-linear-inverse.md',
  'native-three-moment-linear-inverse.md',
  'Exact three-moment native parity orbit inverse and linear full-adjoint affine matching',
  ['522', '826', '1609', '1740', '1770'],
  'Exact three complete one-step moments recover centered same-support algebraic scores modulo H at any common nonzero algebraic beta=N '
  'tau, including vanishing parity blocks, via LW analytic identity and ideal parity invariants degrees 1-3. Uniform linear quantitative '
  'score inverse at small fixed physical tau requires all three reference nontrivial parity amplitudes >=kappa and bounded support mass M; '
  'explicit 21 C_inv M² e_*<=1/2 absorbs exact probe remainder without assuming H-equivariance or small N tau. dist_2<=2 C_inv |tau|^-3 '
  'eps. Calibrated score/finite-response error gives canonical root/add o(N^-5/2)/o(N^-3), W1 transfer o(N^-2). Actual four-point affine '
  'selectors and mixed complete operator slot recover full adjoint norm <=C_adj eps from the same three full moments, with '
  'C_adj=2+2sqrt2/(kappa|tau|)+16 C_inv/(kappa|tau|³); calibrated full-adjoint root/add o(N^-3/2)/o(N^-2) and W1 transfer o(N^-1). These '
  'require actual one-step data, not inferred from Heisenberg conditional estimates. No pinned spectral limit.',
  ['verify_neumann_three_moment_linear.py', 'verify_neumann_three_moment_linear_independent.py'],
  ['ThreeMomentLinearInverseArithmetic'],
  ['audit-native-three-moment-linear-inverse.md', 'audit-linear-inverse-refinements-exterior.md'],
  ['EXT-POPESCU-2023'])]
COMPANIONS = [('1770',
  'native-fixed-physical-coupling-calibrated-inverse.md',
  'native-fixed-physical-coupling-calibrated-inverse.md',
  'Uniform bounded-support physical-time metric and sharp full-adjoint precision; no duplicate row.'),
 ('1770',
  'native-finite-feature-calibrated-inverse.md',
  'native-finite-feature-calibrated-inverse.md',
  'Explicit dimension-independent moment contractions; weaker precision than full-adjoint data.'),
 ('1774',
  'arbitrary-word-block-signed-union.md',
  'native-arbitrary-word-block-signed-union.md',
  'Exact disjoint ordinary block libraries and two-family inclusion-exclusion; same signed deletion package.'),
 ('1775',
  'anchored-arbitrary-word-and-blank-operator-extension.md',
  'native-anchored-arbitrary-word-and-blank-operator-extension.md',
  'Unwrapped endpoint seam guard and operator signed deletion after both families.'),
 ('1776',
  'native-spectral-power-comparator.md',
  'native-spectral-power-comparator.md',
  'Independent nonnative spectral-power comparator; actual spectral field retained, prescribed chronology not retained.'),
 ('1770',
  'native-separated-one-step-linear-inverse.md',
  'native-separated-one-step-linear-inverse.md',
  'Dimension-free linear conditioning for separated four atoms; only two parity blocks required.'),
 ('1777',
  'native-three-moment-full-adjoint-inverse.md',
  'native-three-moment-full-adjoint-inverse.md',
  'Actual low-probe affine selector retaining complete remaining operator slot; stronger full-adjoint precision.')]
VERIFIERS = [('audit-one-step-calibrated-inverse-replay.py', 'verify_neumann_one_step_inverse.py'),
 ('native-fixed-physical-coupling-inverse-replay.py', 'verify_neumann_fixed_physical_inverse.py'),
 ('audit-prime-clock-dense-replay.py', 'verify_neumann_prime_clock_projective.py'),
 ('symbolic-prime-orbit-frobenius-replay.py', 'verify_neumann_symbolic_prime_frobenius.py'),
 ('audit-circular-gibbs-transport-dense-replay.py', 'verify_neumann_circular_gibbs_transport.py'),
 ('arbitrary-calendar-convex-tube-replay.py', 'verify_neumann_arbitrary_calendar_tubes.py'),
 ('arbitrary-word-optimal-winding-replay.py', 'verify_neumann_arbitrary_word_winding.py'),
 ('unshadowed-odd-winding-operator-replay.py', 'verify_neumann_unshadowed_odd_winding.py'),
 ('spectral-power-comparator-replay.py', 'verify_neumann_spectral_power_comparator.py'),
 ('native-separated-one-step-linear-replay.py', 'verify_neumann_separated_one_step_linear.py'),
 ('native-three-moment-linear-replay.py', 'verify_neumann_three_moment_linear.py'),
 ('audit-native-three-moment-linear-replay.py', 'verify_neumann_three_moment_linear_independent.py')]
AUDITS = ['audit-circular-gibbs-transport-dense.md',
 'audit-final-inverse-winding-exterior.md',
 'audit-linear-inverse-refinements-exterior.md',
 'audit-native-fixed-physical-calibrated-inverse-alt.md',
 'audit-native-one-step-calibrated-inverse-alt.md',
 'audit-native-three-moment-linear-inverse.md',
 'audit-one-step-calibrated-inverse.md',
 'audit-prime-clock-projective-dense.md',
 'audit-symbolic-prime-orbit-frobenius-alt.md',
 'audit-unshadowed-odd-winding-dense.md']
LEAN = ['ArbitraryCalendarTubeArithmetic',
 'ArbitraryWordOptimalWindingFinite',
 'NativeFixedPhysicalCouplingInverseFinite',
 'NativeSeparatedOneStepLinearFinite',
 'PrimeOrbitGibbsTransportFinite',
 'SpectralPowerComparatorFinite',
 'ThreeMomentLinearInverseArithmetic',
 'UnshadowedOddWindingFinite']

GUARD = "if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n\n"

def dep(v):
 return v if v.startswith('BGS-') else 'BGS-TRACE-'+v

def digest_bytes(b):
 return hashlib.sha256(b).hexdigest()

def dump(x):
 return json.dumps(x,ensure_ascii=False,indent=2)+'\n'

def canonical_guard(text):
 """Normalize exactly one fail-closed guard before any ordinary imports."""
 tree=ast.parse(text)
 lines=text.splitlines(keepends=True)
 guards=[n for n in tree.body if isinstance(n,ast.If) and ast.unparse(n.test)=='not __debug__']
 for n in reversed(guards):
  if n.orelse or not all(isinstance(z,ast.Raise) for z in n.body):
   raise RuntimeError('Unrecognized pre-existing assertion guard; review manually')
  del lines[n.lineno-1:n.end_lineno]
 text=''.join(lines)
 tree=ast.parse(text)
 if not ast.get_docstring(tree):
  # Preserve an existing shebang / coding declaration at the top.
  lines=text.splitlines(keepends=True)
  cut=0
  while cut<min(2,len(lines)) and (lines[cut].startswith('#!') or 'coding:' in lines[cut]):
   cut+=1
  lines.insert(cut,'"""Finite exact or numerical scoped verification, not the analytic theorem."""\n')
  text=''.join(lines);tree=ast.parse(text)
 assert ast.get_docstring(tree)
 cut=tree.body[0].end_lineno
 for n in tree.body[1:]:
  if isinstance(n,ast.ImportFrom) and n.module=='__future__':cut=n.end_lineno
  else:break
 lines=text.splitlines(keepends=True)
 out=''.join(lines[:cut])+GUARD+''.join(lines[cut:])
 ast.parse(out)
 return out.rstrip()+'\n'

def header(text,cid,comp=None):
 lines=text.splitlines(keepends=True)
 assert lines and lines[0].startswith('# ')
 label=('**Registry:** BGS-TRACE-'+cid+'. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.' if not comp else
        '**Companion to BGS-TRACE-'+cid+'.** '+comp)
 return lines[0]+'\n'+label+'\n'+''.join(lines[1:]).rstrip()+'\n'

def latex(text,key,pandoc):
 raw=subprocess.check_output([pandoc,'-f','markdown+tex_math_single_backslash','-t','latex','--wrap=none'],input=text,text=True)
 # Namespace all internal generated headings/anchors, not external URLs.
 anchors=set(re.findall(r'\\(?:label|hypertarget)\{([^}]+)\}',raw))
 pref='bgs-'+key+'-'
 raw=re.sub(r'\\(label|hypertarget|hyperlink|ref|eqref|autoref)\{([^}]+)\}',lambda m:'\\'+m.group(1)+'{'+(pref+m.group(2) if m.group(2) in anchors else m.group(2))+'}',raw)
 mapping={'≤':r'\ensuremath{\le}','≥':r'\ensuremath{\ge}','→':r'\ensuremath{\to}','∞':r'\ensuremath{\infty}','−':r'\ensuremath{-}','β':r'\ensuremath{\beta}','τ':r'\ensuremath{\tau}','⊗':r'\ensuremath{\otimes}','≪':r'\ensuremath{\ll}','≈':r'\ensuremath{\approx}','∼':r'\ensuremath{\sim}','∑':r'\ensuremath{\sum}','∈':r'\ensuremath{\in}','≠':r'\ensuremath{\ne}','σ':r'\ensuremath{\sigma}','λ':r'\ensuremath{\lambda}','ρ':r'\ensuremath{\rho}','∎':r'\ensuremath{\square}','±':r'\ensuremath{\pm}','×':r'\ensuremath{\times}','η':r'\ensuremath{\eta}','μ':r'\ensuremath{\mu}','π':r'\ensuremath{\pi}','φ':r'\ensuremath{\phi}','ζ':r'\ensuremath{\zeta}','ω':r'\ensuremath{\omega}','ε':r'\ensuremath{\varepsilon}','₂':r'\ensuremath{{}_2}','²':r'\ensuremath{{}^2}','κ':r'\ensuremath{\kappa}','ℓ':r'\ensuremath{\ell}','δ':r'\ensuremath{\delta}','θ':r'\ensuremath{\theta}','α':r'\ensuremath{\alpha}','≳':r'\ensuremath{\gtrsim}','≲':r'\ensuremath{\lesssim}'}
 mapping.update({'χ':r'\ensuremath{\chi}','Δ':r'\ensuremath{\Delta}','Λ':r'\ensuremath{\Lambda}','Σ':r'\ensuremath{\sum}','Γ':r'\ensuremath{\Gamma}','ν':r'\ensuremath{\nu}','ψ':r'\ensuremath{\psi}','·':r'\ensuremath{\cdot}','′':r'\ensuremath{\prime}','₀':r'\ensuremath{{}_0}','₁':r'\ensuremath{{}_1}','₃':r'\ensuremath{{}_3}','₄':r'\ensuremath{{}_4}','¹':r'\ensuremath{{}^1}','³':r'\ensuremath{{}^3}','∤':r'\ensuremath{\nmid}','≡':r'\ensuremath{\equiv}','⋯':r'\ensuremath{\cdots}','∏':r'\ensuremath{\prod}','⊂':r'\ensuremath{\subset}','∩':r'\ensuremath{\cap}','∪':r'\ensuremath{\cup}','∉':r'\ensuremath{\notin}','√':r'\ensuremath{\surd}'})
 # Render code-display notation with readable ASCII, not raw TeX control
 # sequences inside a verbatim environment. Preserve mathematical text/macros.
 ascii_symbols=dict(zip('≤≥→∞−βτ⊗≪≈∼∑∈≠σλρ∎±×ημπφζωε₂²κℓδθα≳≲χΔΛΣΓνψ·′₀₁₃₄¹³∤≡⋯∏⊂∩∪∉√','<= >= -> infinity - beta tau tensor << approx ~ sum in != sigma lambda rho QED +/- x eta mu pi phi zeta omega eps _2 ^2 kappa ell delta theta alpha >=~ <=~ chi Delta Lambda sum Gamma nu psi * prime _0 _1 _3 _4 ^1 ^3 does-not-divide equiv ... prod subset intersect union not-in sqrt'.split()))
 def convert_segment(seg):
  if seg.startswith(r'\begin{verbatim}'):
   for u,t in ascii_symbols.items():seg=seg.replace(u,t)
   return seg
  # The only combining macron in the reviewed proof is the residue of u.
  seg=seg.replace('ū',r'\ensuremath{\bar u}')
  for u,t in mapping.items():seg=seg.replace(u,t)
  return seg
 raw=''.join(convert_segment(seg) for seg in re.split(r'(\\begin\{verbatim\}.*?\\end\{verbatim\})',raw,flags=re.S))
 # Exact reviewed prose math-delimiter repairs in native proof renderings.
 raw=raw.replace('t\\_0=N and t\\_\\{-m\\}=\\bar t\\_m','\\(t_0=N\\) and \\(t_{-m}=\\bar t_m\\)')
 raw=raw.replace('2(\\bar u\\_j\\ensuremath{-}\\bar u\\_l)=0','\\(2(\\bar u_j-\\bar u_l)=0\\)')
 raw=raw.replace('a fixed r\\_\\tau with','a fixed \\(r_\\tau\\) with')
 raw=raw.replace('matrices A\\_t(x), V\\_x\\^{}\\{\\pm1\\}, M\\_N\\^{}\\{\\pm1\\}','matrices \\(A_t(x), V_x^{\\pm1}, M_N^{\\pm1}\\)')
 raw=raw.replace('\\texttt{half-character-deck-rigidity.md}','\\nolinkurl{half-character-deck-rigidity.md}')
 raw=raw.replace('\\texttt{unshadowed-odd-winding-operator-obstruction.md}','\\nolinkurl{unshadowed-odd-winding-operator-obstruction.md}')
 raw=raw.replace('\\texttt{arbitrary-word-block-signed-union.md}','\\nolinkurl{arbitrary-word-block-signed-union.md}')
 def move_inner_tag(m):
  content=m.group(2);tags=re.findall(r'\\tag\{[^}]+\}',content)
  if not tags:return m.group(0)
  assert len(tags)==1
  return '\\begin{'+m.group(1)+'}'+content.replace(tags[0],'').rstrip()+'\n \\end{'+m.group(1)+'}'+tags[0]
 raw=re.sub(r'\\begin\{(split|aligned|alignedat|gathered|array)\}(.*?)\\end\{\1\}',move_inner_tag,raw,flags=re.S)
 raw=raw.replace('\\textbar D\\_m\\textbar=\\ensuremath{\\lambda}\\textsuperscript{m+\\ensuremath{\\lambda}}\\{-m\\}\\ensuremath{-}2','\\(|D_m|=\\lambda^m+\\lambda^{-m}-2\\)')
 raw=raw.replace('R\\_0=D\\_m\\B','\\(R_0=D_m\\setminus B\\)')
 raw=raw.replace('Cm(\\ensuremath{\\lambda}\\textsuperscript{\\{-B\\_0\\}+\\ensuremath{\\Delta}}-1/2)','\\(Cm(\\lambda^{-B_0}+\\Delta^{-1/2})\\)')
 raw=raw.replace('{[}2\\textsuperscript{j,2}\\{j+1\\})','\\([2^j,2^{j+1})\\)')
 raw=raw.replace('Cm \\ensuremath{\\sum}\\_j Q\\_j\\ensuremath{{}^3}(\\ensuremath{\\lambda}\\textsuperscript{\\{-H\\_j\\}+\\ensuremath{\\Delta}}-1/2)','\\(Cm\\sum_j Q_j^3(\\lambda^{-H_j}+\\Delta^{-1/2})\\)')
 raw=raw.replace('poly(m) exp(O(m/log\\ensuremath{{}^2}N))\\ensuremath{\\Delta}\\textsuperscript{-1/2=o(N}-D)','\\(\\operatorname{poly}(m)\\exp(O(m/\\log^2 N))\\Delta^{-1/2}=o(N^{-D})\\)')
 raw=raw.replace('(8R\\_qr)\\textsuperscript{8\\ensuremath{\\cdot}8}(-B\\_0length/3)','\\((8R_{qr})^8\\,8^{-B_0\\mathrm{length}/3}\\)')
 raw=raw.replace('Then U(B\\_0\\ensuremath{\\cup}S)','Then \\(U\\setminus(B_0\\cup S)\\)')
 raw=raw.replace('\\textbar D\\_m\\B\\textbar','\\(|D_m\\setminus B|\\)')
 raw=raw.replace('U\\B\\_0','\\(U\\setminus B_0\\)')
 raw=raw.replace('S\\B\\_0','\\(S\\setminus B_0\\)')
 raw=raw.replace('(N\\ensuremath{-}1)(\\ensuremath{\\lambda}\\textsuperscript{-j+\\ensuremath{\\lambda}}-(m\\ensuremath{-}j))/(1\\ensuremath{-}\\ensuremath{\\lambda}\\^{}-m)','\\((N-1)(\\lambda^{-j}+\\lambda^{-(m-j)})/(1-\\lambda^{-m})\\)')
 raw=raw.replace("(8R')\\textsuperscript{8\\ensuremath{\\cdot}8}(-B\\_0length/3)","\\((8R')^8\\,8^{-B_0\\mathrm{length}/3}\\)")
 raw=raw.replace('\\textbar\\textbar H\\_y\\ensuremath{-}Q\\textbar\\textbar\\ensuremath{\\le}\\textbar\\textbar H\\_y\\textsuperscript{(m+1)\\ensuremath{-}Q}(m+1)\\textbar\\textbar+\\textbar\\textbar H\\_y\\textsuperscript{m\\ensuremath{-}Q}m\\textbar\\textbar{}','\\(\\|H_y-Q\\|\\le\\|H_y^{m+1}-Q^{m+1}\\|+\\|H_y^m-Q^m\\|\\)')
 raw=raw.replace('\\boxed{\n \\left|\\sum_{a\\in\\Gamma\\setminus\\{0\\}}\n          B(a)A_\\beta(k,a)\\chi_0(a)\\right|\n \\le C\\|B\\|_{\\mathcal A}N^2\n       [K(H+1)+1]^3 (m+H+1)^{12}\n       \\big(e^{-cH/(\\log N)^2}+m e^{-c_\\tau N}\\big).}','\\boxed{\\begin{gathered}\n \\left|\\sum_{a\\in\\Gamma\\setminus\\{0\\}}\n          B(a)A_\\beta(k,a)\\chi_0(a)\\right|\n \\le C\\|B\\|_{\\mathcal A}N^2\n       [K(H+1)+1]^3 (m+H+1)^{12}\\\\\n       \\qquad\\cdot\\big(e^{-cH/(\\log N)^2}+m e^{-c_\\tau N}\\big).\n\\end{gathered}}')
 raw=raw.replace('V_+^T=U^T,\\quad\n \\|V_+-U\\|_{\\rm op}=O(L/N),\\quad\n \\max_{1\\le m\\le H_N}|q_m(V_+)-q_m(U)|=O(H_N^2L^2/N^2),\\quad\n {\\cal V}_N(V_+)\\ge cL .\n\\tag{4}','\\begin{gathered}\n V_+^T=U^T,\\quad \\|V_+-U\\|_{\\rm op}=O(L/N),\\\\\n \\max_{1\\le m\\le H_N}|q_m(V_+)-q_m(U)|=O(H_N^2L^2/N^2),\\quad\n {\\cal V}_N(V_+)\\ge cL .\n\\end{gathered}\n\\tag{4}')
 return '\n\\begingroup\n\\setlength{\\emergencystretch}{6em}\n'+raw.rstrip()+'\n\\endgroup\n'

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--root',type=Path)
 ap.add_argument('--draft-dir',type=Path,default=Path(__file__).parent)
 ap.add_argument('--pandoc',default='pandoc')
 ap.add_argument('--apply',action='store_true',help='write only the specified local working tree')
 ap.add_argument('--no-render',action='store_true',help='skip renderers explicitly; not recommended')
 a=ap.parse_args();w=a.draft_dir.resolve()
 for f,h in PRIMARY_SHAS.items():
  if digest_bytes((w/f).read_bytes())!=h:raise RuntimeError('Reviewed source hash changed: '+f)
 for f,new in VERIFIERS:
  assert (w/f).is_file()
 for f in LEAN:assert (w/(f+'.lean')).is_file()
 for f in AUDITS:assert (w/f).is_file()
 if not a.apply:
  print('REVIEWED DRAFT PLAN ONLY, no repository writes')
  for s in SPEC:print('TRACE-'+s[0],s[3])
  print('All proof and audit input hashes match; verifier and Lean inputs exist.')
  return
 if a.root is None:raise RuntimeError('--apply requires an explicit --root')
 root=a.root.resolve();os.chdir(root)
 if not Path('record/claims.json').is_file():raise RuntimeError('Not a BGS worktree')
 first=subprocess.check_output([a.pandoc,'--version'],text=True).splitlines()[0]
 if first.split()[:2]!=['pandoc','3.12.1']:raise RuntimeError('Use pinned pandoc 3.12.1, found '+first)
 def load(p):return json.loads(Path(p).read_text())
 r=load('record/claims.json');by={x['id']:x for x in r['claims']}
 assert len(by)==len(r['claims'])
 required={f'BGS-TRACE-{k}' for k in range(1760,1766)}
 if not required<=by.keys():raise RuntimeError('Expected TRACE1760–1765 base absent')
 if any('BGS-TRACE-'+s[0] in by for s in SPEC):raise RuntimeError('Integration already present; no overwrite')
 allids=set(by)|{'BGS-TRACE-'+s[0] for s in SPEC}
 for s in SPEC:
  missing=set(map(dep,s[4]))-allids
  if missing:raise RuntimeError(f'Missing dependency for {s[0]}: {missing}')
 # Construct all edits in memory; no repository write before source, dependency and
 # bibliographic checks complete.
 writes={}; newpaths=set(); rows=[]; append_tex=[]
 def addnew(path,text):
  path=str(path)
  if Path(path).exists():raise RuntimeError('Refusing to overwrite new artifact '+path)
  if path in writes:raise RuntimeError('Duplicate staged output '+path)
  writes[path]=text;newpaths.add(path)
 def edit(path,text):writes[str(path)]=text
 ct=[]
 for cid,f,filename,title,deps,bound,vs,ls,auds,extern in SPEC:
  raw=(w/f).read_text()
  text=header(raw,cid)
  p=M/filename;addnew(p,text);ct.append(str(p));append_tex.append((cid,text))
  rows.append(dict(id='BGS-TRACE-'+cid,title=title,ledger_status='PROVED SCOPED ANALYTIC RESULT',source=str(p),
    dependencies=list(map(dep,deps)),dependency_scope='Independent mathematical review of exact scoped inverse, transport, or winding proof. Finite replays and Lean verify only listed constituent finite identities. Actual-native, general deterministic, and NONNATIVE comparators are distinguished; no literal BGS conclusion.',
    evidence=[str(E/'README.md')]+[str(E/f) for f in auds],verifiers=['computations/verification/'+v for v in vs],
    boundary=bound,state='proved',external_dependencies=extern,formalization=['formalization/Bgs/'+v+'.lean' for v in ls],manuscript=[TEX]))
 for cid,f,filename,comp in COMPANIONS:
  raw=(w/f).read_text()
  text=header(raw,cid,comp)
  p=M/filename;addnew(p,text);ct.append(str(p));append_tex.append((cid+'-companion-'+filename.removesuffix('.md'),text))
 for f in AUDITS:addnew(E/f,(w/f).read_text())
 for f,new in VERIFIERS:addnew(Path('computations/verification')/new,canonical_guard((w/f).read_text()))
 for f in LEAN:addnew(Path('formalization/Bgs')/(f+'.lean'),(w/(f+'.lean')).read_text().rstrip()+'\n')
 p='formalization/Bgs.lean';s=Path(p).read_text()
 if any('import Bgs.'+x in s for x in LEAN):raise RuntimeError('Duplicate Lean root import')
 edit(p,s.rstrip()+'\n\n'+''.join('import Bgs.'+x+'\n' for x in LEAN))
 evtext=['# Independent actual one-step/prime-clock inverse and coherent winding results, 27 December 2026','',
 'Scoped independent analytic receipts are preserved here, including explicit actual/non-native distinction, exact inequalities and falsification attempts. Finite shared Lean and replay checks precede this integration; exact target-head repository CI, full Lean build and canonical manuscript publication are separate mandatory gates. No external refereeing or claim of literal BGS resolution.','',
 '## Registered proof packages']
 for x in rows:evtext.append(f'- [{x["title"]}](../../../{x["source"]}) — {x["boundary"]}')
 evtext+=['','## Companion full proofs (no duplicate claim)']+[f'- [{x}](../../../{M/x})' for _,_,x,_ in COMPANIONS]
 evtext+=['','## Audited original immutable input hashes']+[f'- {name}: SHA-256 {sha}' for name,sha in PRIMARY_SHAS.items()]
 evtext+=['','## Replay commands (from the integrated repository root)']+[f'- OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python computations/verification/{v}' for _,v in VERIFIERS]
 evtext+=['','Finite kernels: cd formalization && lake build (mandatory final build, not a fully formalized analytic proof). No inference of actual pinned Sine2 or canonical 8/3.']
 addnew(E/'README.md','\n'.join(evtext)+'\n')
 # Full proof text, including corroborating companions, appended once to the
 # hand-edited canonical TeX source. Never regenerate earlier TeX chapters.
 s=Path(TEX).read_text()
 for key,text in append_tex:s+=latex(text,key,a.pandoc)
 edit(TEX,s)
 # Preserve all claim records and historic amendments, append only reviewed rows.
 r['updated']=D;r['claims'].extend(rows);edit('record/claims.json',dump(r))
 epoch=load('record/claim_integration_epochs.json')
 for x in rows:
  h=digest_bytes(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
  epoch['after_wave3'].append(dict(id=x['id'],state=x['state'],source=x['source'],
   disposition=f'{D}: explicitly reviewed follow-on claim; registry ledger status: {x["ledger_status"]}. Exact scope/boundary: {x["boundary"]} Dependency scope: {x["dependency_scope"]} Active claim row SHA-256 at admission: {h}. Mandatory exact-head checks remain separate.',
   review=str(E/'README.md')))
 edit('record/claim_integration_epochs.json',dump(epoch))
 inv=load('record/claim_verification_inventory.json')
 raw=writes['record/claims.json'].encode()
 inv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
 inv['last_reconciled']=D
 for x in rows:
  y={k:x[k] for k in ['id','title','state','ledger_status','boundary','evidence','verifiers','formalization']}
  y.update(receipt_counts={k:len(x[k]) for k in ['evidence','verifiers','formalization']},
   methods=['analytic_proof','exact_identity','independent_review','lean_formalization','finite_control','float_numerics'],
   unevidenced=False,spof='unformalized_analytic_chain',
   other_weaknesses=['scoped_not_full_bgs','partial_lean_finite_steps_only'],
   risk_reassessment='SCOPED_DECEMBER_REVIEW')
  inv['claims'].append(y)
 edit('record/claim_verification_inventory.json',dump(inv))
 topics=load('record/mathematics_topics.json');topics['updated']=D
 if set(ct)&set(topics['topics']['fixed-map']):raise RuntimeError('Duplicate topical source')
 topics['topics']['fixed-map'].extend(ct);edit('record/mathematics_topics.json',dump(topics))
 p='record/claim_ledger.md';s=Path(p).read_text()
 assert s.startswith('# Claim ledger\n')
 addition='\n## 27 December 2026 — exact calibrated inverse and coherent signed winding scope\n\n'+''.join(f'- **{x["id"]} (proved within the stated scope):** [{x["title"]}](../{x["source"]}). {x["boundary"]}\n' for x in rows)+f'\n[Independent reviews and exact finite kernels](../{E}/README.md). BGS-TRACE-005 and BGS-BGS-001 remain OPEN.\n'
 edit(p,s.replace('# Claim ledger\n','# Claim ledger\n'+addition,1))
 snippets={
  'RESEARCH.md':'**Exact native inverse and signed winding deletion:** TRACE-1770–1777 establish calibrated fixed-support one-step identification and metric precision, exact rare prime-orbit projective and symbolic extraction, beta-general circular Gibbs transport, arbitrary-calendar/disjoint-block signed deletion, an actual odd operator obstruction, and nonnative exact Fourier/spectral-field comparators. No pinned scalar limit follows.',
  'mathematics/results.md':', '.join(f'[TRACE-{x["id"].split("-")[-1]}](fixed-map/{Path(x["source"]).name})' for x in rows)+' document positive exact native inverses at one-step and rare prime clocks, full circular residual transport for fixed beta>0, real-calendar word deletion, a genuine surviving odd winding operator, and optimal finite nonnative comparators. Each claim retains its input precision and scope.',
  'mathematics/open_questions.md':'**Pinned inverse and coherent residual boundary:** The exact calibrated one-step, prime-atom and symbolic marked inputs of TRACE-1770–1772 have not been obtained from current weak-kick Heisenberg moment error; TRACE-1773 transfers but does not evaluate Gibbs residual; TRACE-1774–1776 eliminate controlled coherent libraries while whole odd operator decay is impossible and deleted Fourier/spectral-field information alone cannot imply the scalar pin limit.',
  'formalization/README.md':', '.join(f'[{x}](Bgs/{x}.lean)' for x in LEAN)+' provide constituent finite Newton/physical-time arithmetic, prime orbit/Walsh count, transport sweep, narrow-word arrangement/seam, parity Fourier and spectral power exponent identities. They are partial finite kernels, not full formalizations of native inverse, analytic compression, Galois theory, or BGS.'}
 for p,snip in snippets.items():
  s=Path(p).read_text();n=s.find('\n');edit(p,s[:n+1]+'\n'+snip+'\n\n'+s[n+1:])

 # No new external source identity, edition, theorem, or changed historical
 # contract. Existing Popescu LW Theorem 3.2 and Corollary 3.2, and Zagier
 # qualitative PNT (p.705) are used directly with the narrowly scoped
 # independent application review. Existing mapping fields and exemptions
 # untouched; follow the already reviewed graph-only admission convention.
 ex=load('literature/external_dependencies.json')
 pointer=load('literature/metadata_audit.json');prior=pointer['cache'];cache=load(prior)
 records={z['id']:z for z in cache['records']};active={z['id']:z for z in ex['dependencies']}
 assert set(records)==set(active)
 fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses')
 for k in active:
  for field in fields:assert active[k].get(field)==records[k]['accepted_registry_fields'].get(field),(k,field)
 populations={
  'EXT-POPESCU-2023':{'BGS-TRACE-1770','BGS-TRACE-1771','BGS-TRACE-1777'},
  'EXT-ZAGIER-1997':{'BGS-TRACE-1771'},
 }
 assert 'Theorem 3.2' in active['EXT-POPESCU-2023']['locator'] and 'Corollary 3.2' in active['EXT-POPESCU-2023']['locator']
 assert 'Prime Number Theorem on p.705' in active['EXT-ZAGIER-1997']['locator']
 scopes={
  'EXT-POPESCU-2023':'Already pinned v2 Theorem 3.2/Corollary 3.2: native one-step exact exponentiation injectivity (pi transcendence from nonzero algebraic exponent), nonzero collected finite exponential-polynomial traces at every nonzero algebraic time from nonzero bare Egorov fixed-point count, and three-moment equality at algebraic time implies equality of exponential-polynomial functions, whence their first three ideal parity invariants. These are qualitative exact results only. Reviews: audit-one-step-calibrated-inverse.md, audit-prime-clock-projective-dense.md, audit-native-three-moment-linear-inverse.md.',
  'EXT-ZAGIER-1997':'Already pinned qualitative prime number theorem, p.705 and deduction p.707: the number of primes in [aN,AN] for fixed 0<a<A is asymptotic (A-a)N/log N, so logarithmically many distinct primes exist as N grows. No remainder, effective first level, prime-gap estimate, or per-N numerical precision. Review: audit-prime-clock-projective-dense.md.',
 }
 for k,description in scopes.items():
  field='application_review' if 'application_review' in records[k] else 'applicability_boundary'
  assert isinstance(records[k].get(field),str),(k,field)
  records[k][field]+=' 2026-12-27 scoped follow-on reviewed application: '+description
 allowed={x['id'] for x in rows};lines=['# Explicit reviewed graph/application impact, TRACE-1770--1777','',
  f'Prior immutable cache: {prior}. No new external identity or historical source contract edited. Exact direct applications:']+[f'- {k}: {v}' for k,v in scopes.items()]+['','## Exact scoped new claims']+[f'- {x["id"]}: {x["source"]}; prerequisites {", ".join(x["dependencies"])}. {x["boundary"]}' for x in rows]+['','## Exact graph impact']
 changed=0
 for rec in cache['records']:
  direct={c['id'] for c in r['claims'] if rec['id'] in c.get('external_dependencies',[])}
  closure=set(direct)
  while True:
   new={c['id'] for c in r['claims'] if closure.intersection(c.get('dependencies',[]))}-closure
   if not new:break
   closure.update(new)
  tr=closure-direct;od=set(rec['direct_claim_dependencies']);ot=set(rec['transitive_claim_dependencies'])
  expected_direct=populations.get(rec['id'],set())
  assert direct-od==expected_direct and not od-direct,(rec['id'],direct-od,od-direct)
  assert not ot-tr and tr-ot<=allowed,(rec['id'],tr-ot,ot-tr)
  if direct!=od or tr!=ot:
   changed+=1;lines.append(f'- {rec["id"]}: direct additions {", ".join(sorted(direct-od)) or "none"}; transitive additions {", ".join(sorted(tr-ot)) or "none"}; no removals.')
   rec['direct_claim_dependencies']=sorted(direct);rec['transitive_claim_dependencies']=sorted(tr)
 lines+=['',f'Exact changed attachment entries: {changed}. Prior cache and source observations preserved. No new epoch identity, source contract or blanket admission changed.']
 report=Path('record/audits/metadata_cache_refresh_20261227_trace1777/report.md')
 cacheout=Path('evidence/source_metadata/registry_metadata_20261227_trace1777.json')
 cache['previous_review']=cache.get('current_review');cache['current_review']=str(report);cache['checked_on']=D
 cache['scope']='Reviewed TRACE-1770--1777 graph/application update to already pinned Popescu and Zagier; no new identity, immutable source observations/contract retained.'
 cachetext=dump(cache);addnew(report,'\n'.join(lines)+'\n');addnew(cacheout,cachetext)
 digest=cacheout.with_suffix('.sha256');addnew(digest,digest_bytes(cachetext.encode())+'  '+cacheout.name+'\n')
 pointer.update(cache=str(cacheout),digest=str(digest),review=str(report));edit('literature/metadata_audit.json',dump(pointer))

 # Commit nothing. Local operator controls final application; check renderer
 # outputs and mandatory CI separately.
 for p,s in writes.items():
  q=Path(p);q.parent.mkdir(parents=True,exist_ok=True);q.write_text(s,encoding='utf-8')
 if not a.no_render:
  for script in ('render_bibliography.py','render_claim_registry.py','render_errata.py','render_research_views.py','render_status.py','render_results.py','render_manuscript_scope.py','render_appendix_a.py'):
   subprocess.run(['python3',str(Path('computations/maintenance')/script)],check=True)
 print(f'Integrated exactly {len(rows)} scoped rows, {len(writes)} directly edited files, {changed} metadata impact entries. No commit/push/merge.')
 print('Run registry, metadata --self-test, historic Wave2/Wave3/negative controls, finite replay, full Lean, strict manuscript build and independent exact CI.')

if __name__=='__main__':
 main()

from pathlib import Path
import hashlib,json
r=Path(__file__).parent
files=[p for p in (r/'raw').rglob('*') if p.is_file()]+sorted(r.glob('independent*.md'))
H=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
def asset(prefix):
    pp=[p for p in files if H(p).startswith(prefix)]
    assert len(pp)==1,(prefix,pp)
    return dict(path=str(pp[0].relative_to(r)),sha256=H(pp[0]))
def node(key,source,peer,depends,scope,extras=(),prior=()):
    return dict(key=key,source=asset(source),peer_reviews=[asset(x) for x in peer],dependencies=list(depends),prior_admission_dependencies=list(prior),scope=scope,companions=[asset(x) for x in extras])
nodes=[
node('literal-small-wiener','e237bacb',['23a263fe','173a63f9'],[],'Literal cyclic W6 first-entry multiplier, L1 O(N^-1), O(1) complete trace error; corrected-literal weighted J2 aggregate o1 via signed cross and diagonal. No suppression of native J2.',prior=['phase-chain:feedback-rigidity fdcc','single-ball-chain:7e21']),
node('terminal-small-wiener','372b4edc',['20b6d399'],[],'Actual localized cyclic ratio O(|v|), unweighted complete signed marked traces at proportional m and shrinking smooth symbols; no unsigned per-root bound.'),
node('terminal-single-exception','38142284',['be4173fa'],['terminal-small-wiener'],'Single exceptional Weyl step with external |k|<=C sqrt(N); finite frozen-N scalar Taylor and corrected all-subplanck fields; no large all-date labels.'),
node('terminal-operator-field','5e55c374',['be4173fa'],['terminal-single-exception'],'Full radial matrix field reconstruction, arbitrary guiding marked band, actual operator norm error O(1/N) at proportional m and angular-mean rank o(N) error. No spectral law.'),
node('true-planck-gaussian','c089dbcc',['6310dbe1'],['terminal-small-wiener','terminal-single-exception','terminal-operator-field'],'True stable/unstable Q; cubic self-wedge cancels exactly, three signed derivative correction orders; O(1/N) complete coherent amplitude, not signed cancellation.'),
node('two-root-gaussian-overlap','9f53eb51',['048ad4ad'],['true-planck-gaussian'],'Exact Gaussian cross overlap and ordinary diagonal; actual relative chirp O(N^-1/2), no signed distinct sum.'),
node('geometric-centered-diagonal','9c91098d',['7aa8fd86','163de3c4'],['true-planck-gaussian','two-root-gaussian-overlap','literal-small-wiener'],'Actual cyclic middle two-window periodic measure and all early/late, including proper repeats. Uncentered 1/N+(m-1)/N²+o(1/N); centered 1/N+o(1/N).'),
node('ordinary-negative-modes','e6254c3e',['e1d88f0c'],['true-planck-gaussian','terminal-operator-field','literal-small-wiener'],'Ordinary Gram I+o_op, >=M-1 negative modes M~N. §4 R00=|p_m|²-1+o1 applies literal W6 only; corrected TRACE1496 unmarked amplitude differs by O(1), so pointwise canonical error O(|p_m|+1), aggregate o1. Ordinary comparator not geometric canonical J2.'),
node('geometric-negative-mass','c23b0ddc',['cbcccebf'],['ordinary-negative-modes','geometric-centered-diagonal','literal-small-wiener','two-root-gaussian-overlap'],'Full Gaussian positive D_o cap, D_g<=mD_o, TrD_g=N+m+oN and negative mass >=N+oN; radical removal superpoly trace norm via TRACE1958. Corrected pointwise O(|p_m|+1), aggregate o1; no pointwise oN assumed.',extras=['5e1c3632']),
node('subplanck-halo','af2ee02a',['7a744dbc'],['terminal-single-exception','terminal-operator-field'],'Narrow finite halo locality prerequisite; no admission of unnecessary derivative variants.'),
node('planck-leading-screened-halo','0317a62a',['e8426c41'],['subplanck-halo','true-planck-gaussian'],'Narrow finite leading screened-field/halo locality prerequisite.'),
node('geometric-away-identity','e448a07e',['88a77cbb'],['geometric-negative-mass','planck-leading-screened-halo'],'Selected frames Dgeo operator O(logN), trace N integral(w)+oN, >=cN/logN negative directions. Excludes k0/J2 evaluation.'),
]
claims=json.loads((r.parent/'pr731_dependency_fix/record/claims.json').read_text())['claims']
registered={c['id']:c for c in claims}
ids=['BGS-TRACE-'+x for x in ['1493','1496','1517','1521','1523','1524','765','625','1227','1249','1910','1958','2137','113']]
assert all(x in registered for x in ids),[x for x in ids if x not in registered]
done=set()
for n in nodes:
    assert set(n['dependencies'])<=done
    done.add(n['key'])
o=dict(status='ID-free dependency map, NOT a canonical admission or reservation',basis='actual main 43f21c8c, exact #731 candidate e25dff60; dynamic registry recheck mandatory after predecessor merges',predecessor='phase chain + single-ball chain + induced staged sequence must be reconciled against actual main before any IDs',registered_dependency_presence={x:registered[x]['title'] for x in ids},nodes=nodes,raw_assets={str(p.relative_to(r)):H(p) for p in sorted(files)},gates_pending=['fresh independent numerical adversarial replays and Lean declarations for every scoped admission; raw logs only are not fresh canonical gate','external exact semantic contracts for any new use','canonical IDs, registry/ledger/manuscript/evidence and complete hosted exact check only against new actual predecessor','scope corrections for e625 and c23 required; no J2 or Sine claim'])
(r/'admission_dependency_map.json').write_text(json.dumps(o,indent=2)+'\n')
print(H(r/'admission_dependency_map.json'),len(nodes),len(files))

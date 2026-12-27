#!/usr/bin/env python3
"""Prior-credit amendment after exact frozen 1847 proof review; proof bytes unaltered."""
import json,hashlib,subprocess
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
O=Path('/workspace/shared/grothendieck-next3-pinned');R=O/'repo';H=lambda b:hashlib.sha256(b).hexdigest();g=lambda *a:subprocess.check_output(['git','-C',str(R),*a])
assert g('rev-parse','HEAD').decode().strip()=='570bd2dd2f66a08ad2573b6f8e791668c0693ad1'
P='evidence/research/grothendieck_static_palm_harmonic_prefix_20261227/'
# The receipt directory exists untracked, but there must be no tracked change.
assert g('diff','--quiet').strip()==b''
proof='mathematics/fixed-map/cauchy_schur_exact_radial_extremizers.md'
unchanged=(R/proof).read_bytes()
note=(' Ordinary integer-weight N-point lower floor and regular-clock equality already follow by integrating TRACE-007 and TRACE-1138; TRACE-1219 explicitly credits those antecedents. The added scope is the weighted q-atom version, self-contained finite Cauchy proof, exact zero-prefix upper extremizer/equality and simplicity/divisibility analysis, with native static transfer as in TRACE-1548.')
T='record/claims.json'; registry=json.loads((R/T).read_text()); x=next(r for r in registry['claims'] if r['id']=='BGS-TRACE-1847')
old=x['boundary'];new=old+note;assert note not in old
x['boundary']=new
rtext=json.dumps(registry,ensure_ascii=False,indent=2)+'\n';(R/T).write_text(rtext)
h=H(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
p=R/'record/claim_integration_epochs.json';e=json.loads(p.read_text());row=next(r for r in e['after_wave3'] if r['id']=='BGS-TRACE-1847');assert old in row['disposition']
import re
row['disposition']=re.sub(r'Active claim row SHA-256 at admission: [0-9a-f]{64}', 'Active claim row SHA-256 at admission: '+h,row['disposition'].replace(old,new))
p.write_text(json.dumps(e,ensure_ascii=False,indent=2)+'\n')
p=R/'record/claim_verification_inventory.json';iv=json.loads(p.read_text());row=next(r for r in iv['claims'] if r['id']=='BGS-TRACE-1847');assert row['boundary']==old;row['boundary']=new
b=rtext.encode();iv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();p.write_text(json.dumps(iv,ensure_ascii=False,indent=2)+'\n')
for f in ('record/claim_ledger.md',P+'README.md'):
    p=R/f;s=p.read_text();assert s.count(old)==1;p.write_text(s.replace(old,new))
p=R/'manuscript/unified_sections/fixed_map_frontier.tex';s=p.read_text()
a=(O/'preflight/1847.tex').read_text();assert s.count(a)==1
prior=r"""
\noindent\textbf{Prior project scope.}
For ordinary integer-weight \(N\)-point spectra, the unintegrated Abel lower floor and regular-clock equality are already proved in TRACE-007 (universal finite-dimensional Abel floor) and TRACE-1138 (exact Hardy/Blaschke deficit, equation (1)); TRACE-1219 explicitly credits both. Integrating their bound with \(ds/s\) gives the ordinary \(L_N(r)=-N\log(1-r^N)\) floor and equality, so that conclusion is not a new claim of TRACE-1847. The additional scoped results here are the positive-real-weight support-size \(q\) form, the self-contained finite Cauchy identity proof, the exact upper extremizer under a vanishing prefix and its equality and simplicity/divisibility statements. The native static transfer uses TRACE-1548. Cohn--Kumar universal optimality is antecedent background, not an additional load-bearing step in this finite argument.
"""
p.write_text(s.replace(a,a+prior+'\n'))
assert (R/proof).read_bytes()==unchanged
# Original frozen source/manifest and exact mathematical formula bodies untouched.
P0=R/P/'integration-verification'
(P0/'receipts/1847-prior-credit-amendment.json').write_text(json.dumps({'proof_source_sha256':H(unchanged),'frozen_source_sha256':'f5e3af268ba4175cabbe01302ad8a36ad70b181e62883b7c550ec2d1b331616a','previous_boundary':old,'registered_boundary':new,'cited_existing_prior':['BGS-TRACE-007','BGS-TRACE-1138','BGS-TRACE-1219'],'scope':'Prior attribution only; existing theorem dependencies not invoked as proof and metadata graph unchanged; no scientific formula or frozen proof source changes.'},indent=2,ensure_ascii=False)+'\n')
for name in ('render_bibliography','render_claim_registry','render_errata','render_research_views','render_status','render_results','render_manuscript_scope','render_appendix_a'):
    subprocess.run(['python','-B',f'computations/maintenance/{name}.py'],cwd=R,check=True)
print('Prior-credit amendment applied; frozen proof unchanged',H(unchanged))

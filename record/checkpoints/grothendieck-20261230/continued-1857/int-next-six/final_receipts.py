import json,hashlib,shutil
from pathlib import Path
R=Path('repo');q=json.load(open('next_meta.json'));e=R/q['E'];h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
rr=[]
for i in range(2481,2487):rr.extend(json.loads((e/f'fresh-replay-{i}.json').read_text()))
assert len([x for x in rr if x['mode'].startswith('optimizer-refusal')])==32
assert all(x['status']=='PASS' for x in rr)
assert len([x for x in rr if x['mode'].startswith('lean')])==7
(e/'finite_replay.json').write_text(json.dumps(dict(scope='Fresh maintained and original numerical replay, repeated bytes and exact optimizer refusal, actual bounded Lean checks. Initial wide optimizer diagnostic comparator corrected to observed pre-existing exact fail-closed message and 2481 Lean resource timeout followed by complete sequential fresh rerun; no missing work promoted. No analytic proof inferred.',runs=rr),indent=2,ensure_ascii=False)+'\n')
m=json.loads((e/'MANIFEST.json').read_text());m.update(chapter_sha256=h(R/q['C']),canonical_render_sha256=h(e/'canonical_render.json'),finite_replay_sha256=h(e/'finite_replay.json'),verifier_adaptations_sha256=h(e/'verifier_adaptations.json'),adverse_replay_sha256=h(e/'adverse_replay.json'));(e/'MANIFEST.json').write_text(json.dumps(m,indent=2,ensure_ascii=False)+'\n')
shutil.copyfile('strict-second/build_manifest.json',e/'strict-pdf.json');print('receipt rows',len(rr),'Lean kernel declarations',sum([11,5,10,6,6,5]),'exact manifest',h(e/'MANIFEST.json'))

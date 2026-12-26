"""Non-executing registry inventory including contextual dependence.
A link or a clean exit does not establish a proof. Use a dated checkout.
"""
import argparse
import csv
from collections import Counter
import json
from pathlib import Path
import sys


def inventory(root):
    rows = json.loads((root / 'record/claims.json').read_text())['claims']
    by = {r['id']: r for r in rows}
    if len(by) != len(rows):
        raise ValueError('duplicate ID')
    dependents = Counter()
    ancestors = {}

    def visit(cid, stack):
        if cid in stack:
            raise ValueError('cycle: ' + cid)
        if cid not in ancestors:
            refs = set(by[cid]['dependencies'])
            ancestors[cid] = refs.union(*(visit(d, stack | {cid}) for d in refs))
        return ancestors[cid]

    for cid in by:
        dependents.update(visit(cid, set()))
    for r in rows:
        cid = r['id']
        for field in ('source', 'formalization', 'verifiers', 'evidence'):
            for path in ([r[field]] if field == 'source' else r[field]):
                if not (root / path).exists():
                    raise ValueError((cid, field, path))
        reach = ancestors[cid]
        def refs(state):
            return ','.join(sorted(x for x in reach if by[x]['state'] == state))
        yield dict(id=cid, state=r['state'], source=r['source'],
                   lean_links=len(r['formalization']), verifier_links=len(r['verifiers']),
                   evidence_links=len(r['evidence']), transitive_dependents=dependents[cid],
                   pending_ancestors=refs('verification-pending'),
                   conditional_ancestors=refs('conditional'), open_ancestors=refs('open'),
                   refuted_ancestors=refs('refuted'), ancestor_count=len(reach))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    data = list(inventory(args.root))
    writer = csv.DictWriter(sys.stdout, fieldnames=data[0], delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(data)

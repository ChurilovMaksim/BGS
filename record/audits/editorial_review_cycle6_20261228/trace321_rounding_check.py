#!/usr/bin/env python3
"""Re-decide archived TRACE321 printed caps, not the underlying CA-fp computation."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
paths = ['computations/verification/lineN15/logs/a_cert3.jsonl',
         'computations/verification/lineN14/logs/f_short.json']
raw = [(ROOT / path).read_bytes() for path in paths]
rows = [json.loads(line, parse_float=F) for line in raw[0].splitlines()]
short = json.loads(raw[1], parse_float=F)
if len(rows) != 5109 or any(r['absw_up'] < r['absw_float'] for r in rows):
    raise ValueError('Stored activity bounds no longer meet their archived contract')
model = {(1, 0), (0, 1), (2, 0), (0, 2)}
s = 2 * sum(r['absw_up'] for r in rows if (r['a'], r['b']) not in model and r['zr'] < 4)
t = short['sum_absw_up_distinct']
if short['genuine_rows'] != 173 or short['genuine_classes'] != 96:
    raise ValueError('Short-class census changed')
if not F('2.031569e-6') < s < F('2.031570e-6') or not F('9.970e-7') < t < F('9.971e-7'):
    raise ValueError('Printed rounding contrast or corrected outer caps not certified')
print(json.dumps({'scope': 'exact rational aggregation of stored [CA-fp] values only',
                  'inputs': {path: hashlib.sha256(b).hexdigest() for path, b in zip(paths, raw)},
                  'activity_rows': len(rows), 'short_rows': short['genuine_rows'],
                  'distinct_short_classes': short['genuine_classes'],
                  'bad_sum_exact': str(s), 'short_sum_exact': str(t),
                  'original_display_below_stored_sum': True,
                  'new_upper_caps': ['2.031570e-6', '9.971e-7'], 'status': 'PASS'}, indent=2))

#!/usr/bin/env python3
"""ERR-146: exact modular sign, physical generator error, and five corrected suites.

Default CLI replays all checks. Keeps immutable original snapshots separate
from the active corrected physical test and stages all source inputs privately.
Nothing writes inside the checkout. The finite tests do not prove BGS.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import cos, pi
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
P = 'evidence/research/neumann_aperture_rigidity_and_native_primitive_2549_2565_20261231/'
E = 'evidence/research/dirac_modular_midpoint_gauge_erratum_20261231/originals/'
RUNNER = 'verify_native_midpoint_gauge_and_original_replays.py'
FILES = {
    RUNNER: (E+RUNNER+'.txt', '696bca17acbbe80070e9099e5d43976c5af2b1c8350b9e925132c63ed5c35de4'),
    'verify_phase_resolved_w6_state.py': (E+'verify_phase_resolved_w6_state.py.txt', 'fbc1308a1980d6f7b627b26c1fbcc6293e02ab1edaec8f9cc38b8a51384ddcea'),
    'verify_exact_weighted_radical.py': (P+'originals/2562-verify_exact_weighted_radical-verify_exact_weighted_radical.py.txt', 'b65f5c4aabc3450149e4a28f14cb1289c907606a219078248a96dc0135f169dc'),
    'verify_native_radical_critical_crossover.py': (P+'originals/2557-verify_native_radical_critical_crossover-verify_native_radical_critical_crossover.py.txt', 'b53d08d5c34a46549c6b8af907de6242b93adbd5c713653f2c27796060882fce'),
    'independent_cubic_compensated_poisson.py': (E+'independent_cubic_compensated_poisson.py.txt', 'd833fd89bc9f4cab2bcc52d9baa06550769b9236f578445d153784c2f9ef5966'),
    'independent_moving_gauge_birthday_wave.py': (E+'independent_moving_gauge_birthday_wave.py.txt', '6f84e79801eef25e769b29ddc76bccda2f7146836d627c15e7e824a9c06e0f4f'),
    'directed_weighted_radical_level33.py': (P+'sources/2562/signed_giant62--directed_weighted_radical_level33.py.txt', '51f232e98630f3a0a29d24a4ca59b34a5e5cc4bd4e3dbbb5424f46a2f52083dd'),
}
RECEIPT_SHA = 'e194fafb7a411ed823979a3c301dfed10c1e1aa69d6abd58ac19f026ba457109'


def require(ok, label):
    if not ok:
        raise ValueError(label)


def checked_file(path, digest):
    data = path.read_bytes()
    require(sha256(data).hexdigest() == digest, f'changed frozen input: {path.name}')
    return data


def fourier_weights():
    # Four times the Fourier series of (1-cos 7q)(1+cos q), in angular units.
    raw = defaultdict(int)
    for (u, a), (v, b) in product([(0,2),(7,-1),(-7,-1)], [(0,2),(1,1),(-1,1)]):
        raw[u+v] += a*b
    return {k:v for k,v in raw.items() if k%2 and v}


def collision_energy(n, weights):
    require(n >= 3 and n%2 == 1, 'positive odd nontrivial dimension required')
    # True minus wrong in the raw orthogonal basis; group before squaring.
    groups = defaultdict(lambda: [0,0])
    for l in (-1,1):
        for k,r in weights.items():
            v = groups[(k%n,l%n)]
            v[0] += 2*r*(-3)
            v[1] += 2*r*(-4*l)
    return Fraction(sum(a*a+b*b for a,b in groups.values()), 4000**2)


def expected_energy(n):
    return Fraction(0) if n==3 else Fraction(3,10000) if n==7 else Fraction(1,5000)


def direct_native_energy(n):
    # Independent position-space calculation from the *symbol*, with no
    # Fourier table, trace orthogonality identity or coefficient grouping.
    def r(q):
        return (1-cos(14*pi*q))*(1+cos(2*pi*q))
    ans = 0.0
    for j in range(n):
        for l in (-1,1):
            true_q = ((j + ((n+1)//2)*l) % n) / n
            bad_q = (j + l/2) / n
            entry = (r(true_q)-r(bad_q))*complex(-3,-4*l)/1000
            ans += abs(entry)**2
    return ans/n


def exact_and_adverse():
    weights = fourier_weights()
    require(weights == {-7:-2,-1:2,1:2,7:-2}, 'four odd raw modes')
    counts = Counter()
    for n in range(3,132,2):
        exact = collision_energy(n,weights)
        require(exact == expected_energy(n), f'wrong collision energy at {n}')
        require(abs(direct_native_energy(n)-float(exact)) < 5e-17, f'position-space energy at {n}')
        counts['exact_energy_and_independent_position_matrix'] += 1
    for n in (3,5,7,9,13,31,41,81,123):
        for j,k,l in product(range(n),range(-8,9),range(-2,3)):
            raw = 2*k*(j+(n+1)//2*l)
            mid = k*(2*j+l)
            require((raw-mid-n*k*l)%(2*n)==0, 'doubled modular phase')
            counts['unwrapped_signed_label_entries'] += 1
    labels = [(k,l) for k,l in product(range(-7,8),range(-2,3))]
    for (k,l),(a,b) in product(labels,repeat=2):
        sign = k*l+a*b-(k+a)*(l+b)
        require((sign-(k*b-l*a))%2==0, 'raw product sign')
        require(((3*k+2*l)*(4*k+3*l)-k*l)%2==0, 'bare flight parity')
        counts['cocycles_and_flown_labels'] += 1
    require(collision_energy(3,weights)!=Fraction(1,5000), 'wrong no-alias N=3 must fail')
    require(collision_energy(7,weights)!=Fraction(1,5000), 'wrong no-alias N=7 must fail')
    require(collision_energy(41,weights)>0, 'wrong one-sided gauge on the tower must fail')
    return dict(counts)


def five_replays():
    old = json.loads(checked_file(ROOT/E/'native_midpoint_gauge_and_original_replays.json', RECEIPT_SHA))
    with TemporaryDirectory(prefix='bgs-midpoint-') as name:
        stage = Path(name)
        for file,(source,digest) in FILES.items():
            (stage/file).write_bytes(checked_file(ROOT/source,digest))
        result = subprocess.run([sys.executable,'-I','-B',RUNNER,'--input-dir','.'],
                                cwd=stage,capture_output=True,text=True,timeout=420,check=True)
    new = json.loads(result.stdout)
    require(new['status']=='PASS' and new['total']==old['total']==86657,'wrong total')
    require(new['separate_checks']==old['separate_checks'],'missing corrected direct or seam fixtures')
    require(set(new['programs']) == set(old['programs']) and len(new['programs'])==5,'missing a full program')
    for file,v in new['programs'].items():
        y = old['programs'][file]
        for key in ('original_sha256','corrected_source_sha256'):
            require(v[key]==y[key], 'source mismatch: '+file)
        for key in ('status','total','checks'):
            require(v['result'][key]==y['result'][key], 'result inventory mismatch: '+file)
    # Floating diagnostic fields can vary with platform; original test bounds,
    # rather than exact last-bit agreement with one workstation, are enforced.
    return {'corrected_total':new['total'],'wrong_sign_seams':new['separate_checks']['wrong-to-change-only-a-raw-orbit-or-calibration-phase'],
            'programs':{k:v['result']['total'] for k,v in new['programs'].items()}}


if __name__ == '__main__':
    print(json.dumps({'status':'PASS','independent':exact_and_adverse(),'source_replays':five_replays()},sort_keys=True))

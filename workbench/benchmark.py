"""Compare workspace observation serialization, integrity checking and replay."""
from hashlib import sha256
import json
import math
import platform
import statistics
import sys
from time import perf_counter_ns

from . import __version__
from .journal import decode, encode


def measure():
    # Keep input independent of local tools, installed extensions and network state.
    report = {'schema_version': 1, 'status': 'pass', 'projects': [
        {'project': f'project-{i}', 'checkout': 'checkout', 'tool_status': 'pass',
         'next_check': 'python -m unittest', 'tools': [
             {'tool': name, 'status': 'pass', 'minimum': '1'} for name in ('python', 'git', 'node')]}
        for i in range(16)]}
    samples = []
    for _ in range(21):
        start = perf_counter_ns()
        for _ in range(20):
            payload = encode(report)
            restored = decode(payload, sha256(payload.encode()).hexdigest())
        samples.append((perf_counter_ns() - start) / 20)
        if restored != report:
            raise ValueError('observation did not round-trip')
    return {'schema_version': 1, 'version': __version__, 'benchmark': 'observation-roundtrip-v1',
            'runtime': [sys.implementation.name, sys.version_info.major, sys.version_info.minor,
                        sys.platform, platform.machine()], 'workload': sha256(payload.encode()).hexdigest(),
            'median_ns': statistics.median(samples), 'status': 'measured'}


def compare(now, previous, tolerance):
    if not math.isfinite(tolerance) or not 0 <= tolerance <= 10:
        raise ValueError('tolerance must be between 0 and 10')
    if not isinstance(previous, dict) or any(previous.get(key) != now[key] for key in
                                             ('schema_version', 'benchmark', 'runtime', 'workload')):
        raise ValueError('incompatible benchmark baseline')
    base = previous.get('median_ns')
    if type(base) not in (float, int) or not 0 < base < 10**15:
        raise ValueError('invalid baseline median')
    return dict(now, change=now['median_ns'] / base - 1, tolerance=tolerance,
                status='regression' if now['median_ns'] > base * (1 + tolerance) else 'pass')


def run(args):
    result = measure()
    if args.baseline:
        result = compare(result, json.loads(args.baseline.read_text(encoding='utf-8')), args.tolerance)
    print(json.dumps(result, indent=2))
    return int(result['status'] == 'regression')

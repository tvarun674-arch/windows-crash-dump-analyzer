import argparse
import collections
import hashlib
import json
import re
import subprocess
from pathlib import Path


def parse(report):
    def field(name):
        match = re.search(r'(?im)^\s*'+name+r':[ \t]*(\S+)', report)
        return match[1].lower() if match else ''
    code = field('EXCEPTION_CODE') or field('EXCEPTION_CODE_STR')
    symbol = re.sub(r'\+(?:0x)?[0-9a-f]+$', '', field('SYMBOL_NAME'))
    bucket = field('FAILURE_BUCKET_ID')
    if not bucket and not (code and symbol):
        raise ValueError('Missing bucket or exception and symbol')
    key = bucket or code+'|'+symbol
    return dict(signature=hashlib.sha256(key.encode()).hexdigest()[:16],
                code=code, symbol=symbol, bucket=bucket, image=field('IMAGE_NAME'))


def analyze(path):
    if path.suffix.lower() == '.dmp':
        result = subprocess.run(['cdb.exe','-z',str(path.resolve()),'-c','!analyze -v; q'],
                                capture_output=True, timeout=120, check=True)
        return parse(result.stdout.decode(errors='replace'))
    raw = path.read_bytes()
    return parse(raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'utf-8-sig', errors='replace'))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('reports', nargs='+', type=Path)
    groups = collections.defaultdict(list)
    failures = {}
    for path in p.parse_args().reports:
        try:
            evidence = analyze(path)
            groups[evidence.pop('signature')].append(dict(file=path.name, **evidence))
        except (ValueError, OSError, subprocess.SubprocessError) as error:
            failures[str(path)] = str(error)
    print(json.dumps(dict(groups=groups, errors=failures), indent=2))
    raise SystemExit(int(bool(failures)))

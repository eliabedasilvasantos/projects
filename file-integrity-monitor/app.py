import argparse
import hashlib
import json
from pathlib import Path

def snapshot(root, excluded=None):
    if root.is_symlink() or not root.is_dir():
        raise ValueError('Informe um diretório real')
    result = {}
    for path in sorted(root.rglob('*')):
        if path.is_symlink() or not path.is_file() or path.resolve() == excluded:
            continue
        with path.open('rb') as file:
            result[path.relative_to(root).as_posix()] = hashlib.file_digest(file, 'sha256').hexdigest()
    return result

def compare(before, after):
    return {'added': sorted(after.keys() - before.keys()),
            'removed': sorted(before.keys() - after.keys()),
            'modified': sorted(k for k in before.keys() & after.keys() if before[k] != after[k])}

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('operation', choices=['init', 'check'])
    parser.add_argument('root', type=Path)
    parser.add_argument('baseline', type=Path)
    args = parser.parse_args()
    current = snapshot(args.root, args.baseline.resolve())
    if args.operation == 'init':
        with args.baseline.open('x') as destination:
            json.dump(current, destination, indent=2)
    else:
        report = compare(json.loads(args.baseline.read_text()), current)
        print(json.dumps(report, indent=2))
        raise SystemExit(1 if any(report.values()) else 0)

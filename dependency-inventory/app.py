import argparse
import json
import re
from pathlib import Path

PIN = re.compile(r'([a-zA-Z0-9_.-]+)==([a-zA-Z0-9.+!_-]+)')

def normalize(name):
    return re.sub(r'[-_.]+', '-', name).lower()

def inventory(lines, advisories):
    priority = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3}
    packages = set()
    for number, line in enumerate(lines, 1):
        value = line.split('#', 1)[0].strip()
        if not value:
            continue
        match = PIN.fullmatch(value)
        if not match:
            raise ValueError(f'Linha {number}: esperado nome==versão')
        name, version = match.groups()
        packages.add((normalize(name), version))
    findings = [a for a in advisories if (normalize(a['package']), a['version']) in packages]
    findings.sort(key=lambda item: (priority[item['severity']], item['id']))
    return {'packages': [{'name': n, 'version': v} for n, v in sorted(packages)], 'simulated_findings': findings}

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('pins', type=Path)
    parser.add_argument('advisories', type=Path)
    args = parser.parse_args()
    print(json.dumps(inventory(args.pins.read_text().splitlines(), json.loads(args.advisories.read_text())), indent=2))

import argparse
import json
import re
from collections import defaultdict, deque
from datetime import datetime
from pathlib import Path

PATTERN = re.compile(r'(\S+) .*?sshd\[\d+\]: Failed password for (?:invalid user )?(\S+) from (\S+) port \d+')

def detect(lines, threshold=3, seconds=300):
    if threshold < 2 or seconds < 1:
        raise ValueError('Use limiar >= 2 e janela >= 1 segundo')
    events = []
    for number, line in enumerate(lines, 1):
        match = PATTERN.match(line)
        if match:
            timestamp, account, ip = match.groups()
            when = datetime.fromisoformat(timestamp)
            if when.tzinfo is None:
                raise ValueError(f'Linha {number}: timestamp sem fuso')
            events.append((when, number, account, ip))
    windows = defaultdict(deque)
    alerts = []
    for when, number, account, ip in sorted(events):
        for dimension, value in [('ip', ip), ('account', account)]:
            window = windows[dimension, value]
            while window and (when - window[0][0]).total_seconds() > seconds:
                window.popleft()
            window.append((when, number))
            if len(window) == threshold:
                alerts.append({'timestamp': when.isoformat(), 'dimension': dimension,
                               'value': value, 'evidence': [n for _, n in window]})
    return alerts

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('log', type=Path)
    parser.add_argument('--threshold', type=int, default=3)
    parser.add_argument('--seconds', type=int, default=300)
    args = parser.parse_args()
    print(json.dumps(detect(args.log.read_text().splitlines(), args.threshold, args.seconds), indent=2))

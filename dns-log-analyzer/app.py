import argparse
import csv
import json
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

def analyze(rows, minimum=3, ratio=0.6, growth=2):
    buckets = {}
    for row in rows:
        timestamp = datetime.fromisoformat(row['timestamp'])
        if timestamp.tzinfo is None:
            raise ValueError('Timestamp sem fuso')
        bucket = timestamp.astimezone(timezone.utc).replace(second=0, microsecond=0)
        buckets.setdefault((row['client'], bucket), Counter())[row['rcode'].strip().upper()] += 1
    alerts = []
    for (client, bucket), counts in sorted(buckets.items()):
        total = counts.total()
        failed = counts['NXDOMAIN'] + counts['TIMEOUT']
        previous = buckets.get((client, bucket - timedelta(minutes=1)), Counter()).total()
        reasons = []
        if total >= minimum and failed / total >= ratio:
            reasons.append('failure_ratio')
        if total >= minimum and previous and total >= previous * growth:
            reasons.append('volume_growth')
        if reasons:
            alerts.append(dict(client=client, minute=bucket.isoformat(), total=total,
                               failed=failed, previous=previous, reasons=reasons))
    return alerts

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('csv', type=Path)
    args = parser.parse_args()
    with args.csv.open(newline='') as source:
        print(json.dumps(analyze(csv.DictReader(source)), indent=2))

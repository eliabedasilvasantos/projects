import csv
from datetime import datetime
from pathlib import Path

def timeline(rows):
    return sorted(rows, key=lambda row: datetime.fromisoformat(row['timestamp']))

if __name__ == '__main__':
    source = Path(__file__).with_name('evidence.csv')
    with source.open(newline='', encoding='utf-8') as stream:
        for row in timeline(csv.DictReader(stream)):
            print(row['timestamp'], row['source'], row['event'], sep=' | ')

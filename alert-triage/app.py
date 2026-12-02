import argparse
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent
STATES = {'open', 'investigating', 'closed'}

def setup(db, alerts):
    db.execute("""CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY, timestamp TEXT, dimension TEXT, value TEXT,
        evidence TEXT, status TEXT DEFAULT 'open', notes TEXT DEFAULT '',
        UNIQUE(timestamp, dimension, value, evidence))""")
    db.executemany('INSERT OR IGNORE INTO alerts(timestamp, dimension, value, evidence) VALUES(?,?,?,?)',
                   [(a['timestamp'], a['dimension'], a['value'], json.dumps(a['evidence'])) for a in alerts])

def search(db, value='', since='', until=''):
    db.row_factory = sqlite3.Row
    return [dict(r) for r in db.execute(
        'SELECT * FROM alerts WHERE instr(lower(value), lower(?)) > 0 '
        'AND timestamp >= ? AND (? = ? OR timestamp <= ?) ORDER BY timestamp DESC, id',
        (value, since, until, '', until))]

def update(db, alert_id, status, notes):
    if status not in STATES or not isinstance(notes, str) or len(notes) > 2000:
        raise ValueError('Status ou observação inválidos')
    return db.execute('UPDATE alerts SET status=?, notes=? WHERE id=?',
                      (status, notes, alert_id)).rowcount == 1

def serve(database, port):
    class Handler(BaseHTTPRequestHandler):
        def send(self, status, data, media='application/json'):
            raw = json.dumps(data).encode() if media == 'application/json' else data
            self.send_response(status)
            self.send_header('Content-Type', media)
            self.send_header('Content-Length', str(len(raw)))
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Security-Policy', "default-src 'self'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(raw)
        def do_GET(self):
            url = urlsplit(self.path)
            if url.path in ('/', '/ui.js'):
                page, media = ('index.html', 'text/html; charset=utf-8') if url.path == '/' else ('ui.js', 'text/javascript')
                return self.send(200, (ROOT / page).read_bytes(), media)
            if url.path == '/alerts':
                query = parse_qs(url.query)
                filters = [query.get(key, [''])[0] for key in ('value', 'since', 'until')]
                with sqlite3.connect(database) as db:
                    return self.send(200, search(db, *filters))
            self.send(404, {'error': 'Rota desconhecida'})
        def do_POST(self):
            if self.path != '/alerts' or self.headers.get('Content-Type') != 'application/json':
                return self.send(400, {'error': 'Envie JSON para /alerts'})
            try:
                size = int(self.headers.get('Content-Length', '0'))
                if not 1 <= size <= 8192: raise ValueError('Tamanho inválido')
                data = json.loads(self.rfile.read(size))
                with sqlite3.connect(database) as db:
                    found = update(db, int(data['id']), data['status'], data['notes'])
                self.send(200 if found else 404, {'updated': found})
            except (ValueError, KeyError, TypeError):
                self.send(400, {'error': 'Dados inválidos'})
    with ThreadingHTTPServer(('127.0.0.1', port), Handler) as server:
        print(f'http://127.0.0.1:{port}', flush=True)
        server.serve_forever()

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--alerts', type=Path, default=ROOT / 'alerts.json')
    parser.add_argument('--db', type=Path, default=Path('triage.sqlite3'))
    parser.add_argument('--port', type=int, default=8000)
    args = parser.parse_args()
    with sqlite3.connect(args.db) as db: setup(db, json.loads(args.alerts.read_text()))
    serve(args.db, args.port)

import argparse
import base64
import json
import secrets
import sqlite3
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

PERMISSIONS = {'reader': {'read'}, 'admin': {'read', 'audit'}}

def decide(db, actor, role, action):
    allowed = action in PERMISSIONS.get(role, set())
    db.execute('INSERT INTO audit VALUES (?,?,?,?)',
               (datetime.now(timezone.utc).isoformat(), actor, action, int(allowed)))
    return allowed

def setup(db):
    db.execute('CREATE TABLE IF NOT EXISTS audit (timestamp TEXT, actor TEXT, action TEXT, allowed INTEGER)')

def serve(database, port):
    passwords = {role: secrets.token_urlsafe(18) for role in PERMISSIONS}
    class Handler(BaseHTTPRequestHandler):
        def reply(self, status, payload):
            data = json.dumps(payload).encode()
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(data)))
            self.send_header('Cache-Control', 'no-store')
            if status == 401:
                self.send_header('WWW-Authenticate', 'Basic realm="RBAC Demo"')
            self.end_headers()
            self.wfile.write(data)
        def do_GET(self):
            action = {'/records': 'read', '/audit': 'audit'}.get(urlsplit(self.path).path)
            if action is None:
                return self.reply(404, {'error': 'Use /records ou /audit'})
            actor, role = 'anonymous', None
            try:
                scheme, token = self.headers.get('Authorization', '').split(' ', 1)
                if scheme.lower() == 'basic':
                    name, password = base64.b64decode(token, validate=True).split(b':', 1)
                    name = name.decode('ascii')
                    expected = passwords.get(name)
                    if expected and secrets.compare_digest(password, expected.encode()):
                        actor = role = name
            except (ValueError, UnicodeError):
                pass
            with sqlite3.connect(database) as db:
                allowed = decide(db, actor, role, action)
                if role is None:
                    return self.reply(401, {'error': 'Autenticação necessária'})
                if not allowed:
                    return self.reply(403, {'error': 'Acesso negado'})
                if action == 'read':
                    return self.reply(200, {'records': [{'id': 1, 'label': 'Registro sintético'}]})
                db.row_factory = sqlite3.Row
                return self.reply(200, {'audit': [dict(row) for row in db.execute(
                    'SELECT * FROM audit ORDER BY rowid DESC LIMIT 100')]})
    with ThreadingHTTPServer(('127.0.0.1', port), Handler) as server:
        print(f'http://127.0.0.1:{port}', flush=True)
        for role, password in passwords.items():
            print(f'{role}: {password}', flush=True)
        server.serve_forever()

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--db', default='access.sqlite3')
    parser.add_argument('--port', type=int, default=8001)
    args = parser.parse_args()
    with sqlite3.connect(args.db) as db:
        setup(db)
    serve(args.db, args.port)

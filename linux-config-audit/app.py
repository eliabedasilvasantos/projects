import argparse
import json
import stat
from pathlib import Path

def audit(config, mode):
    findings = []
    for number, line in enumerate(config.splitlines(), 1):
        parts = line.split('#', 1)[0].lower().split()
        if not parts:
            continue
        if parts[0] == 'match':
            break
        if parts[0] == 'include':
            findings.append({'line': number, 'risk': 'Cobertura incompleta', 'action': 'Revise os arquivos incluídos.'})
        if parts in (['permitrootlogin', 'yes'], ['passwordauthentication', 'yes']):
            findings.append({'line': number, 'risk': 'Método de acesso amplo',
                             'evidence': line.strip(), 'action': 'Valide a política e o acesso alternativo antes de alterar.'})
    if mode & (stat.S_IWGRP | stat.S_IWOTH):
        findings.append({'risk': 'Escrita por grupo ou terceiros', 'evidence': oct(mode),
                         'action': 'Revise permissões conforme a política local.'})
    return findings

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('config', type=Path)
    args = parser.parse_args()
    print(json.dumps(audit(args.config.read_text(), stat.S_IMODE(args.config.stat().st_mode)), ensure_ascii=False, indent=2))

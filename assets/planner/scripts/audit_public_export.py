#!/usr/bin/env python3
"""Basic leak scan; manually inspect names, itinerary facts and image rights too."""
import argparse
import re
import zipfile
from pathlib import Path

PATTERNS = {
    'private filesystem path': re.compile(r'/(?:Users|home)/[A-Za-z0-9_.-]+/'),
    'private key': re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
    'API token': re.compile(r'\b(?:AIza[0-9A-Za-z_-]{30,}|gh[pousr]_[0-9A-Za-z]{20,}|sk-[0-9A-Za-z_-]{24,})'),
    'booking identifier': re.compile(r'(?i)(?:booking_reference|confirmation_code|passport_number)\s*[":=]+\s*"?\w+'),
}
TEXT_EXTENSIONS = {'.md', '.json', '.js', '.css', '.html', '.py', '.yaml', '.txt', '.csv', '.kml', '.svg'}


def scan(path, extra=()):
    path = Path(path)
    entries = []
    if zipfile.is_zipfile(path) if path.is_file() else False:
        with zipfile.ZipFile(path) as archive:
            entries = [(n, archive.read(n)) for n in archive.namelist() if not n.endswith('/')]
    else:
        entries = [(str(p.relative_to(path)), p.read_bytes()) for p in path.rglob('*')
                   if p.is_file() and not any(part in ('.git', '__pycache__') for part in p.parts)]
    findings = []
    for name, content in entries:
        base = Path(name).name
        if base.startswith('.env') or Path(name).suffix.lower() in ('.pdf', '.db', '.sqlite', '.pem'):
            findings.append((name, 'private document/config type'))
        if Path(name).suffix in TEXT_EXTENSIONS or base == 'LICENSE':
            text = content.decode('utf-8', errors='replace')
            for label, pattern in PATTERNS.items():
                candidate = re.sub(r"https?://[^\s\"<>]+", "", text) if label == "private filesystem path" else text
                if pattern.search(candidate):
                    findings.append((name, label))
            for value in extra:
                if value.lower() in text.lower():
                    findings.append((name, 'blocked term'))
    return findings


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path')
    parser.add_argument('--deny', action='append', default=[], help='Private term to reject; values are not printed')
    args = parser.parse_args()
    findings = scan(args.path, args.deny)
    for filename, reason in findings:
        print(f'{filename}: {reason}')
    print(f'Audit: {len(findings)} finding(s). Manual privacy/content review is still required.')
    raise SystemExit(bool(findings))

#!/usr/bin/env python3
"""Verify the public example before using it."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile

ROOT = Path(__file__).resolve().parents[1]

def verify(root=ROOT):
    metadata = json.loads((root/'assets/baseline-manifest.json').read_text())
    archive = root/'assets/site-baseline.zip'
    if hashlib.sha256(archive.read_bytes()).hexdigest() != metadata['archiveSha256']:
        raise ValueError('Baseline archive checksum mismatch')
    with zipfile.ZipFile(archive) as z:
        names = z.namelist()
        if len(set(names)) != len(names) or set(names) != set(metadata['files']):
            raise ValueError('Archive file inventory mismatch')
        for name in names:
            path = PurePosixPath(name)
            if path.is_absolute() or '..' in path.parts or '\\' in name:
                raise ValueError('Unsafe archive path')
            if hashlib.sha256(z.read(name)).hexdigest() != metadata['files'][name]:
                raise ValueError('File checksum mismatch: '+name)
    for name in ('SKILL.md','references/workflow.md','references/data-contract.md','references/parity.md','references/maintenance.md','references/client-flow.md','references/behavior-tests.md','assets/planner/SKILL.md'):
        if not (root/name).is_file():
            raise ValueError('Missing skill resource: '+name)
    return metadata

if __name__ == '__main__':
    data = verify()
    print(f"Verified {len(data['files'])} baseline files; reference {data['sourceCommit'][:7]} (public example)")

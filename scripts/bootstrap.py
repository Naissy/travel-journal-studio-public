#!/usr/bin/env python3
"""Extract a verified reference into a NEW workspace only."""
import argparse
import json
from pathlib import Path
import zipfile
from check_package import ROOT, verify


def bootstrap(output):
    output = Path(output).expanduser().absolute()
    if output.exists():
        raise ValueError('Destination already exists; refusing to overwrite: '+str(output))
    metadata = verify()
    output.mkdir(parents=True, exist_ok=False)
    with zipfile.ZipFile(ROOT/'assets/site-baseline.zip') as z:
        z.extractall(output)
    (output/'BASELINE-REFERENCE.json').write_text(json.dumps({k:v for k,v in metadata.items() if k!='files'},indent=2)+'\n')
    print('Public example extracted to '+str(output))
    print('Replace old trip content before publication. No dependencies installed, no deployment performed.')

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',required=True)
    args=parser.parse_args()
    bootstrap(args.output)

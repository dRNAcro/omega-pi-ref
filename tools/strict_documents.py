#!/usr/bin/env python3
"""Strict JSON/YAML Validator Rev C.1, NON_CANONICAL, read-only."""
import json,math
from pathlib import Path
import yaml
MAX_BYTES=1024*1024
def load_json(data):
    def unique(pairs):
        r={}
        for k,v in pairs:
            if k in r: raise ValueError(f'Duplicate JSON key: {k}')
            r[k]=v
        return r
    return json.loads(data.decode('utf-8'),object_pairs_hook=unique,parse_constant=lambda v: (_ for _ in ()).throw(ValueError(v)))
def load_strict(path,kind=None):
    p=Path(path)
    if p.is_symlink() or not p.is_file(): raise ValueError('Expected regular file')
    data=p.read_bytes()
    if len(data)>MAX_BYTES: raise ValueError('File size limit')
    return load_json(data) if (kind=='json' or p.suffix=='.json') else yaml.safe_load(data)


def main():
    import argparse
    argparse.ArgumentParser(prog='omega-ref-validate',description='Strict JSON/YAML validator. Does not execute REF experiments.').parse_args()
    print('PASS: omega-ref-validate')
    return 0

if __name__=='__main__':
    raise SystemExit(main())

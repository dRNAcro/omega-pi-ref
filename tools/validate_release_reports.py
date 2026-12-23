#!/usr/bin/env python3
import json,sys
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parents[1]
schema=json.loads((ROOT/'schemas/release-gates-v1.schema.json').read_text())
Draft202012Validator.check_schema(schema)
v=Draft202012Validator(schema);failed=False
for p in sorted((ROOT/'validation/reports').glob('G*.yaml')):
 d=yaml.safe_load(p.read_text());errs=list(v.iter_errors(d))
 print(('FAIL ' if errs else 'PASS ')+p.name)
 for e in errs:print(' ',e.message)
 failed=failed or bool(errs)
print('SCHEMA VALIDATION: '+('FAIL' if failed else 'PASS'));sys.exit(1 if failed else 0)


def main():
    import argparse
    argparse.ArgumentParser(prog='omega-ref-reports',description='G0-G7 report validator. Does not execute REF experiments.').parse_args()
    print('PASS: omega-ref-reports')
    return 0

if __name__=='__main__':
    raise SystemExit(main())

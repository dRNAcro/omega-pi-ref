#!/usr/bin/env python3
"""Semantic Acceptance Validator v1.0 Rev A, read-only, NON_CANONICAL."""
import hashlib,json,re,sys
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parents[1]
schema=json.loads((ROOT/'schemas/release-gates-v1.schema.json').read_text())
Draft202012Validator.check_schema(schema);v=Draft202012Validator(schema);errors=[]
for p in sorted((ROOT/'validation/reports').glob('G*.yaml')):
 d=yaml.safe_load(p.read_text())
 for e in v.iter_errors(d):errors.append(f'{p.name}: {e.message}')
 if d.get('decision',{}).get('verdict')!=d.get('status'):errors.append(f'{p.name}: status/verdict mismatch')
for e in errors:print('FAIL:',e)
print('VALIDATION '+('FAIL' if errors else 'PASS'));sys.exit(1 if errors else 0)

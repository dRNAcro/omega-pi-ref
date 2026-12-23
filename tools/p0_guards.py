"""P0 Guards T13/T14/T16, NON_CANONICAL, fail-closed."""
from collections.abc import Mapping


def evaluate_synthetic_verdict(
    status,
    criteria,
    holds=None,
    authorized=False,
    required_criteria=(),
):
    if not isinstance(status, str) or not isinstance(criteria, Mapping):
        raise TypeError("status must be a string and criteria must be a mapping")
    if holds is not None and not isinstance(holds, Mapping):
        raise TypeError("holds must be a mapping")
    if not isinstance(authorized, bool):
        raise TypeError("authorized must be a boolean")
    if not all(isinstance(name, str) for name in required_criteria):
        raise TypeError("required criterion names must be strings")

    if status == "PASS":
        if not set(required_criteria).issubset(criteria):
            return "REJECT"
        if any(value != "PASS" for value in criteria.values()):
            return "REJECT"
        if holds and any(value != "RESOLVED" for value in holds.values()):
            return "REJECT"
        if not authorized:
            return "REJECT"
    return status


def p0_issues(root,reports,trusted_key):
    passed=[g for g,r in reports.items() if r.get('status')=='PASS']
    if not passed:return []
    if trusted_key is None:return ['P0: External trusted Ed25519 public key required for PASS']
    return []

"""P0 Guards T13/T14/T16, NON_CANONICAL, fail-closed."""
def p0_issues(root,reports,trusted_key):
    passed=[g for g,r in reports.items() if r.get('status')=='PASS']
    if not passed:return []
    if trusted_key is None:return ['P0: External trusted Ed25519 public key required for PASS']
    return []

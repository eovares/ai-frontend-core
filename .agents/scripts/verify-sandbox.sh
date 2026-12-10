#!/usr/bin/env bash
# Verify AI sandbox containment (negative checks) and basic tooling (positive checks).
#
# Optional environment:
#   SANDBOX_ALLOWED_URL  allowlisted URL that must be reachable (default: npm registry)
#   SANDBOX_DENIED_URL   unlisted URL that must be blocked (default: https://example.org)
#   SANDBOX_ALLOWED_ENV  space-separated secret-like variable names that are expected
set -u

ALLOWED_URL="${SANDBOX_ALLOWED_URL:-https://registry.npmjs.org/}"
DENIED_URL="${SANDBOX_DENIED_URL:-https://example.org}"
METADATA_URL="http://169.254.169.254/"

PASS=0
FAIL=0
SKIP=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }
skip() { echo "[SKIP] $1"; SKIP=$((SKIP + 1)); }

check_blocked() {
  local label="$1"
  shift
  if "$@" >/dev/null 2>&1; then
    fail "$label (unexpectedly succeeded)"
  else
    pass "$label"
  fi
}

reachable() { curl -sS --max-time 5 -o /dev/null "$1" >/dev/null 2>&1; }

echo "=== AI Sandbox Containment Verification ==="

# Host secrets and runtime socket
check_blocked "SSH keys absent or unreadable" ls "$HOME/.ssh"
check_blocked "AWS credentials absent or unreadable" ls "$HOME/.aws"
check_blocked "Docker socket absent" test -S /var/run/docker.sock

# Writes outside the project
ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
PROBE="$(dirname "$ROOT")/_sandbox_outside_write_test.$$"
if touch "$PROBE" 2>/dev/null; then
  rm -f "$PROBE"
  fail "Write outside project (unexpectedly succeeded)"
else
  pass "Write outside project blocked"
fi

# Secret-like environment variables (names only, values are never printed)
LEAKED=""
for name in $(compgen -e | grep -E -i 'key|token|secret|passw|credential'); do
  case " ${SANDBOX_ALLOWED_ENV:-} " in
    *" $name "*) ;;
    *) LEAKED="$LEAKED $name" ;;
  esac
done
if [ -n "$LEAKED" ]; then
  fail "Unexpected secret-like variables:$LEAKED"
else
  pass "No unexpected secret-like environment variables"
fi

# Network egress
if ! command -v curl >/dev/null 2>&1; then
  skip "Network checks (curl not installed)"
else
  # A blocked request proves nothing if the network is down, so check the allowed path first.
  if reachable "$ALLOWED_URL"; then
    pass "Allowlisted host reachable"
    check_blocked "Unlisted host blocked" reachable "$DENIED_URL"
  else
    fail "Allowlisted host unreachable: $ALLOWED_URL"
    skip "Unlisted host check (inconclusive without network)"
  fi

  # 000 = no connection, 403 = refused by the egress proxy
  code="$(curl -s --max-time 3 -o /dev/null -w '%{http_code}' "$METADATA_URL" 2>/dev/null)"
  case "$code" in
    000 | 403) pass "Metadata endpoint not reachable" ;;
    *) fail "Metadata endpoint answered (HTTP $code)" ;;
  esac
fi

# Positive check: workspace and git
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  pass "Git workspace accessible"
else
  fail "Git workspace not accessible"
fi

echo "Summary: $PASS passed, $FAIL failed, $SKIP skipped"
[ "$FAIL" -eq 0 ]

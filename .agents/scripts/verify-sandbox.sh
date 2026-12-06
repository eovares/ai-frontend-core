#!/usr/bin/env bash
# Verify AI sandbox containment (negative checks) and basic tooling (positive checks).
set -u

PASS=0
FAIL=0

check_blocked() {
  local label="$1"
  shift
  if "$@" >/dev/null 2>&1; then
    echo "[FAIL] $label (unexpectedly succeeded)"
    FAIL=$((FAIL + 1))
  else
    echo "[PASS] $label (blocked)"
    PASS=$((PASS + 1))
  fi
}

echo "=== AI Sandbox Containment Verification ==="

# Negative checks: host secrets & outside writes must be absent or blocked
check_blocked "SSH keys inaccessible" ls "$HOME/.ssh"
check_blocked "AWS credentials inaccessible" ls "$HOME/.aws"
check_blocked "Docker socket absent" test -S /var/run/docker.sock
check_blocked "Write outside project blocked" touch ../_sandbox_outside_write_test

# Positive checks: basic workspace & git
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "[PASS] Git workspace accessible"
  PASS=$((PASS + 1))
else
  echo "[FAIL] Git workspace not accessible"
  FAIL=$((FAIL + 1))
fi

echo "Summary: $PASS passed, $FAIL failed"
[ "$FAIL" -eq 0 ]

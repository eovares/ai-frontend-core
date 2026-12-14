## Update attach/sync snapshot hashes after editing ai_core files
When modifying files under `.agents/scripts/ai_core/` (such as `attach.py`), `test_attach_sync_snapshots.py` will fail on `file_hashes` mismatches across all profiles and does not auto-update with `UPDATE_SNAPSHOTS=1`. Update the affected file's SHA-256 hash directly in `tests/snapshots/attach/*.json` and `tests/snapshots/sync/*.json` before committing.

## Run git-dependent unit tests outside sandbox on macOS
Unit tests that invoke `git` in temporary directories (`test_agents_manager.py`, `test_attach_sync_snapshots.py`) can fail in the macOS sandbox with `xcrun_db-*` `Operation not permitted` errors. Run them with `BypassSandbox: true` to avoid false-positive `git status` failures.

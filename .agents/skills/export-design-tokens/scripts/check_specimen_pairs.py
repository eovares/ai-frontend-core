"""S6 / S15: contrast check for every Specimen cell (V-6).

Runs the generator (which builds every cell), then reports:
- text cells below 4.5:1 and non-text cells below 3:1 (disabled controls are exempt)
- tokens that a cell needs but the resolved set does not have
Exit status 1 when anything fails.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import gen_components
import instances
bad = list(instances.FAILS)
for mode, where, tok in sorted(set(instances.MISSING)):
    bad.append(('missing token', mode, where, tok))
for b in bad:
    print('FAIL', b)
print('checked cells; failures:', len(bad))
sys.exit(1 if bad else 0)

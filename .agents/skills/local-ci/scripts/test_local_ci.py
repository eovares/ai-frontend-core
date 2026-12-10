import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

sys.path.insert(0, os.path.dirname(__file__))
import local_ci  # noqa: E402

WORKFLOW = """name: CI
on:
  push:
    branches: [main]
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm ci
        env:
          TOKEN: ${{ secrets.GITHUB_TOKEN }}
      - name: Lint
        run: npm run lint
      - name: Browsers
        run: npx playwright install --with-deps chromium
      - name: Two lines
        run: |
          echo one
          echo two
      - name: Publish
        run: npm publish
      - run: npm test
"""


class LocalCiTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.makedirs(os.path.join(self.tmp.name, '.github', 'workflows'))
        with open(os.path.join(self.tmp.name, '.github', 'workflows', 'ci.yml'), 'w') as fh:
            fh.write(WORKFLOW)
        self.calls, self.fail_on = [], None
        self._execute = local_ci.execute
        local_ci.execute = self.fake

    def tearDown(self):
        local_ci.execute = self._execute
        self.tmp.cleanup()

    def fake(self, command, cwd):
        self.calls.append(command)
        return 1 if self.fail_on and self.fail_on in command else 0

    def main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = local_ci.main(['--root', self.tmp.name, *argv])
        return code, out.getvalue(), err.getvalue()

    def test_parses_run_steps_in_order(self):
        commands = [c for _, _, c in local_ci.parse_steps(WORKFLOW)]
        self.assertEqual(commands, ['npm ci', 'npm run lint', 'npx playwright install --with-deps chromium',
                                    'echo one\necho two', 'npm publish', 'npm test'])

    def test_dry_run_executes_nothing(self):
        code, out, _ = self.main()
        self.assertEqual(code, 0)
        self.assertEqual(self.calls, [])
        self.assertIn('PLAN', out)

    def test_run_skips_publish_and_system_installs(self):
        code, out, _ = self.main('--run')
        self.assertEqual(code, 0)
        self.assertEqual(self.calls, ['npm ci', 'npm run lint', 'echo one\necho two', 'npm test'])
        self.assertIn('publishes or pushes', out)
        self.assertIn('installs system software', out)

    def test_stops_after_first_failure(self):
        self.fail_on = 'lint'
        code, out, _ = self.main('--run')
        self.assertEqual(code, 1)
        self.assertEqual(self.calls, ['npm ci', 'npm run lint'])
        self.assertIn('NOT RUN', out)

    def test_keep_going_runs_the_rest(self):
        self.fail_on = 'lint'
        code, _, _ = self.main('--run', '--keep-going')
        self.assertEqual(code, 1)
        self.assertIn('npm test', self.calls)

    def test_only_filters_steps(self):
        self.main('--run', '--only', 'Lint')
        self.assertEqual(self.calls, ['npm run lint'])

    def test_missing_workflow_is_an_error(self):
        code, _, err = self.main('--workflow', 'nope.yml')
        self.assertEqual(code, 2)
        self.assertIn('no workflow', err)


if __name__ == '__main__':
    unittest.main()

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

sys.path.insert(0, os.path.dirname(__file__))
import repo_bridge as rb  # noqa: E402


class FakeGh:
    def __init__(self, responses=None):
        self.calls = []
        self.responses = responses or {}

    def __call__(self, cmd):
        self.calls.append(cmd)
        for key, value in self.responses.items():
            if key in ' '.join(cmd):
                return value
        return ''


class BridgeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cfg = os.path.join(self.tmp.name, 'repo-bridge.json')
        self.write_cfg({'repo': 'acme/components', 'role': 'components',
                        'pairs': [{'repo': 'acme/tokens', 'role': 'tokens'}]})
        self.gh = FakeGh({'contents/openspec/specs': json.dumps(
            [{'name': 'button-tokens', 'type': 'dir'}, {'name': 'README.md', 'type': 'file'}])})
        self._run = rb.run
        rb.run = self.gh

    def tearDown(self):
        rb.run = self._run
        self.tmp.cleanup()

    def write_cfg(self, data):
        with open(self.cfg, 'w') as fh:
            json.dump(data, fh)

    def main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = rb.main(['--config', self.cfg, *argv])
        return code, out.getvalue(), err.getvalue()

    REQUEST = ['create', 'token-request', '--title', 'Pressed state', '--level', 'Ion (state, status or variant)',
               '--operation', 'CREATE: new token or variant', '--tokens', 'button.pressed',
               '--reason', 'Missing', '--criteria', 'AC1: exists', '--track', 'openspec']

    def test_create_is_dry_run_without_yes(self):
        code, out, _ = self.main(*self.REQUEST)
        self.assertEqual(code, 0)
        self.assertIn('DRY RUN', out)
        self.assertEqual(self.gh.calls, [])

    def test_create_sends_to_tokens_repo_with_form_headings(self):
        code, _, err = self.main(*self.REQUEST, '--yes')
        self.assertEqual(code, 0, err)
        cmd = self.gh.calls[-1]
        self.assertEqual(cmd[:5], ['gh', 'issue', 'create', '-R', 'acme/tokens'])
        self.assertIn('[token] Pressed state', cmd)
        body = cmd[cmd.index('--body') + 1]
        for heading in ('### Atomic level', '### Token ids', '### Acceptance criteria', '### Proposed spec track'):
            self.assertIn(heading, body)
        self.assertIn('OpenSpec (behaviour or contract)', body)
        self.assertIn('acme/components', body)
        self.assertNotIn('### Capability', body)
        self.assertEqual(cmd[cmd.index('--label') + 1], 'token-request')

    def test_missing_required_fields_fail(self):
        code, _, err = self.main('create', 'token-request', '--title', 'x', '--reason', 'y', '--yes')
        self.assertEqual(code, 1)
        self.assertIn('Missing fields', err)
        self.assertIn('Token ids', err)
        self.assertEqual(self.gh.calls, [])

    def test_tokens_repo_cannot_send_token_request_to_itself(self):
        self.write_cfg({'repo': 'acme/tokens', 'role': 'tokens',
                        'pairs': [{'repo': 'acme/components', 'role': 'components'}]})
        code, _, err = self.main(*self.REQUEST, '--yes')
        self.assertEqual(code, 1)
        self.assertIn('send this kind from its pair', err)

    def test_deprecate_is_breaking_with_migration(self):
        code, _, err = self.main('deprecate', '--title', 'Old token', '--level', 'Subatomic (token)',
                                 '--tokens', 'color.old', '--reason', 'Unused', '--migration', 'Use color.new',
                                 '--criteria', 'AC1: deprecated', '--track', 'openspec', '--yes')
        self.assertEqual(code, 0, err)
        cmd = self.gh.calls[-1]
        labels = [cmd[i + 1] for i, c in enumerate(cmd) if c == '--label']
        self.assertEqual(labels, ['token-request', 'breaking'])
        body = cmd[cmd.index('--body') + 1]
        self.assertIn('DELETE: deprecate a token', body)
        self.assertIn('Migration: Use color.new', body)
        self.assertIn('- [X]', body)

    def test_accepted_label_is_refused(self):
        rb.KINDS['feedback']['label'] = 'accepted'
        try:
            code, _, err = self.main('feedback', '--title', 't', '--level', 'Atom', '--reason', 'r',
                                     '--criteria', 'AC1', '--track', 'lite', '--yes')
        finally:
            rb.KINDS['feedback']['label'] = 'feedback'
        self.assertEqual(code, 1)
        self.assertIn('reserved for the owner', err)

    def test_get_spec_reads_raw_file_from_pair(self):
        code, _, _ = self.main('get', 'spec', 'button-tokens', '--git-ref', 'main')
        self.assertEqual(code, 0)
        self.assertEqual(self.gh.calls[-1], ['gh', 'api', '-H', 'Accept: application/vnd.github.raw',
                                             'repos/acme/tokens/contents/openspec/specs/button-tokens/spec.md?ref=main'])

    def test_get_specs_lists_capability_folders_only(self):
        code, out, _ = self.main('get', 'specs')
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), 'button-tokens')

    def test_get_stories_lists_story_files_from_the_tree(self):
        tree = {'truncated': False, 'tree': [
            {'path': 'src/button/button.stories.ts', 'type': 'blob'},
            {'path': 'src/button/button.ts', 'type': 'blob'},
            {'path': 'src/card/card.stories.ts', 'type': 'blob'},
            {'path': 'src/card.stories.ts', 'type': 'tree'}]}
        self.gh.responses['git/trees'] = json.dumps(tree)
        code, out, _ = self.main('get', 'stories')
        self.assertEqual(code, 0)
        self.assertEqual(out.split(), ['src/button/button.stories.ts', 'src/card/card.stories.ts'])
        self.assertTrue(any('git/trees/HEAD?recursive=1' in ' '.join(c) for c in self.gh.calls))

    def test_get_stories_warns_when_the_tree_is_truncated(self):
        self.gh.responses['git/trees'] = json.dumps({'truncated': True, 'tree': []})
        code, _, err = self.main('get', 'stories')
        self.assertEqual(code, 0)
        self.assertIn('truncated', err)

    def test_get_tokens_lists_names_types_and_values(self):
        self.gh.responses['git/trees'] = json.dumps({'truncated': False, 'tree': [
            {'path': 'tokens/semantic/color.json', 'type': 'blob'}]})
        self.gh.responses['contents/tokens/semantic/color.json'] = json.dumps({'color': {
            '$type': 'color',
            'text': {'default': {'$value': '#000000'}},
            'link': {'$value': '{color.text.default}'}}})
        code, out, _ = self.main('get', 'tokens')
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines(), [
            'color.text.default\tcolor\t#000000',
            'color.link\tcolor\t{color.text.default}'])

    def test_get_tokens_reads_only_json_under_tokens(self):
        self.gh.responses['git/trees'] = json.dumps({'truncated': False, 'tree': [
            {'path': 'tokens/base/space.json', 'type': 'blob'},
            {'path': 'tokens/base/README.md', 'type': 'blob'},
            {'path': 'config/brands.json', 'type': 'blob'}]})
        self.gh.responses['contents/tokens/base/space.json'] = json.dumps(
            {'space': {'1': {'$type': 'dimension', '$value': {'value': 4, 'unit': 'px'}}}})
        code, out, _ = self.main('get', 'tokens')
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), 'space.1\tdimension\t{"unit":"px","value":4}')
        fetched = [' '.join(c) for c in self.gh.calls if 'contents/' in ' '.join(c)]
        self.assertEqual(len(fetched), 1)
        self.assertIn('contents/tokens/base/space.json?ref=HEAD', fetched[0])

    def test_get_tokens_inherits_type_and_reads_root(self):
        doc = {'size': {'$type': 'dimension', 'button': {
            '$root': {'$value': '40px'}, 'small': {'$value': '32px'}}}}
        self.assertEqual(rb.list_tokens(doc), [
            'size.button\tdimension\t40px',
            'size.button.small\tdimension\t32px'])

    def test_get_tokens_warns_when_the_tree_is_truncated(self):
        self.gh.responses['git/trees'] = json.dumps({'truncated': True, 'tree': []})
        code, _, err = self.main('get', 'tokens')
        self.assertEqual(code, 0)
        self.assertIn('truncated', err)

    def test_get_issues_passes_labels(self):
        self.main('get', 'issues', '--label', 'token-request', '--state', 'all')
        cmd = self.gh.calls[-1]
        self.assertIn('acme/tokens', cmd)
        self.assertEqual(cmd[cmd.index('--label') + 1], 'token-request')
        self.assertEqual(cmd[cmd.index('--state') + 1], 'all')

    def test_update_comments_on_pair_issue(self):
        code, _, _ = self.main('update', '7', '--comment', 'Released in 1.2.0', '--yes')
        self.assertEqual(code, 0)
        self.assertEqual(self.gh.calls[-1], ['gh', 'issue', 'comment', '7', '-R', 'acme/tokens',
                                             '--body', 'Released in 1.2.0'])

    def test_several_pairs_need_pair_flag(self):
        self.write_cfg({'repo': 'acme/tokens', 'role': 'tokens', 'pairs': [
            {'repo': 'acme/web', 'role': 'components'}, {'repo': 'acme/ios', 'role': 'components'}]})
        code, _, err = self.main('get', 'issues')
        self.assertEqual(code, 1)
        self.assertIn('--pair', err)
        code, _, _ = self.main('--pair', 'acme/ios', 'get', 'issues')
        self.assertEqual(code, 0)
        self.assertIn('acme/ios', self.gh.calls[-1])

    def test_missing_config_fails_clearly(self):
        os.remove(self.cfg)
        code, _, err = self.main('get', 'specs')
        self.assertEqual(code, 1)
        self.assertIn('No config', err)

    def test_not_found_has_a_clear_message(self):
        def missing(cmd):
            raise rb.BridgeError('gh api failed: gh: Not Found (HTTP 404)')
        rb.run = missing
        code, _, err = self.main('get', 'specs')
        self.assertEqual(code, 1)
        self.assertIn('not pushed to the default branch', err)


if __name__ == '__main__':
    unittest.main()

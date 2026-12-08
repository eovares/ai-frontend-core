"""Markup checks for the generated example pages (assets/examples/), standard library only.

Covers the rules that html-validate reported on the component pages: duplicate ids, header cells
without a scope, trailing whitespace, and presentation roles on styled containers. Inline styles
are not checked here: they are the generator's current output (see the open decision in
decisions.md, A11-m).
"""
import os
import re
import unittest
from collections import Counter
from html.parser import HTMLParser

EXAMPLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'examples')


class _Markup(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.th_without_scope = 0
        self.presentation_containers = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'th' and not a.get('scope'):
            self.th_without_scope += 1
        if tag == 'div' and a.get('role') == 'presentation':
            self.presentation_containers += 1


def _pages():
    return sorted(
        name for name in os.listdir(EXAMPLES)
        if name.endswith('.html') and (name.startswith('component-') or name.startswith('divider-'))
    )


def _read(name):
    with open(os.path.join(EXAMPLES, name), encoding='utf-8') as f:
        return f.read()


class TemplateMarkupTest(unittest.TestCase):
    def test_should_have_no_duplicate_ids_when_rendering_each_component_page(self):
        # Arrange
        pages = _pages()
        self.assertTrue(pages, 'no component pages found in assets/examples')

        # Act
        duplicates = {}
        for name in pages:
            parser = _Markup()
            parser.feed(_read(name))
            dup = [i for i, n in Counter(parser.ids).items() if n > 1]
            if dup:
                duplicates[name] = dup

        # Assert
        self.assertEqual(duplicates, {})

    def test_should_scope_every_header_cell_when_rendering_each_component_page(self):
        # Arrange
        pages = _pages()

        # Act
        missing = {}
        for name in pages:
            parser = _Markup()
            parser.feed(_read(name))
            if parser.th_without_scope:
                missing[name] = parser.th_without_scope

        # Assert
        self.assertEqual(missing, {})

    def test_should_have_no_trailing_whitespace_when_rendering_each_component_page(self):
        # Arrange
        pages = _pages()

        # Act
        offending = {}
        for name in pages:
            lines = [i + 1 for i, line in enumerate(_read(name).split('\n')) if line != line.rstrip()]
            if lines:
                offending[name] = lines[:5]

        # Assert
        self.assertEqual(offending, {})

    def test_should_not_set_presentation_role_on_styled_containers_when_rendering_each_component_page(self):
        # Arrange
        pages = _pages()

        # Act
        found = {}
        for name in pages:
            parser = _Markup()
            parser.feed(_read(name))
            if parser.presentation_containers:
                found[name] = parser.presentation_containers

        # Assert
        self.assertEqual(found, {})


if __name__ == '__main__':
    unittest.main()

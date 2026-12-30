import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from proposal_check import RULES, analyze, main


class ProposalCheckTests(unittest.TestCase):
    def setUp(self):
        self.complete = '\n'.join('# ' + {
            'solution': 'Technical approach',
            'experience': 'Preparation and contributions',
        }.get(key, key.title()) for key, _, _ in RULES) + '\n'
        self.complete += '\nWeek 1: study code. Week 2: tests. Week 3: review.\n'
        self.complete += '[Idea](https://example.org/idea)\n' + ('Precise scope, tests and links. ' * 16)

    def test_full_headings_and_evidence(self):
        result = analyze(self.complete)
        self.assertEqual(result['missing'], [])
        self.assertEqual(result['warnings'], [])
        self.assertEqual(len(result['covered']), len(RULES))

    def test_empty_is_incomplete(self):
        result = analyze('')
        self.assertEqual(len(result['missing']), len(RULES))
        self.assertTrue(result['warnings'])

    def test_prose_does_not_substitute_for_headings(self):
        result = analyze('The problem and timeline are here, and there are tests.')
        self.assertEqual(len(result['missing']), len(RULES))

    def test_heading_variants(self):
        self.assertIn('problem', analyze('## Motivation\n')['covered'])
        self.assertIn('solution', analyze('## Architecture\n')['covered'])
        self.assertIn('risks', analyze('## Contingencies\n')['covered'])

    def test_missing_evidence_links(self):
        result = analyze(self.complete.replace('[Idea](https://example.org/idea)', 'Idea'))
        self.assertTrue(any('evidence links' in w for w in result['warnings']))

    def test_week_milestones_required(self):
        result = analyze(self.complete.replace('Week 1:', 'Stage one:')
                          .replace('Week 2:', 'Stage two:')
                          .replace('Week 3:', 'Stage three:'))
        self.assertTrue(any('week milestones' in w for w in result['warnings']))

    def test_todo_placeholder(self):
        result = analyze(self.complete + '\nTODO: verify scope\n')
        self.assertTrue(any('placeholders' in w for w in result['warnings']))

    def test_does_not_claim_acceptance(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / 'outline.md'
            p.write_text(self.complete, encoding='utf-8')
            output = io.StringIO()
            with redirect_stdout(output):
                self.assertEqual(main([str(p)]), 0)
            self.assertIn('human and mentor review still required', output.getvalue())

    def test_exits_nonzero_when_draft_incomplete(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / 'outline.md'
            p.write_text('# Problem\nTBD\n', encoding='utf-8')
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main([str(p)]), 1)

    def test_network_free_determinism(self):
        self.assertEqual(analyze(self.complete), analyze(self.complete))


if __name__ == '__main__':
    unittest.main()

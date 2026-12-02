"""Cross-skill profile snapshot stays synchronized; generic evidence schemas stay unchanged."""
from pathlib import Path
import json
import unittest
ROOT = Path(__file__).resolve().parents[1]
class HuixinBaseline(unittest.TestCase):
    def test_portable_baseline_and_pc_scope(self):
        baseline = json.loads((ROOT / 'references/huixin-baseline.json').read_text())
        self.assertEqual(baseline['viewports'][0], [1600, 900])
        self.assertEqual(baseline['browserZoom'], 1)
        self.assertEqual(baseline['externalDemoPresentationScale'], .8)
        self.assertEqual(baseline['framework']['control-md'], '40px')

    def test_design_snapshot_matches_when_sibling_is_available(self):
        design = ROOT / 'assets/baseline'
        if not design.exists():
            self.skipTest('Included token snapshot missing')
        baseline = json.loads((ROOT / 'references/huixin-baseline.json').read_text())
        self.assertEqual(baseline['framework'], json.loads((design / 'framework.tokens.json').read_text())['common'])
        self.assertEqual(baseline['modes'], json.loads((design / 'theme.tokens.json').read_text())['modes'])

    def test_visual_rules_are_not_execution_results(self):
        rules = json.loads((ROOT / 'references/huixin-rules.json').read_text())['rules']
        ids = [r['id'] for r in rules]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(any(r['layer'] == 'theme' for r in rules))
        self.assertTrue(all(r['execution'] == 'NOT_RUN_UNTIL_BOUND_TO_INSTANCE' for r in rules))

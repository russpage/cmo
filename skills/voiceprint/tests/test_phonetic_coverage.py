import importlib.util
import json
import tempfile
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('phonetic_coverage', ROOT/'tools/phonetic_coverage.py')
pc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)
LEX = {'cat': [['K', 'AE1', 'T']], 'dog': [['D', 'AO1', 'G']], 'cot': [['K', 'AA1', 'T']], 'a': [['AH0'], ['EY1']]}


def grid(intervals, name='phones'):
    return 'File type = "ooTextFile"\nObject class = "TextGrid"\nitem []:\n    item [1]:\n        class = "IntervalTier"\n        name = "'+name+'"\n' + ''.join(f'        intervals [{i}]:\n            xmin = {a}\n            xmax = {b}\n            text = "{p}"\n' for i,(a,b,p) in enumerate(intervals, 1))


class CoverageTests(unittest.TestCase):
    def test_sentence_and_unknown_boundaries(self):
        segments, oov = pc.predict('# Header\n[Skip this.] Cat. dog unknown cat', LEX)
        self.assertEqual(segments, [['K','AE','T'],['D','AO','G'],['K','AE','T']])
        self.assertEqual(oov, {'unknown': 1})
        self.assertNotIn(('T','D'), pc.counts(segments)[2])
        self.assertNotIn(('G','K'), pc.counts(segments)[2])

    def test_alternatives_and_stress(self):
        self.assertEqual(pc.predict('a', LEX)[0], [['AH']])

    def test_merger(self):
        s, _ = pc.predict('cot dog', LEX, {'AO': 'AA'})
        self.assertNotIn(('AO',), pc.counts(s)[1])
        self.assertEqual(pc.counts(s)[1][('AA',)], 2)
        self.assertEqual(len(pc.target_counts('cot dog', LEX, {'AO':'AA'})[1]), 38)

    def test_target_unknown_rejected(self):
        with self.assertRaises(ValueError): pc.target_counts('unknown', LEX, {})

    def test_adapt_marginal_gain_and_budget(self):
        obs = pc.counts(pc.predict('cat', LEX)[0]); target = pc.target_counts('cat. dog. cot.', LEX, {})
        chosen = pc.adaptive(obs, target, ['cat', 'dog', 'cot', 'unknown'], LEX, {}, 1)
        self.assertEqual([x['text'] for x in chosen], ['dog'])
        self.assertEqual(chosen[0]['predicted_new']['1'], ['AO','D','G'])
        self.assertEqual(pc.adaptive(obs, target, ['dog'], LEX, {}, 0), [])

    def test_default_dictionary_master(self):
        lex = pc.load_lexicon()
        script = (ROOT/'scripts/american-english.md').read_text()
        s, oov = pc.predict(script, lex)
        target = pc.target_counts((ROOT/'phonetics/target.txt').read_text(), lex, {})
        self.assertFalse(oov)
        self.assertEqual(pc.report(pc.counts(s), target)['phonemes']['covered'], 39)

    def test_lexicon_and_invalid_merges(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'lex.txt'; p.write_text(';;; comment\nCAT K AE1 T\nCAT(2) K AH0 T\n')
            self.assertEqual(len(pc.load_lexicon(p)['cat']), 2)
            p.write_text(json.dumps({'AA':'AO','AO':'AA'}))
            with self.assertRaises(ValueError): pc.load_merges(p)


class AlignmentTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)/'test.TextGrid'

    def test_silence_gap_and_excluded(self):
        self.path.write_text(grid([(0,.1,'K'),(.1,.2,'AE1'),(.2,.3,'spn'),(.3,.4,'D'),(.6,.7,'AO1')]))
        segments, excluded = pc.textgrid_segments(self.path, {'AO':'AA'})
        self.assertEqual(segments, [['K','AE'],['D'],['AA']])
        self.assertEqual(excluded, {'spn':1})

    def test_invalid_intervals_and_unknown_alphabet(self):
        for intervals in [[(0,.2,'K'),(.1,.3,'T')], [(0,.2,'ɪ')], [(0,.2,'sil')]]:
            self.path.write_text(grid(intervals))
            with self.assertRaises(ValueError): pc.textgrid_segments(self.path)

    def test_named_tier(self):
        self.path.write_text(grid([(0,.2,'K')], 'speaker - phones'))
        with self.assertRaises(ValueError): pc.textgrid_segments(self.path)
        self.assertEqual(pc.textgrid_segments(self.path, tier='speaker - phones')[0], [['K']])

    def test_observed_and_adapt_cli(self):
        self.path.write_text(grid([(0,.1,'K'),(.1,.2,'AE1'),(.2,.3,'T')]))
        for command in ('observed', 'adapt'):
            args = [sys.executable, str(ROOT/'tools/phonetic_coverage.py'), command, str(self.path)]
            if command == 'adapt': args.extend(['--budget','20'])
            result = json.loads(subprocess.check_output(args, text=True))
            self.assertEqual(result['evidence'], 'forced_alignment_estimate')
            self.assertEqual(result['coverage']['phonemes']['covered'], 3)
            if command == 'adapt':
                self.assertTrue(result['supplemental_prompts'])
                self.assertLessEqual(sum(x['words'] for x in result['supplemental_prompts']), 20)

    def test_benchmark_cli(self):
        result = json.loads(subprocess.check_output([sys.executable, str(ROOT/'tools/benchmark.py'), '--budget', '80'], text=True))
        self.assertEqual(result['master']['optimization_target']['phonemes']['covered'], 39)
        self.assertLessEqual(result['greedy']['added_words'], 80)
        self.assertGreater(result['greedy']['optimization_target']['triphones']['covered'], result['master']['optimization_target']['triphones']['covered'])

    def test_mfa_call_contract(self):
        audio = self.path.with_suffix('.wav'); audio.touch()
        transcript = self.path.with_suffix('.txt'); transcript.write_text('cat')
        def fake_run(args, check):
            self.assertTrue(check)
            self.assertEqual(args[:2], ['mfa','align_one'])
            self.assertEqual(args[4:6], ['dict','model'])
            Path(args[6]).write_text(grid([(0,.1,'K'),(.1,.2,'AE1'),(.2,.3,'T')]))
        with patch.object(pc.subprocess, 'run', side_effect=fake_run):
            pc.align_one(audio, transcript, 'dict', 'model', self.path)
        self.assertTrue(self.path.exists())
        with self.assertRaises(ValueError): pc.align_one(audio, transcript, 'dict', 'model', self.path)


if __name__ == '__main__': unittest.main()

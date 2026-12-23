"""Standard-library tests for the local diagnostics."""
import importlib.util
import struct
import tempfile
import unittest
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class InventoryTests(unittest.TestCase):
    def test_counts_words_and_orthographic_probes(self):
        data = load("text_inventory").inspect("The sheep chose the path.")
        self.assertEqual(data["word_count"], 5)
        self.assertGreater(data["orthographic_probes"]["sh"], 0)

    def test_no_phone_claim(self):
        data = load("text_inventory").inspect("Though through thought")
        self.assertIn("orthographic_probes", data)
        self.assertNotIn("phonemes", data)


class WaveTests(unittest.TestCase):
    def test_pcm16(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.wav"
            with wave.open(str(path), "wb") as f:
                f.setnchannels(1)
                f.setsampwidth(2)
                f.setframerate(8000)
                f.writeframes(struct.pack("<" + "h" * 8000, *([8192] * 8000)))
            stats = load("recording_check").analyze(path)
            self.assertAlmostEqual(stats["seconds"], 1.0)
            self.assertEqual(stats["channels"], 1)
            self.assertAlmostEqual(stats["rms_dbfs"], -12.04, delta=0.1)
            self.assertEqual(stats["clipped_sample_pct"], 0)

    def test_empty_wave(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "empty.wav"
            with wave.open(str(path), "wb") as f:
                f.setnchannels(1)
                f.setsampwidth(2)
                f.setframerate(8000)
                f.writeframes(b"")
            with self.assertRaises(ValueError):
                load("recording_check").analyze(path)


if __name__ == "__main__":
    unittest.main()

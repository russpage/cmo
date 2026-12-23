#!/usr/bin/env python3
"""Local basic diagnostics for uncompressed integer PCM WAV recordings."""
import argparse
import math
import struct
import wave
from pathlib import Path


def decode_samples(frames, sample_width):
    if sample_width == 1:
        return [(v - 128) / 128.0 for v in frames]
    if sample_width == 2:
        n = len(frames) // 2
        return [v / 32768.0 for v in struct.unpack("<" + "h" * n, frames)]
    if sample_width == 3:
        out = []
        for i in range(0, len(frames), 3):
            sample = int.from_bytes(frames[i:i + 3], "little", signed=True)
            out.append(sample / 8388608.0)
        return out
    if sample_width == 4:
        n = len(frames) // 4
        return [v / 2147483648.0 for v in struct.unpack("<" + "i" * n, frames)]
    raise ValueError("Only 8/16/24/32-bit integer PCM supported")


def analyze(path):
    with wave.open(str(path), "rb") as wav:
        if wav.getcomptype() != "NONE":
            raise ValueError("Only uncompressed PCM WAV supported")
        channels, rate, width = wav.getnchannels(), wav.getframerate(), wav.getsampwidth()
        frame_count = wav.getnframes()
        if frame_count == 0:
            raise ValueError("Empty WAV")
        total_samples = count_quiet = count_clipped = 0
        sum_squares = peak = 0.0
        while True:
            chunk = wav.readframes(8192)
            if not chunk:
                break
            samples = decode_samples(chunk, width)
            total_samples += len(samples)
            count_quiet += sum(abs(v) < 0.00316 for v in samples)  # approx -50 dBFS sample magnitude
            count_clipped += sum(abs(v) >= 0.999 for v in samples)
            sum_squares += sum(v * v for v in samples)
            peak = max(peak, max(abs(v) for v in samples))
    rms = math.sqrt(sum_squares / total_samples)
    return {
        "seconds": frame_count / rate, "rate": rate, "channels": channels, "bits": width * 8,
        "peak_dbfs": 20 * math.log10(peak) if peak else float("-inf"),
        "rms_dbfs": 20 * math.log10(rms) if rms else float("-inf"),
        "clipped_sample_pct": 100 * count_clipped / total_samples,
        "quiet_sample_pct": 100 * count_quiet / total_samples,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("recording", type=Path)
    a = p.parse_args()
    try:
        stats = analyze(a.recording)
    except (ValueError, wave.Error, OSError) as exc:
        p.error(str(exc))
    for key, value in stats.items():
        print(f"{key}: {value:.2f}" if isinstance(value, float) else f"{key}: {value}")
    if stats["clipped_sample_pct"] > 0.01:
        print("Warning: possible sample clipping; reduce gain and re-record.")
    if stats["peak_dbfs"] < -25:
        print("Note: very low peak level; verify mic placement and recording gain.")
    print("Note: quiet-sample percentage is not a speech/silence segmentation metric.")


if __name__ == "__main__":
    main()

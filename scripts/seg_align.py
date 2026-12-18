"""Sentence alignment of a part: the reader can show each row as sentence pairs, the Hebrew beside the
English that translates it. The code is in the build kit (openseforim/kit, module oskit.seg: its first lines
describe the commands, the file data/seg/part-NN.align.txt and the settings).

  py -3.13 -I scripts/seg_align.py dump NN | check NN | apply NN | refjobs NN | refapply NN

This reader: a Hebrew piece also ends at a colon; a footnote call or a page mark after a Hebrew stop is skipped
and the cut comes after it; only a dash after a sentence end begins a piece. A pair of more than 120 English
words is a job for refjobs, also in a row that has no alignment yet.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).parent))
import build_site as B  # noqa: E402
from oskit import seg  # noqa: E402


class Align(seg.Aligner):
    DASH = "sentence"
    STOPS_SRC = ".?!:"
    SRC_TOKENS_AFTER_STOP = True
    WORDS = 120
    REFJOBS_ALL_ROWS = True


A = Align(ROOT, B)

if __name__ == "__main__":
    A.cli()

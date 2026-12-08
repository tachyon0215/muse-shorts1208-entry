#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Best AI Shorts Formula": within the 280-character
gate it still names all three locks - an exact 0-2s hook applied to the
example Short, a word-by-word caption system with highlight rules, a timed
retention beat map ending on tomorrow's question - plus the tool chain.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path
LINE = "Hook 0-2s: 06:00 alarm, balance moved; line 'It traded while I slept - what at 3am?' Captions: word-by-word, bold white, highlight numbers yellow, lower third. Beats: 8s 02:00 act, 16s 03:30/05:00, 24s error, 30s balance + tomorrow's question. Tools: CapCut, TTS 1x, 1080x1920."
TEXT = LINE + "\n"
def validate(text: str) -> None:
    if not (1 <= len(text.rstrip("\n")) <= 280):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.rstrip("\n"):
        raise ValueError("entry must be one line")
def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
if __name__ == "__main__":
    main()

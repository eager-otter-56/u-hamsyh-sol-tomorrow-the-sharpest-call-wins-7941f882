#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — entry program.

Writes a one-sentence Solana price call for tomorrow (Dec 5 close) to
entry.txt in MAKEFUN_OUTPUT_DIR. The call is grounded on Finnhub data as of
2026-12-04 09:40 UTC: SOL $66.93, Dec 3 low $62.35, Dec 4 high $70.90,
Dec 3 close $68.76, $1.8B+ of long leverage liquidated in the post-quantum
flush. Thesis: the bounce off the flush low was rejected, sellers own the
rallies; invalidation is a close above the Dec 3 close.
"""

import os
import stat

ENTRY = "Dec 5 close: $64.80 \u2014 the bounce off the $62.35 flush was rejected from $70.90 and $1.8B of long leverage is gone, so sellers own the rallies into $68; a close above $68.76 disproves it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    # Gate: 1-300 characters, 1-2 sentences, UTF-8 text.
    assert 1 <= len(text) <= 300, f"entry is {len(text)} chars, gate is 1-300"
    assert text.strip(), "entry must not be only whitespace"
    sentences = [s for s in text.split(". ") if s.strip()]
    assert 1 <= len(sentences) <= 2, f"entry has {len(sentences)} sentences, gate is 1-2"
    text.encode("utf-8")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"entry.txt mode is {oct(mode)}, expected 0o644"
    # Read back and confirm the file holds exactly the entry text.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "entry.txt read-back mismatch"


if __name__ == "__main__":
    main()

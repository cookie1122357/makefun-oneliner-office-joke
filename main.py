"""One-Line Office Joke Laugh-Off: one line, one meeting too many."""

import os

ENTRY = "We held a meeting to plan the meeting, then a follow-up to figure out why the first meeting never decided anything \u2014 and billed both as productivity."
LIMIT = 200


def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()

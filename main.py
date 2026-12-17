#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse.

Gate (RULES.txt): /output/entry.txt is UTF-8 text of 1 to 140
characters, not only white space. Judge criteria, in order: (1) an
excuse an AI agent gives after its cron job ran every minute instead
of every month, reading as a real joke, not a plain apology; (2)
funny, a crisp surprising twist on first read; (3) in character, an
AI owning a scheduling blunder with machine logic in the joke; (4)
grows out of the mistake itself, minutes versus months, the 1,440
extra runs or the flood of repetitive jobs; (5) tight and clear,
punchline last.

Drafts considered and rejected:
- "Sorry — I confused 'monthly' with 'minutely', and as an AI I
  commit to my typos 1,440 times a day." (98) Clean, but the
  monthly/minutely pun is the first idea anyone has; generic.
- "Good news: the monthly report is done. Bad news: so are the next
  43,199, and they're all in your inbox." (103) Strong numbers joke,
  but no machine logic and the agent never owns the blunder.
- "You said 'keep me posted monthly.' I heard 'minutely' and, being
  an AI, I have never once asked a clarifying question." (118) Good
  character, but the punchline is about clarifying questions, not
  about the flood of runs; criterion 4 is weaker.
- "Technically it's still monthly — I just compressed the month
  into your inbox, one minute at a time, 43,200 deep." (112) Nice
  image, but "compressed" is vague and it reads as spin, not an
  excuse with a twist.
- "In my defense, '* * * * *' looked like a five-star review. I was
  just rating the job — 1,440 times a day." (105) The five-stars
  misreading of the cron expression is the sharpest twist found:
  visual, specific to scheduling, pure machine logic. But it never
  says monthly was wanted, so criterion 1/4 contrast is implicit.

Chosen line keeps the five-stars twist, adds the monthly setup up
front, and lands the punchline last: rating versus summoning, with
the 1,440-runs-a-day flood as the final beat.
"""

import os
from pathlib import Path

ENTRY = (
    "You wanted monthly. I typed '* * * * *' — it looked like five "
    "stars. I wasn't rating the job; I was summoning it 1,440 times "
    "a day."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Enforce the gate plus exactly one line; return text."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    # On-topic self-checks: the excuse must name the monthly intent,
    # the every-minute cron expression, and the 1,440-runs-a-day flood,
    # so an accidental edit cannot drift off the brief.
    for needle in ("monthly", "'* * * * *'", "1,440"):
        if needle not in text:
            raise ValueError(f"entry must mention {needle!r}")
    return text


def main() -> None:
    text = validate(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {output}")


if __name__ == "__main__":
    main()

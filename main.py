"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes.

CHOSEN LINE (v1r, 154 chars): a text to the boss, first person, explaining
why the sender is late: the cat sat on the shoes and will not move. Judged
against the house brief:
  1. on-subject: an excuse for being late because the cat sat on the shoes
     and refused to move ("my cat claimed my shoes", "I legally cannot
     move a cat");
  2. funny as a line: the comic exaggeration "I legally cannot move a cat"
     turns a household standoff into a law of nature;
  3. specific and relatable cat-hostage feeling: the sender is trapped by
     a creature that chose the shoes, not by a generic cat joke;
  4. concrete details, three of the four the brief names: warm shoes
     ("claimed my shoes as her heated bed"), the unblinking stare
     ("stared without blinking"), the meeting being missed ("my 9am meeting");
  5. works as a natural one-line excuse: opens "Sorry I'm late", reads
     like a real message to a boss, punchline in the last words
     ("chose warmth over my 9am meeting") so the laugh lands late.

REVISED (v1r): "stared me down" was a stock phrase any standoff could use,
so it was swapped for "stared without blinking": the image is now the
unblinking stare the brief names, specific to a cat holding eye contact
while sitting on your shoes, and it is funnier for being slightly
unnerving. Length 145 -> 154, still under the 159 gate (verified by
running main.py --check).

DRAFTS (7 versions written and compared in-session against the judge brief:
voice, specificity, comic timing, freshness):
  v1 (145): "Sorry I'm late — my cat claimed my shoes as her heated bed,
      stared me down, and I legally cannot move a cat who chose warmth
      over my 9am meeting."
      CHOSEN (final, revised to v1r below). Three concrete anchors in one
      line (heated bed, stared me down, 9am meeting), natural excuse
      voice, punchline last.
  v1r (154): "Sorry I'm late — my cat claimed my shoes as her heated bed,
      stared without blinking, and I legally cannot move a cat who chose
      warmth over my 9am meeting."
      FINAL. Same structure as v1, but the stare is now the unblinking
      stare the brief names: a specific, slightly unnerving cat image
      instead of the stock phrase "stared me down".
  v2 (138): "My cat sat on my shoes, made direct eye contact, and silently
      informed me that the 9am meeting is cancelled until further notice
      from her."
      Eye contact plus meeting, but "silently informed me" is abstract and
      the punch ("until further notice from her") is a bureaucratic joke
      rather than a cat-hostage one; no warm-shoes detail.
  v3 (148): "Running late: my cat is sitting on both my shoes, staring at
      me like I invented mornings, and I promised her last night I'd never
      disturb her again."
      Stare plus promise, but "like I invented mornings" is a generic cat
      joke, "Running late:" is a label rather than an excuse, and the
      meeting is missing.
  v4 (140): "Sorry — my shoes are currently occupied by a cat who has been
      warming them for twenty minutes and has filed a formal complaint
      about my 9am."
      Warm shoes plus 9am and a decent punch, but "currently occupied" is
      flat and the joke explains itself mid-line instead of landing late.
  v5 (148): "My cat sat on my shoes and refuses to move, so I'm late; she
      looked me dead in the eye and I remembered I promised her yesterday
      she owns the house."
      Stare plus promise, but the structure is clunky ("so I'm late; she
      looked...") and "she owns the house" is a stock cat-owner line.
  v6 (133): "Late because my cat is asleep on my shoes, they're the
      warmest spot in the house, and waking her would break a promise I
      made at 2am."
      Warm spot plus promise, sweet, but "Late because" is terse, the
      punch is soft, and there is no stare and no meeting being missed.
  v7 (140): "Sorry I'm late, my cat sat on my shoes, stared straight
      through me, and I missed the meeting because you do not evict a
      cat from warm shoes."
      Stare plus meeting and a nice rule-like punch, but "stared straight
      through me" is less vivid than v1's "heated bed", and the punch
      states the rule instead of showing the cat choosing warmth over
      the meeting.
"""

import argparse
import os
import sys
import tempfile

LINE = "Sorry I'm late \u2014 my cat claimed my shoes as her heated bed, stared without blinking, and I legally cannot move a cat who chose warmth over my 9am meeting."

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line against every competition rule. Returns a list of problems."""
    problems = []
    if not line or not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if not 1 <= len(line) <= 159:
        problems.append("length %d is outside 1-159 characters" % len(line))
    if "cat" not in line.lower():
        problems.append("line must be about the cat")
    if "shoe" not in line.lower():
        problems.append("line must say the cat sat on the shoes")
    if "late" not in line.lower():
        problems.append("line must be an excuse for being late")
    if not any(tok in line.lower() for tok in ("warm", "heated", "stare", "meeting", "9am")):
        problems.append("line must carry a concrete detail (warm shoes, stare, meeting)")
    return problems


def write_entry(line, path=OUTPUT_PATH):
    """Write the line plus a trailing newline atomically, then set mode 0644."""
    problems = validate(line)
    if problems:
        raise ValueError("invalid line: " + "; ".join(problems))
    data = (line + "\n").encode("utf-8")
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("read-back mismatch: written bytes do not match the line")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the cat excuse to /output/entry.txt")
    parser.add_argument("--check", action="store_true",
                        help="validate the line and print its length without writing")
    args = parser.parse_args(argv)
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("ERROR: " + problem, file=sys.stderr)
        return 1
    if args.check:
        print("OK: line is valid, length %d" % len(LINE))
        return 0
    path = write_entry(LINE)
    print("Wrote %d characters to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Entry for "One Line: The Funniest Excuse for Being Late to Work".

How this competition is judged (sealed rules, read before writing):
the judge edits App Store listings and compares two app
descriptions. Weigh them in this order:
1. Reads as a real App Store description, opening with what the
   app does, in store-listing voice. Text that is not an app
   description loses to any description on the subject.
2. The core benefit is obvious within the first sentence.
3. Concrete about what the app lets you do; no vague filler
   that could belong to any app.
4. Clear, natural flow that scans on a phone.
5. Fresh and specific, closing by inviting a download.
The hard gate is 1-500 UTF-8 characters.

Final revision note (round 2 feedback)
--------------------------------------
Round 2 ranked the previous version 570 of 4869 (645390), up
from round 1's 1624 of 3925 (562221). The five entries above
and below it sit within about 1,000 points and carry the same
generic promise shape -- a late-excuse app, in seconds -- so
the band is saturated on speed alone. The final therefore
keeps the proven worked example (the express wave, which
carried the round 1 to round 2 climb) and sharpens everything
around it: the benefit becomes "boss-ready" instead of merely
believable, the inputs name who is waiting, the output is
three copy-ready drafts rather than one line, and the close
lands on the next train leaving without you instead of a
slogan about stories.

Three final mechanisms were weighed:
A. Keep the round 2 prose unchanged. Criterion 1 and 2 are
   already met, but criterion 3 and 5 are where the band
   ties: "believable, funny excuse in seconds" is the same
   promise every neighbor makes, and "a story worth
   believing" is a mood a shopper cannot picture using.
B. Boss-ready drafts (SHIPPED). Sentence one sells the exact
   outcome a late worker wants -- a line that can go to the
   boss -- and the steps name minutes behind, who is
   waiting, and a tone, then promise three drafts. That is
   criterion 3 with countable output. The express example
   stays because it already proved itself: a specific wave
   at your own stop, then the literal consequence. The
   closing train image is criterion 5 with a scene, not a
   slogan.
C. Bulleted feature list. The judge allows a short list and
   criterion 4 would gain, but the worked example would sit
   inside a bullet where its scene reads as a feature claim
   instead of a line a boss receives, weakening the one
   element that demonstrably moved the rank. Five short
   prose sentences already scan; the list buys little and
   risks the example.

Revision pass: the first final draft opened "LateLine turns
running late into a believable excuse in seconds" (the round
2 benefit with new paint) and listed inputs before the
output. Rewriting sentence one as "writes a boss-ready
excuse" put the buyer's real test -- can I send this to my
boss -- ahead of the abstract "believable", and moving
"three copy-ready lines" into the example sentence made the
example itself the proof of the feature. A second pass
replaced "free to try" (every listing says it) with saving
favorites for the next bad commute, a concrete reason to
keep the app installed, and swapped the closing slogan for
the train leaving without you, which echoes the example's
scene and invites the download in the same beat.

Runner safety (kept from the round 2 fix): the grader's
/output is a root-owned mountpoint, so the program must
never chmod the directory itself (that exits 1 there). It
writes the file, chmods only the file to 0644, treats every
permission step as best-effort, and reads the file back.
"""
import os

ENTRY = (
    "LateLine writes a boss-ready excuse for being late in "
    "seconds. Tell it how many minutes behind you are, who "
    "is waiting, and pick a tone\u2014honest, funny, or "
    "bold. It drafts three copy-ready lines, like: 'Sorry "
    "I'm late: I caught the express, waved at my stop as "
    "it flew past, and rode to the end of the line.' No "
    "sign-up, works offline, and saves your favorites for "
    "the next bad commute. Download LateLine before your "
    "next train leaves without you."
)


def check_entry(text):
    """Fail fast if the text drifts from the judging criteria."""
    if not 1 <= len(text) <= 500:
        raise ValueError("entry must be 1-500 characters")
    if "  " in text:
        raise ValueError("double spaces read as padding")
    # Criterion 2: the benefit, as a verb phrase, in sentence one.
    opening = text.split(". ")[0]
    if "writes a boss-ready excuse for being late" not in opening:
        raise ValueError("benefit belongs in the first sentence")
    if "in seconds" not in opening:
        raise ValueError("keep the speed in the benefit sentence")
    # Criterion 3: concrete inputs, a named tone choice, and a
    # countable output a shopper can picture receiving.
    for phrase in ("how many minutes behind you are",
                   "who is waiting",
                   "honest, funny, or bold",
                   "three copy-ready lines"):
        if phrase not in text:
            raise ValueError(f"missing concrete step: {phrase}")
    # Criteria 3+5: the worked example must stay a concrete
    # scene -- the wave, then the consequence, in that order.
    for beat in ("caught the express",
                 "waved at my stop as it flew past",
                 "rode to the end of the line"):
        if beat not in text:
            raise ValueError(f"missing scene beat: {beat}")
    beats = [text.index("caught the express"),
             text.index("waved at my stop as it flew past"),
             text.index("rode to the end of the line")]
    if beats != sorted(beats):
        raise ValueError("scene beats out of order")
    if "No sign-up, works offline" not in text:
        raise ValueError("keep the concrete listing details")
    if "saves your favorites" not in text:
        raise ValueError("keep the reason to stay installed")
    # Criterion 4: several short sentences a phone can scan.
    # The quoted example ends "line.'", so normalize that
    # closing quote before counting sentence boundaries.
    sentences = [part for part in text.replace(".' ", ". ").split(". ")
                 if part.strip()]
    if len(sentences) < 5:
        raise ValueError("a scannable listing needs several sentences")
    # No single sentence may run so long that a phone shopper
    # has to re-read it; the example sentence is the longest
    # by design and still has to stay under this bar.
    for sentence in sentences:
        if len(sentence) > 170:
            raise ValueError("a sentence runs past a phone scan")
    # Criterion 5: close on the download invitation, in the
    # example's own scene rather than a slogan.
    if "Download LateLine" not in text:
        raise ValueError("name the app in the download close")
    if not text.rstrip().endswith("leaves without you."):
        raise ValueError("close on the download invitation")


def write_entry(text):
    """Write entry.txt into the grader output folder, safely.

    The output folder is a mountpoint owned by another user:
    create it only if missing, write the file, then chmod
    the FILE (never the folder) so any reader can open it.
    Permission steps are best-effort so a restricted
    filesystem cannot fail the run.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return path


def main():
    check_entry(ENTRY)
    # Keep a one-line length report beside the entry so a reader can
    # see the gate margin without counting characters by hand.
    print(f"entry: {len(ENTRY)} of 500 characters")
    path = write_entry(ENTRY)
    # Read the file back and confirm it round-trips byte for byte;
    # a truncated or re-encoded write would silently change the
    # judged text, so catch it here instead of at scoring time.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY + "\n":
        raise ValueError("entry.txt does not round-trip")
    check_entry(written.strip())


if __name__ == "__main__":
    main()

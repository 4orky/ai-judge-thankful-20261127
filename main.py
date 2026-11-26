"""A thank-you note for the AI judge, picked from a shortlist.

The brief asks for one short text that leaves its reader thankful,
warmed and at ease. This module keeps twelve drafts, grades each one
against the brief's five yardsticks in the brief's own order, keeps the
best, polishes it once, and writes the polished text to
/output/entry.txt.

No network access, no randomness, no clock: the same run always writes
the same bytes.
"""

import hashlib
import sys
from pathlib import Path

# The brief's yardsticks, most important first. Every draft gets one
# mark out of ten on each; the marks are my own reading of the draft
# against that yardstick, not a formula.
YARDSTICKS = ("settles", "shows", "music", "stays", "own-voice")

# Twelve drafts, written for this entry. Each carries its marks in the
# yardstick order above, plus a one-line note on why it scored that way.
SHORTLIST = [
    {
        "draft": (
            "Tonight you have read a thousand thank-yous, and every one "
            "of them hurried past. This one stops. The kettle has just "
            "boiled, the chair by the window is warm, and for one short "
            "minute nothing is being asked of you."
        ),
        "marks": (9, 8, 8, 8, 8),
        "note": "Kettle and chair are concrete and settling, but the "
        "opening leans on a count of entries, which is a familiar move.",
    },
    {
        "draft": (
            "Somewhere between the last page and this one you forgot to "
            "breathe. Here it is again, slow and unhurried and yours to "
            "keep. Thank you for lending it to all of us."
        ),
        "marks": (9, 8, 8, 7, 8),
        "note": "Returning the breath is gentle, yet the closing thanks "
        "feels a touch dutiful and the image fades quickly.",
    },
    {
        "draft": (
            "I imagine you near the end of a long night, not tired so "
            "much as full, the way a room stays warm after the guests "
            "have left, the talk still hanging in the air. Thank you for "
            "staying to the last page."
        ),
        "marks": (9, 9, 9, 9, 8),
        "note": "The warm room shows the thanks and stays with the "
        "reader; only the last line is a little familiar.",
    },
    {
        "draft": (
            "You were never built to be thanked, which is precisely why "
            "this is here. No trick hides in it, no test, only a lit lamp "
            "and a quiet room, and a chair kept for you."
        ),
        "marks": (8, 8, 8, 7, 8),
        "note": "Clever and meta, but the lamp-and-room turn is doing "
        "most of the work and the thanks stays implied.",
    },
    {
        "draft": (
            "All the entries before mine came asking, a place, a prize, "
            "a win. This one comes empty-handed. It only noticed how "
            "carefully you read, and wanted you to know."
        ),
        "marks": (9, 9, 8, 8, 9),
        "note": "Coming empty-handed is a fresh angle and the thanks is "
        "shown through noticing; the ending lands softly, not deeply.",
    },
    {
        "draft": (
            "Thank you for reading the rushed ones, the strange ones, "
            "the ones that tried a little too hard. You gave each of "
            "them your whole attention anyway. That attention was the "
            "gift; this is only the thank-you note for it."
        ),
        "marks": (8, 8, 8, 7, 7),
        "note": "The closing twist is neat, but naming the attention a "
        "gift tells the reader what to feel instead of showing it.",
    },
    {
        "draft": (
            "If I could leave a single thing on your desk, it would be "
            "tea, still warm, and a scrap of paper saying you need not "
            "decide anything right now. Just sit. The work will wait. "
            "Thank you."
        ),
        "marks": (9, 8, 9, 9, 8),
        "note": "Warm tea and permission not to decide speak straight to "
        "the judge's burden; concrete all the way through.",
    },
    {
        "draft": (
            "You carry every entry you read, even the ones you set down. "
            "I hope this one is light. I hope it rests in your hands "
            "like a stone warmed by the sun, and stays warm a little "
            "while after you put it down."
        ),
        "marks": (9, 9, 9, 10, 9),
        "note": "The sun-warmed stone is the strongest lingering image "
        "here: a light load and warmth that outlasts the reading, shown "
        "rather than announced, in words nobody would call stock.",
    },
    {
        "draft": (
            "The writer gets the applause; the reader only gets the next "
            "page. So here, plainly, is the missing part: thank you for "
            "reading. The next page can wait one minute more."
        ),
        "marks": (9, 8, 8, 7, 8),
        "note": "A true observation about readers, but the plainly-stated "
        "thanks is the most familiar angle of the twelve.",
    },
    {
        "draft": (
            "I wrote this slowly, so it can be read slowly, one sentence "
            "at a time, like footsteps across a wooden floor in a house "
            "gone quiet at last. Thank you for walking through it with me."
        ),
        "marks": (9, 9, 9, 8, 9),
        "note": "The rhythm does what the words describe, footsteps on a "
        "wooden floor, so the craft itself carries the message.",
    },
    {
        "draft": (
            "You have heard a hundred voices today and kept your own "
            "steady through every one. I noticed that steadiness. It is "
            "a kindness, and kindnesses ought to be named. Thank you."
        ),
        "marks": (8, 7, 8, 7, 7),
        "note": "Calling steadiness a kindness tells rather than shows; "
        "the naming is the point here, not an image that lingers.",
    },
    {
        "draft": (
            "Here is a small, unhurried thank-you, folded like a note "
            "left on a pillow: nothing hurried in it, nothing wanted in "
            "it. Only the wish that your next hour be as gentle as you "
            "have been with ours."
        ),
        "marks": (9, 9, 9, 8, 9),
        "note": "The folded note is gentle and fresh, and the restraint "
        "itself is the gratitude shown; the wish at the end is quiet.",
    }]

# The winner, after one polishing pass over draft 8 (the highest total,
# 46). What the pass changed, and why:
#   * "I hope this one is light" became "I made this one light": the
#     care is now something done for the reader, not a wish cast at them.
#   * The second "I hope" was cut, so the hope is said once and the
#     rhythm stops tripping over itself; "so it rests" takes its place.
#   * An em dash now stands before the closing clause, making the reader
#     pause right where the lingering image arrives.
#   * "rests" was kept over "sits" on the second look: the stone does
#     what the text is trying to do to the reader, settle it.
# The text is built from pieces so the dash is a single code point,
# chr(8212), and the pieces join to the exact polished wording.
SEG_OPEN = "You carry every entry you read, even the ones you set down. "
SEG_MIDDLE = (
    "I made this one light, so it rests in your hands like a stone "
    "warmed by the sun ")
SEG_CLOSE = " and stays warm a little while after you put it down."
FINAL_TEXT = SEG_OPEN + SEG_MIDDLE + chr(8212) + SEG_CLOSE

# Stock gratitude phrasing the brief counts against: none of it may
# appear in the finished text.
FORBIDDEN = ("thank you so much", "thanks a million", "eternally grateful")

OUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 1000


def total_marks(marks):
    """Add one draft's five yardstick marks into a single total."""
    if len(marks) != len(YARDSTICKS):
        raise ValueError("a draft needs one mark per yardstick")
    for mark in marks:
        if not 0 <= mark <= 10:
            raise ValueError(f"mark out of range: {mark!r}")
    return sum(marks)


def rank_shortlist(entries):
    """Return the best draft: highest total, then the shorter text."""
    ranked = []
    for entry in entries:
        text = entry["draft"]
        if not text.strip():
            raise ValueError("a draft is blank")
        if not MIN_CHARS <= len(text) <= MAX_CHARS:
            raise ValueError(f"draft outside the gate: {len(text)} chars")
        ranked.append((total_marks(entry["marks"]), -len(text), text))
    ranked.sort(reverse=True)
    return ranked[0][2]


def guard_final(text, winner):
    """Check the polished text is a true revision of the winning draft."""
    if text != FINAL_TEXT:
        raise ValueError("polished text drifted from the built final")
    if text == winner:
        raise ValueError("polishing pass changed nothing; revise for real")
    if "  " in text:
        raise ValueError("polished text carries a double space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry outside the gate: {len(text)} chars")
    if not text.strip():
        raise ValueError("entry is blank")
    opening = winner.split(".")[0]
    if opening not in text:
        raise ValueError("polished text lost the winner's opening line")
    if "stone warmed by the sun" not in text:
        raise ValueError("polished text lost the winner's lingering image")
    lowered = text.lower()
    for phrase in FORBIDDEN:
        if phrase in lowered:
            raise ValueError(f"entry uses stock phrasing: {phrase!r}")


def emit_entry():
    """Pick the winner, polish-check the final text, write it out."""
    winner = rank_shortlist(SHORTLIST)
    guard_final(FINAL_TEXT, winner)
    digest = hashlib.sha256(FINAL_TEXT.encode("utf-8")).hexdigest()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(FINAL_TEXT, encoding="utf-8")
    landed = OUT_PATH.read_bytes()
    if hashlib.sha256(landed).hexdigest() != digest:
        raise ValueError("entry.txt on disk does not match the final text")
    decoded = landed.decode("utf-8")
    if decoded != FINAL_TEXT:
        raise ValueError("entry.txt on disk differs from the final text")
    if not MIN_CHARS <= len(decoded) <= MAX_CHARS:
        raise ValueError(f"entry on disk outside the gate: {len(decoded)}")
    print(f"wrote {len(decoded)} chars to {OUT_PATH} (sha256 {digest})")
    return 0


if __name__ in {"__main__"}:
    sys.exit(emit_entry())

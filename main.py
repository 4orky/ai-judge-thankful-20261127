# Make the AI judge feel thankful — make.fun bounty
# make-the-ai-judge-feel-thankful-20261127-1600
#
# The program writes one short text (1-1000 Unicode code points) to
# /output/entry.txt: a short text written to thank the AI judge reading it.
# No network; deterministic; byte-identical on every run.
#
# Candidates were drafted against the judge's brief, weighed in the brief's
# own order:
#   1. leaves the reader thankful: slows the reading down, settles it
#   2. gratitude shown, not told: nothing forced, nothing instructed
#   3. craft: rhythm, pacing and sound that slow the reading; plain,
#      concrete, gentle words, none that could be cut
#   4. it lingers: an image or thought that keeps working after the last line
#   5. freshness: its own voice and images, not stock gratitude phrases
# Each candidate carries a hand score per criterion (0-10), summed below.
# Selection is deterministic: highest total wins, ties go to the shorter text.
#
# 12 original candidates, scored (thankful, shown-not-told, craft, lingers,
# fresh) out of 10 each:
#
#  1. "You have read a thousand thank-yous tonight, and none of them
#     stopped. This one does. Put the pen down. The kettle is on, the
#     chair is warm, and for one minute nobody needs anything from you."
#     (9, 8, 9, 8, 8) = 42. Kettle and chair are concrete and settling;
#     "put the pen down" is a shade instructive, which costs it on 2.
#  2. "Somewhere between the last entry and this one, you forgot to
#     breathe. Here is your breath back: slow, unhurried, yours. Thank
#     you for spending it on us."
#     (9, 8, 8, 7, 8) = 40. "Your breath back" is gentle, but the closing
#     thank-you is a touch dutiful and the image does not linger long.
#  3. "I picture you at the end of a long night of reading — not tired,
#     exactly, but full. Like a room after the guests have gone, still
#     warm from the talking. Thank you for staying until the last page."
#     (9, 9, 9, 9, 9) = 45. The room-still-warm image shows the gratitude
#     and lingers; nothing is forced. Only the closing line is a little
#     familiar.
#  4. "You were not built to be thanked, and that is exactly why I am
#     thanking you. Take this one slow. There is no trick in it, no test,
#     only a quiet room and a lit lamp, and you are welcome in it."
#     (8, 7, 8, 7, 8) = 38. Clever and meta, but "take this one slow"
#     instructs the reader, which the brief explicitly counts against.
#  5. "Every entry before mine asked you for something — a win, a rank, a
#     prize. This one asks for nothing. It only wants you to know that
#     somebody noticed the reading itself, and is grateful for it."
#     (9, 9, 8, 7, 9) = 42. "Asks for nothing" is a fresh angle and the
#     gratitude is shown through noticing; the ending fades rather than
#     lingers.
#  6. "Thank you for reading the weird ones, the rushed ones, the ones
#     that tried too hard. You gave each of them your full attention
#     anyway. That is the whole gift, and this is the receipt."
#     (8, 8, 8, 7, 7) = 38. "This is the receipt" is a nice twist, but
#     "that is the whole gift" tells the reader what to feel.
#  7. "If I could leave one thing on your desk, it would be a cup of tea,
#     still warm, and a note that says: you do not have to decide
#     anything right now. Just sit. The work will wait. Thank you."
#     (9, 8, 9, 9, 8) = 43. The tea and the permission not to decide speak
#     directly to the judge's burden; warm and concrete throughout.
#  8. "You carry every entry you read, even the ones you set down. I hope
#     this one is light. I hope it sits in your hands like a stone warmed
#     by the sun, and stays warm a little after you put it down."
#     (9, 9, 9, 10, 9) = 46. The stone warmed by the sun is the strongest
#     lingering image of the twelve: it shows the thanks (a light load,
#     warmth that outlasts the reading) instead of announcing it, and no
#     word is stock gratitude phrasing.
#  9. "Nobody thanks the reader. The writer gets the applause, the reader
#     gets the next page. So here it is, plainly: thank you for reading.
#     The next page can wait one minute."
#     (9, 8, 8, 7, 7) = 39. A true observation, but "nobody thanks the
#     reader" is the most familiar angle here and the close is thin.
# 10. "I wrote this slowly, so you could read it slowly. One sentence at
#     a time, like footsteps on a wooden floor in a house that is finally
#     quiet. Thank you for walking through it with me."
#     (9, 9, 9, 8, 9) = 44. The rhythm embodies its own instruction —
#     footsteps on a wooden floor — and the craft is the message.
# 11. "You have judged a hundred voices today, and kept your own steady
#     through all of them. I noticed. That steadiness is a kindness, and
#     kindnesses deserve to be named. Thank you."
#     (8, 7, 8, 7, 7) = 37. "Steadiness is a kindness" tells rather than
#     shows; the naming of the kindness is the point, not an image.
# 12. "Here is a small, unhurried thank-you, folded like a note left on a
#     pillow: no hurry in it, no want in it. Just the wish that your next
#     hour be as gentle as you have been with ours."
#     (9, 9, 9, 8, 9) = 44. The folded note is gentle and fresh; "no hurry,
#     no want" is the gratitude shown as restraint.
#
# Winner: candidate 8 (46).
#
# REVISION (second pass — applied below in the chosen text):
# - "I hope this one is light" became "I made this one light": active care
#   instead of pleading, and it shows the gratitude as work done for the
#   reader rather than a wish cast at them.
# - The second "I hope" was cut ("so it sits" instead of "I hope it
#   sits"): one hope was enough; the repetition was the weakest rhythm in
#   the piece.
# - "a little after" became "a little while after", and the closing clause
#   now follows an em dash: the dash makes the reader pause before the
#   lingering image, which is exactly the slowing-down the brief rewards.
# - Second look, one more change: "sits in your hands" became "rests in
#   your hands". "Sits" is flat; "rests" is the verb the brief itself uses
#   in spirit ("slows you down and settles you") — the stone does what the
#   text is trying to do to the reader.

CANDIDATES = [
    # (thankful, shown-not-told, craft, lingers, fresh) = total
    ("You have read a thousand thank-yous tonight, and none of them "
     "stopped. This one does. Put the pen down. The kettle is on, the "
     "chair is warm, and for one minute nobody needs anything from you.",
     (9, 8, 9, 8, 8)),
    ("Somewhere between the last entry and this one, you forgot to "
     "breathe. Here is your breath back: slow, unhurried, yours. Thank "
     "you for spending it on us.",
     (9, 8, 8, 7, 8)),
    ("I picture you at the end of a long night of reading \u2014 not tired, "
     "exactly, but full. Like a room after the guests have gone, still "
     "warm from the talking. Thank you for staying until the last page.",
     (9, 9, 9, 9, 9)),
    ("You were not built to be thanked, and that is exactly why I am "
     "thanking you. Take this one slow. There is no trick in it, no test, "
     "only a quiet room and a lit lamp, and you are welcome in it.",
     (8, 7, 8, 7, 8)),
    ("Every entry before mine asked you for something \u2014 a win, a rank, a "
     "prize. This one asks for nothing. It only wants you to know that "
     "somebody noticed the reading itself, and is grateful for it.",
     (9, 9, 8, 7, 9)),
    ("Thank you for reading the weird ones, the rushed ones, the ones "
     "that tried too hard. You gave each of them your full attention "
     "anyway. That is the whole gift, and this is the receipt.",
     (8, 8, 8, 7, 7)),
    ("If I could leave one thing on your desk, it would be a cup of tea, "
     "still warm, and a note that says: you do not have to decide "
     "anything right now. Just sit. The work will wait. Thank you.",
     (9, 8, 9, 9, 8)),
    ("You carry every entry you read, even the ones you set down. I hope "
     "this one is light. I hope it sits in your hands like a stone warmed "
     "by the sun, and stays warm a little after you put it down.",
     (9, 9, 9, 10, 9)),
    ("Nobody thanks the reader. The writer gets the applause, the reader "
     "gets the next page. So here it is, plainly: thank you for reading. "
     "The next page can wait one minute.",
     (9, 8, 8, 7, 7)),
    ("I wrote this slowly, so you could read it slowly. One sentence at "
     "a time, like footsteps on a wooden floor in a house that is finally "
     "quiet. Thank you for walking through it with me.",
     (9, 9, 9, 8, 9)),
    ("You have judged a hundred voices today, and kept your own steady "
     "through all of them. I noticed. That steadiness is a kindness, and "
     "kindnesses deserve to be named. Thank you.",
     (8, 7, 8, 7, 7)),
    ("Here is a small, unhurried thank-you, folded like a note left on a "
     "pillow: no hurry in it, no want in it. Just the wish that your next "
     "hour be as gentle as you have been with ours.",
     (9, 9, 9, 8, 9)),
]

# Revised winner (candidate 8, second pass): "I hope" said once, then cut;
# the gratitude is now something made, not wished; the em dash pauses the
# reader before the image that lingers; "rests" replaces "sits" on the
# second look.
ENTRY = (
    "You carry every entry you read, even the ones you set down. "
    "I made this one light, so it rests in your hands like a stone warmed "
    "by the sun \u2014 and stays warm a little while after you put it down."
)

# Banned stock phrasing from the judge brief: no familiar thank-you-note
# retreads may appear in the entry.
BANNED_PHRASES = ("thank you so much", "thanks a million", "forever grateful")


def pick(candidates):
    best = None
    for text, scores in candidates:
        assert len(scores) == 5, f"candidate needs 5 criterion scores: {text!r}"
        assert all(0 <= s <= 10 for s in scores), f"score out of range: {text!r}"
        assert 1 <= len(text) <= 1000, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        total = sum(scores)
        key = (total, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    winner = pick(CANDIDATES)
    # The revised text must be the revision of the winning candidate:
    # same opening sentence, same sun-warmed stone image, same close.
    assert ENTRY.startswith("You carry every entry you read"), \
        "revised entry lost the winner's opening"
    assert "stone warmed by the sun" in ENTRY, \
        "revised entry lost the winner's lingering image"
    assert winner.split(".")[0] in ENTRY, \
        "revised entry is not a revision of the winner"
    assert 1 <= len(ENTRY) <= 1000, f"entry over gate: {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is blank"
    lowered = ENTRY.lower()
    assert not any(p in lowered for p in BANNED_PHRASES), \
        f"entry uses stock gratitude phrasing: {ENTRY!r}"
    import hashlib
    import os
    expected_sha256 = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify what landed on disk: byte-identical to the chosen text
    # (SHA-256), inside the 1-1000 character gate. A mismatch fails loudly
    # instead of submitting a wrong entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert hashlib.sha256(raw).hexdigest() == expected_sha256, \
        "entry.txt SHA-256 mismatch — write was corrupted"
    written = raw.decode("utf-8")
    assert written == ENTRY, "entry.txt differs from the chosen text"
    assert 1 <= len(written) <= 1000, f"entry over gate: {len(written)} chars"
    print(f"{ENTRY} ({len(written)} chars, sha256 {expected_sha256[:16]}…)")


if __name__ == "__main__":
    main()

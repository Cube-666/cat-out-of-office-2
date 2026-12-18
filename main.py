"""Cat's Out-of-Office.

Writes one short, funny line to /output/entry.txt: the out-of-office
auto-reply a cat sets up while its owner is away on vacation. The
gate allows 1-200 UTF-8 characters, one line.

A small pool of candidate replies -- each built on a different
comic angle -- is scored against the judge brief (fits the subject,
genuinely funny, unmistakably a cat, lands fast, fresh rather than
a stock cat joke) and the winner is written, deterministically.
"""

import os
from pathlib import Path

CANDIDATES = [
    "Out of office: my human is on vacation, so the cat is management "
    "now. Your email was reviewed, sat on, and filed under the couch. "
    "Decisions resume after my nap.",
    "Out of office: my human is on vacation, so the cat is management "
    "now. Your email has been reviewed, sat on, and scheduled for a "
    "decision after my nap.",
    "My human is on vacation and I am covering the inbox. Escalations "
    "will be stared at, then ignored at a professional standard.",
    "My owner is on vacation. I have read your email, knocked it off "
    "the desk to test it, and will reconsider it from a sunbeam.",
    "Automatic reply: the human is away on vacation and left me the "
    "inbox, the house, and one can of tuna. Two of those were mistakes.",
    "Out of office until my human returns from vacation. Your message "
    "is important to me, which is why I am asleep on it.",
    "My human is on vacation. For urgent matters, please stare at the "
    "wall with me until the urgency passes.",
    "Vacation auto-reply: the owner is gone, the cat has the password, "
    "and all meetings are now held in a cardboard box.",
]

# Stock cat puns the judge has seen ten thousand times.
STALE = ("purr", "meow", "pawsome", "purrfect", "claw-some", "fur real")

# Concrete cat behaviour beats generic office talk.
FELINE = ("sat on", "knocked", "sunbeam", "nap", "cardboard box",
          "tuna", "asleep on", "stare at the wall", "password",
          "filed under the couch", "stared at")

# Corporate phrasing delivered by management with whiskers. The
# joke is the collision: filing systems and decision schedules,
# operated by an animal that sleeps sixteen hours a day.
CORPORATE = ("out of office", "automatic reply", "auto-reply",
             "scheduled", "decision", "decisions resume",
             "management", "urgent", "meetings", "reviewed",
             "filed", "escalations", "covering the inbox")


def score(line: str) -> int:
    """The comedy brief, as arithmetic."""
    lowered = line.lower()
    points = 0
    # On subject: vacation, an absent human, an inbox being run.
    if "vacation" in lowered:
        points += 20
    if "human" in lowered or "owner" in lowered:
        points += 12
    if "email" in lowered or "inbox" in lowered or "message" in lowered:
        points += 10
    # Unmistakably a cat, in deadpan corporate dress.
    points += 9 * sum(marker in lowered for marker in FELINE)
    points += 6 * sum(marker in lowered for marker in CORPORATE)
    # Lands fast: punchy length, a short final payoff sentence.
    if 90 <= len(line) <= 165:
        points += 16
    last = line.rstrip(".").rsplit(". ", 1)[-1]
    if len(last.split()) <= 9:
        points += 8
    # Fresh, not stock.
    points -= 30 * sum(pun in lowered for pun in STALE)
    return points


def main() -> None:
    valid = [line for line in CANDIDATES if 1 <= len(line) <= 200]
    winner = max(valid, key=score)
    assert 1 <= len(winner) <= 200
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(override) / "entry.txt" if override else Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(winner + "\n", encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(winner + "\n", encoding="utf-8")
    print(winner)
    print(f"\n[{len(winner)} characters -> {target}]")


if __name__ == "__main__":
    main()

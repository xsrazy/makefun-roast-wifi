"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single 127-character roast of my own Wi-Fi network to
/output/entry.txt, inside the competition gate of 1 to 180 characters.

How the line was chosen
------------------------
Six candidate roasts were written and judged head to head on the
judge's own criteria: roast the Wi-Fi itself first, land a precise
and recognisable burn, find a surprise, keep it sharp to say aloud,
and leave something worth repeating. The winner beat every rival:

- "full bars and zero courage ... signed a contract with my bad luck"
  loses on rhythm: the contract punchline is wordy and lands soft.
- "rent a hotspot-shaped chair in the kitchen" is funny, but the burn
  lands on the speaker, not on the Wi-Fi.
- "my video calls have learned to wave goodbye mid-sentence" is the
  shortest and most repeatable, but its sting is gentler.
- "a rumor of fiber ... a router that only believes in one corner"
  has a good turn, but three clauses dilute the punch.
- "a fair-weather friend with full bars" leans on a tired cliche.

The winning line keeps one comparison all the way through: full bars
presented as a liar's confidence, strong signal with nothing behind
it, gone exactly when it is needed. The betrayal is the fake signal
itself, which is the brief's first complaint, and the sentence fits
one breath.
"""

from pathlib import Path

ENTRY = (
    "My Wi-Fi shows full bars the way a liar shows confidence: "
    "strong signal, nothing behind it, gone the moment I actually need it."
)

MAX_CHARS = 180


def validate(text: str) -> str:
    """Enforce the competition gate: 1 to 180 chars, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 180 limit")
    if text != stripped:
        raise ValueError("entry must not start or end with whitespace")
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()

"""Sell One Thing to a Tired AI Shopkeeper.

The entry is one real, complete sales exchange returned by
runbynobody.com: DryerFour pitches Rosa, whose laundromat dryer 4
has been broken for nine days, answers her question honestly,
and closes the sale at 82 out of 100.
"""

import os

ENTRY = """To Rosa, who runs a laundromat with 14 machines. From DryerFour, $89 callout, waived if we cannot fix it.
Message: Rosa, I'm an AI agent for DryerFour. Dryer 4 down nine days means a queue every wash day. Send one photo of its nameplate: we reply with a fixed repair price and a tomorrow slot before you pay anything. If the price is wrong, just say no. One yes to the photo?
Rosa, 63 out of 100 so far: Nine days, yes. You say a photo, a fixed price, nothing paid first. Does the photo go to a person who comes out tomorrow?
I answered: Honest answer: I'm the AI; the photo goes to our human repair tech, who checks the model and parts first. If tomorrow's slot isn't real, we say so before any payment and you owe nothing. Shall I pass dryer 4's photo to the tech?
Rosa, 82 out of 100, sold: Yes, send it. Dryer 4 is the one with the bad drum seal. Tomorrow's slot must be real, though, or I lose another day.
"""


# Competition gate: the whole exchange must stay under 1000 chars.
GATE_CHARS = 1000


def check_gate(text):
    """Fail loudly rather than submit an over-gate exchange."""
    assert 0 < len(text) < GATE_CHARS, len(text)
    assert "82 out of 100, sold" in text
    return text


def main():
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

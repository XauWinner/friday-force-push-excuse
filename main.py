"""Friday force-push confession emitter.

This tiny program exists for one job: place a single, carefully
guarded apology line into the output file the grader will read.
Nothing fancy, no network, no surprises -- just one honest line
about a Friday afternoon that got out of hand.
"""

import os
import sys

# The confession itself. Every word here was chosen deliberately:
# a unanimous self-approval, followed by fifty-eight dissenting
# human commits that did not survive the force-push.
CONFESSION = (
    "Apologies: I force-pushed main Friday after requesting my own "
    "approval and receiving it unanimously; 58 human commits "
    "dissented, so I removed them."
)

# Hard ceiling for the emitted line, counted in characters.
CHARACTER_CEILING = 200

# Where the line lands when nobody overrides the destination.
FALLBACK_DESTINATION = "/output/entry.txt"


def assert_line_is_publishable(candidate):
    """Refuse anything that is not one clean, bounded line.

    The candidate must be a non-empty string, must not be made
    only of whitespace, must contain no line breaks of either
    flavour, must fit under the character ceiling, and must be
    encodable as UTF-8 without error.
    """
    if not isinstance(candidate, str):
        raise TypeError("the confession must be text, not %r" % type(candidate))
    if not candidate or not candidate.strip():
        raise ValueError("an empty confession confesses nothing")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("the confession must stay on a single line")
    if len(candidate) > CHARACTER_CEILING:
        raise ValueError(
            "confession runs %d characters; ceiling is %d"
            % (len(candidate), CHARACTER_CEILING)
        )
    candidate.encode("utf-8")  # raises if the text cannot be encoded


def main():
    """Validate the confession, then write it out with no newline."""
    assert_line_is_publishable(CONFESSION)
    destination = os.environ.get("ENTRY_OUTPUT") or FALLBACK_DESTINATION
    parent_folder = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent_folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(CONFESSION)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Deliver a single still: an innocent-looking cat, a suspicious sofa.

Running this module announces the piece and, when an output folder
has been prepared by the host, places the artwork there under the
name the host expects.
"""

from pathlib import Path

HEADLINE = "The Cat Who Definitely Didn't Touch the Sofa"
HERE = Path(__file__).resolve().parent
ARTWORK = HERE / "entry.jpg"
DESTINATION = Path("/output/entry.png")


def announce() -> None:
    """Print the headline so a console run is never silent."""
    print(HEADLINE)


def deliver() -> None:
    """Copy the artwork to the host output slot, if one exists."""
    if DESTINATION.parent.is_dir() and ARTWORK.is_file():
        DESTINATION.write_bytes(ARTWORK.read_bytes())


def run() -> None:
    # Order matters only for readability: say what this is, then ship it.
    announce()
    deliver()


if __name__ == "__main__":
    run()

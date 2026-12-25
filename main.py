"""Write the ramen recipe entry to a single text file."""

from __future__ import annotations

from argparse import ArgumentParser
from pathlib import Path

RECIPE = (
    "Simmer rich broth, cook noodles al dente, top with ajitama, chashu, "
    "nori, scallions and chili oil, then slurp immediately."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")


def build_parser() -> ArgumentParser:
    parser = ArgumentParser(description="Write the ramen recipe entry.")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="destination text file (default: %(default)s)",
    )
    return parser


def write_recipe(destination: Path) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(RECIPE, encoding="utf-8", newline="\n")
    return destination


def main() -> int:
    arguments = build_parser().parse_args()
    written = write_recipe(arguments.output)
    print(f"Recipe written to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Command-line interface: python -m ai_outfit_prompt_kit.cli --help"""

from __future__ import annotations

import argparse
import sys

from .builder import FACES, OUTFITS, TRANSITIONS, build_prompt


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build a prompt for an AI outfit-transformation video."
    )
    parser.add_argument("--face", default="chinese-influencer", choices=sorted(FACES))
    parser.add_argument("--outfits", default="winter-wool", choices=sorted(OUTFITS))
    parser.add_argument(
        "--transition",
        action="append",
        dest="transitions",
        choices=sorted(TRANSITIONS),
        help="Transition effect; repeat to combine. Default: magazine-flip + sunglasses.",
    )
    parser.add_argument("--list", action="store_true", help="List available options.")
    args = parser.parse_args(argv)

    if args.list:
        print("faces:", ", ".join(sorted(FACES)))
        print("outfits:", ", ".join(sorted(OUTFITS)))
        print("transitions:", ", ".join(sorted(TRANSITIONS)))
        return 0

    transitions = tuple(args.transitions) if args.transitions else (
        "magazine-flip",
        "sunglasses",
    )
    print(build_prompt(face=args.face, outfit_set=args.outfits, transitions=transitions))
    return 0


if __name__ == "__main__":
    sys.exit(main())

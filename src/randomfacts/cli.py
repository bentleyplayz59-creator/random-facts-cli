"""Command-line interface for Random Facts CLI."""

import argparse
import random
import sys

from . import FACTS, __version__


def normalize_category(value: str) -> str:
    return "-".join(value.strip().lower().replace("_", " ").split())


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="fact",
        description="Show an offline random fact. Example: fact animal",
    )
    parser.add_argument("category", nargs="*", help="fact category (or 'categories')")
    parser.add_argument(
        "-n", "--count", type=int, default=1,
        help="number of facts to show (default: 1)",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    args = parser.parse_args(argv)

    if args.count < 1 or args.count > 50:
        parser.error("--count must be between 1 and 50")

    category_text = " ".join(args.category).strip()
    if category_text.lower() in {"9/11", "911"}:
        print(
            "The 9/11 custom handler is currently disabled. "
            "Its source file has been preserved but is not safe to execute.",
            file=sys.stderr,
        )
        return 2

    if category_text.lower() in {"categories", "category", "list"}:
        print("Available categories:")
        for name in sorted(FACTS):
            print(f"  {name}")
        print("  9/11 (custom handler currently disabled)")
        return 0

    category = normalize_category(category_text) if category_text else None
    if category and category not in FACTS:
        print(f"Unknown category: {category_text}", file=sys.stderr)
        print("Run 'fact categories' to see available categories.", file=sys.stderr)
        return 2

    pool = FACTS[category] if category else [
        fact for facts in FACTS.values() for fact in facts
    ]
    for fact in random.sample(pool, min(args.count, len(pool))):
        print(f"• {fact}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

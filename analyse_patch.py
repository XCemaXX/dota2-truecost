#!/usr/bin/env python3
"""Price every item and rebuild the site. Runs from any directory."""

import argparse
import logging
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
sys.dont_write_bytecode = True

EXAMPLES = """examples:
  python analyse_patch.py                  check, prices, items, site, snapshots
  python analyse_patch.py --check          only check the rules against data
  python analyse_patch.py --report patch   what moved since the previous patch, and why
  python analyse_patch.py --version 7.50   move the window to a new patch, then build"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=EXAMPLES,
    )
    parser.add_argument("--check", action="store_true", help="only check the rules against data")
    parser.add_argument("--report", choices=["patch"], help="what moved since the previous patch")
    parser.add_argument("--version", help="patch that becomes current, e.g. 7.50")
    parser.add_argument("--verbose", "-v", action="store_true", help="more messages")
    parser.add_argument("--quiet", "-q", action="store_true", help="only warnings")
    args = parser.parse_args()
    level = logging.DEBUG if args.verbose else logging.WARNING if args.quiet else logging.INFO
    logging.basicConfig(level=level, format="%(message)s")

    if args.version:
        from tools.make_latest import make_latest

        make_latest(args.version)

    if args.check:
        from pipeline.check import check

        return 0 if check() else 1

    from engine.problems import RulesError
    from pipeline.model import load_model
    from pipeline.neutral import load_neutrals

    try:
        model = load_model()
        neutrals = load_neutrals(model)
    except RulesError as e:
        logging.error("%s\n%d problems", e, len(e.problems))
        return 1

    if args.report:
        from report.compare import compare, text

        print(text(compare(model)), end="")
        return 0

    from pipeline.costs import write_costs
    from pipeline.pages import write_pages
    from pipeline.publish import publish

    write_costs(model, neutrals)
    write_pages(model.window.current.patch)
    publish(model, neutrals)
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Thompson Axiomata LLC — Brent Alexander Thompson
"""CLI: lmk FOLDER  (checks every *.jsonld dataset card in FOLDER)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from lmk import __version__
from lmk.brand import footer
from lmk.check import check_folder


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="lmk", description=__doc__)
    p.add_argument("folder", type=Path, help="folder of *.jsonld dataset cards")
    p.add_argument("--version", action="version",
                   version=f"%(prog)s {__version__} · Thompson Axiomata LLC — Brent Alexander Thompson")
    a = p.parse_args(argv)
    footer()

    results = check_folder(a.folder)
    for r in results:
        print(f"{'FAIL' if r.problems else 'ok  '}  {r.id}  [{r.license}]")
        for prob in r.problems:
            print(f"      - {prob}")
    failed = sum(1 for r in results if r.problems)
    print(f"\n{len(results)} cards, {failed} with problems")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
# Thompson Axiomata LLC — Brent Alexander Thompson

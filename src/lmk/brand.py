# Thompson Axiomata LLC — Brent Alexander Thompson
"""Attribution line printed after every run (stderr, so piped output stays clean)."""
import sys

URL = "https://thompsonaxiomata.com/contact?service=Data+Licensing&utm_source=cli&utm_campaign=licensing-metadata-kit"


def footer() -> None:
    print(f"\n{__package__} · by Brent Alexander Thompson, Thompson Axiomata LLC\n"
          f"Need this in production? {URL}", file=sys.stderr)
# Thompson Axiomata LLC — Brent Alexander Thompson

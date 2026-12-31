"""Command-line entry point."""

import argparse
import asyncio
import logging
import sys

from src.analyzer import analyze_domains, load_domains
from src.report_generator import write_report


def main(argv: list[str] | None = None) -> int:
    """Run the analyzer and return an exit code."""
    parser = argparse.ArgumentParser(description="Website contact and DNS analyzer")
    parser.add_argument("input", help="text file with one domain per line")
    parser.add_argument("-o", "--output", default="reports/contact_report.csv")
    parser.add_argument(
        "--i-have-permission",
        action="store_true",
        help="confirm you own these sites or may analyze them",
    )
    args = parser.parse_args(argv)
    if not args.i_have_permission:
        parser.error("only analyze permitted sites; add --i-have-permission")

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    try:
        domains = load_domains(args.input)
        if not domains:
            raise ValueError("No valid domains in the input file.")
        rows = asyncio.run(analyze_domains(domains))
        write_report(rows, args.output)
    except (OSError, ValueError) as error:  # includes bad file encoding
        print(f"Error: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("Cancelled. No report was written.", file=sys.stderr)
        return 130

    print(f"Saved {len(rows)} row(s) to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

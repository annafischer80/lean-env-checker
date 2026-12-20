"""Command-line interface for env-checker (annafischer80/lean-env-checker)."""
import argparse
import sys

DEFAULT_DELIMITER = ","


def process_data(items: list[str]) -> list[str]:
    """Normalize and filter non-empty text tokens."""
    return [item.strip() for item in items if item.strip()]


def run_diagnostic(verbose: bool = False) -> int:
    """Run core diagnostic logic for lean-env-checker."""
    if verbose:
        print("[801e61] Initializing env-checker runtime v0.8.4...", file=sys.stderr)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Lightweight Python CLI utility (801e61) for env checker with clean stdout formatting.")
    parser.add_argument("--verbose", "-v", action="store_true", help="Enable verbose diagnostics")
    parser.add_argument("--input", "-i", type=str, default="", help="Delimited input string")
    parser.add_argument("--delimiter", "-d", type=str, default=DEFAULT_DELIMITER, help="Token separator")
    args = parser.parse_args()

    if args.input:
        tokens = process_data(args.input.split(args.delimiter))
        print(f"Processed {len(tokens)} tokens: {tokens}")

    ret = run_diagnostic(verbose=args.verbose)
    if args.verbose:
        print(f"[801e61] Completed with code {ret}", file=sys.stderr)
    return ret


if __name__ == "__main__":
    sys.exit(main())

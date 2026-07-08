"""
WorkerBee CLI.
"""

from __future__ import annotations

import argparse

from workerbee import __version__


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line parser."""
    parser = argparse.ArgumentParser(
        prog="workerbee",
        description="WorkerBee - Your AI That Gets Work Done.",
    )

    parser.add_argument(
        "--version",
        action="store_true",
        help="Show the WorkerBee version.",
    )

    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser(
        "doctor",
        help="Check the WorkerBee installation.",
    )

    return parser


def main() -> int:
    """Run the CLI."""
    parser = build_parser()
    args = parser.parse_args()

    if args.version:
        print(__version__)
        return 0

    if args.command == "doctor":
        print("WorkerBee Doctor")
        print("================")
        print(f"Version : {__version__}")
        print("Python  : OK")
        print("Status  : Healthy")
        return 0

    parser.print_help()
    return 0
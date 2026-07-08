"""
WorkerBee command-line interface.
"""

from __future__ import annotations

import argparse

from workerbee.app.application import Application


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI parser."""
    parser = argparse.ArgumentParser(
        prog="workerbee",
        description="WorkerBee - Your AI That Gets Work Done.",
    )

    parser.add_argument(
        "--version",
        action="store_true",
        help="Show WorkerBee version.",
    )

    parser.add_argument(
        "command",
        nargs="?",
        choices=("doctor",),
        help="Command to execute.",
    )

    return parser


def main() -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args()

    app = Application()

    if args.version:
        print(app.version)
        return 0

    if args.command == "doctor":
        print("WorkerBee Doctor")
        print("================")
        print(f"Version : {app.version}")
        print("Status  : OK")
        return 0

    parser.print_help()
    return 0

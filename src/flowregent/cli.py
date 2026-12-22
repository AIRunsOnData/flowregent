"""Command line entry point. Commands (run, status, cancel) arrive with the engine."""

from __future__ import annotations

import argparse

from flowregent import __version__


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="flowregent", description="The AI workflow engine that learns from every run."
    )
    parser.add_argument("--version", action="version", version=f"flowregent {__version__}")
    parser.parse_args(argv)
    print(f"flowregent {__version__}: early preview, the engine is not released yet.")
    print("Follow progress: https://github.com/AIRunsOnData/flowregent")
    return 0

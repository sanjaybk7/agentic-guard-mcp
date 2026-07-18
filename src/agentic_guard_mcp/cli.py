"""Minimal CLI stub for agentic-guard-mcp v0.0.1 (name reservation release)."""

import sys

from . import __version__

BANNER = f"""\
agentic-guard-mcp v{__version__}

Static security analysis for MCP servers and AI-agent workspace configurations.

This is a pre-release stub. v0.1 will ship:
  * Tool-description injection linting (imperative instructions, hidden
    Unicode, cross-tool manipulation)
  * Capability-mismatch analysis (declared purpose vs. actual reach)
  * Taint-based exfiltration-path detection (source -> sink reachability)

Follow development: https://github.com/sanjaybk7/agentic-guard-mcp
"""


def main() -> int:
    args = sys.argv[1:]
    if args and args[0] in ("--version", "-V"):
        print(__version__)
        return 0
    print(BANNER)
    return 0


if __name__ == "__main__":
    sys.exit(main())

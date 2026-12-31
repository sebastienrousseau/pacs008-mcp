# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""What the manual pages say that the parsers do not know.

``scripts/gen_cli_docs.py`` puts this beside the options and commands it
reads from each program's own parser. Every example here has been run.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass

Terms = tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class Page:
    """The hand-written part of one program's manual page."""

    program: str
    summary: str
    parser: str
    description: tuple[str, ...]
    exit_status: Terms
    examples: Terms
    see_also: tuple[str, ...]
    environment: Terms = ()
    files: Terms = ()


REPOSITORY = "https://github.com/sebastienrousseau/pacs008-mcp"


def parser() -> argparse.ArgumentParser:
    """The parser of the program."""
    from pacs008_mcp import __version__, _cli

    return _cli.build_parser("pacs008-mcp", __version__)


PAGES = (
    Page(
        program="pacs008-mcp",
        summary="MCP server for ISO 20022 pacs.008 credit transfers",
        parser="man_pages:parser",
        description=(
            "pacs008-mcp is a Model Context Protocol (MCP) server. It gives "
            "the tools of the pacs008 library to an AI assistant: check "
            "payment records against a message type and a payment scheme, "
            "write and check XML messages, and read incoming ones.",
            "An MCP client starts it and speaks to it on the standard input "
            "and output. With --transport it listens for HTTP instead; that "
            "way has no sign-in, so keep it on this computer or behind a "
            "proxy that has one.",
        ),
        exit_status=(
            ("0", "The server ended, or printed its help or version."),
            ("1", "The server could not start, for example on a wrong port."),
            ("2", "The options are wrong."),
        ),
        environment=(
            (
                "PACS008_BIC_DIRECTORY_URL",
                "The directory that the tool verify_bic_online asks. "
                "Default: none; the tool then checks only the form of a "
                "code.",
            ),
        ),
        examples=(
            (
                "Add the server to an MCP client, in the client's "
                "configuration:",
                '{ "mcpServers": { "pacs008": '
                '{ "command": "pacs008-mcp" } } }',
            ),
            (
                "Listen on this computer at http://127.0.0.1:8000/mcp:",
                "pacs008-mcp --transport streamable-http",
            ),
            (
                "Listen on another port, for clients with HTTP+SSE:",
                "pacs008-mcp --transport sse --port 8053",
            ),
            ("Check which version is installed:", "pacs008-mcp --version"),
        ),
        see_also=(
            "The core library and its command: pacs008(1)",
            "https://github.com/sebastienrousseau/pacs008-mcp",
        ),
    ),
)

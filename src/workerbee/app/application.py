"""
Application bootstrap.
"""

from __future__ import annotations

from workerbee import __version__


class Application:
    """WorkerBee application."""

    @property
    def version(self) -> str:
        """Return the application version."""
        return __version__

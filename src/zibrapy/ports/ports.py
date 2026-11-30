"""Application ports — contracts the core logic depends on.

Concrete adapters are supplied from the outside, so the core stays
independent of the filesystem, the archiver, and the cloud API.
"""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Walker(Protocol):
    """Directory traversal and file selection by extension."""

    def walk(self) -> list[str]:
        """Return paths to all files in the folder, including nested ones."""
        ...


@runtime_checkable
class Archiver(Protocol):
    """Packing the selected files into a single archive."""

    def start(self, paths: list[str]) -> str:
        ...


@runtime_checkable
class Logger(Protocol):
    """Writing messages about the application's work."""

    def log_info(self, msg: str, *args: object) -> None:
        ...

    def log_warn(self, msg: str, *args: object) -> None:
        ...

    def log_error(self, exe: BaseException, *args: object) -> None:
        ...


@runtime_checkable
class ApiCloud(Protocol):
    """Interaction with the cloud storage."""

    def check_ping(self) -> bool:
        """Check API availability: True means the cloud is reachable."""
        ...

    def upload_files(self, path_to_file: str) -> None:
        """Upload a single file to the cloud."""
        ...


@runtime_checkable
class Fallback(Protocol):
    """Fallback scenario for when the main upload fails."""

    def archive_preservation(self, path_to_file: str) -> str:
        """Save the file locally and return the path to the preserved copy."""
        ...

    def start(self, api: ApiCloud) -> bool:
        """Retry sending through the given API; True means success."""
        ...

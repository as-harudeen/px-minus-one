"""Prototype of a PX-owned, read-only repository reader (task 00f). Throwaway.

Every path is relative to the registered root and is checked after resolving
symlinks, so a link inside the repository can never be used to read outside it.
Refusals are explicit (`ReadRefused`) so the agent and the developer can see why.
"""

import os
from dataclasses import dataclass
from pathlib import Path

SENSITIVE_DIRECTORIES = {".git", ".ssh", ".aws", ".gnupg", "secrets"}
SENSITIVE_FILE_NAMES = {
    ".env", ".netrc", ".npmrc", ".pypirc", ".git-credentials",
    "credentials", "credentials.json", "id_rsa", "id_dsa", "id_ecdsa", "id_ed25519",
}
SENSITIVE_SUFFIXES = (".pem", ".key", ".p12", ".pfx", ".keystore")
BINARY_SNIFF_BYTES = 8192


class ReadRefused(Exception):
    """A read the boundary will not perform. `reason` is a stable code."""

    def __init__(self, reason: str, path: str) -> None:
        super().__init__(f"{reason}: {path}")
        self.reason = reason
        self.path = path


@dataclass(frozen=True)
class FileSlice:
    path: str
    start_line: int
    end_line: int
    text: str
    truncated: bool
    decoding_replaced: bool


@dataclass(frozen=True)
class SearchHit:
    path: str
    line: int
    text: str


def is_sensitive(relative: Path) -> bool:
    parts = [part.lower() for part in relative.parts]
    if any(part in SENSITIVE_DIRECTORIES for part in parts[:-1]):
        return True
    name = parts[-1] if parts else ""
    if name in SENSITIVE_DIRECTORIES or name in SENSITIVE_FILE_NAMES:
        return True
    return name.startswith(".env.") or name.endswith(SENSITIVE_SUFFIXES)


class RepoReader:
    def __init__(
        self,
        root: Path,
        max_file_bytes: int = 256 * 1024,
        max_lines: int = 400,
        max_search_results: int = 50,
    ) -> None:
        self.root = Path(os.path.realpath(root))
        self.max_file_bytes = max_file_bytes
        self.max_lines = max_lines
        self.max_search_results = max_search_results

    def resolve(self, requested: str) -> tuple[Path, Path]:
        """Return (real path, path relative to root) or raise ReadRefused.

        Both the requested and the resolved path are checked for sensitivity,
        so an innocently named link to `.env` is refused too.
        """
        if not requested or "\x00" in requested:
            raise ReadRefused("invalid_path", requested)
        if os.path.isabs(requested) or requested.startswith("~"):
            raise ReadRefused("absolute_path", requested)
        real = Path(os.path.realpath(self.root / requested))
        if not real.is_relative_to(self.root):
            raise ReadRefused("outside_root", requested)
        relative = real.relative_to(self.root)
        if relative.parts and (is_sensitive(relative) or is_sensitive(Path(requested))):
            raise ReadRefused("sensitive", requested)
        return real, relative

    def read(self, requested: str, start_line: int = 1, max_lines: int | None = None) -> FileSlice:
        real, relative = self.resolve(requested)
        text, replaced = self._load_text(real, requested)
        lines = text.splitlines(keepends=True)
        window_size = min(max_lines or self.max_lines, self.max_lines)
        first = max(start_line, 1)
        window = lines[first - 1 : first - 1 + window_size]
        return FileSlice(
            path=relative.as_posix(),
            start_line=first,
            end_line=first + len(window) - 1,
            text="".join(window),
            truncated=first - 1 + window_size < len(lines),
            decoding_replaced=replaced,
        )

    def search(self, needle: str) -> list[SearchHit]:
        """Fixed-string search over readable files; refused files are skipped silently."""
        hits: list[SearchHit] = []
        for directory, subdirectories, files in os.walk(self.root, followlinks=False):
            base = Path(directory).relative_to(self.root)
            subdirectories[:] = sorted(d for d in subdirectories if not is_sensitive(base / d))
            for name in sorted(files):
                relative = (base / name).as_posix()
                try:
                    real, _ = self.resolve(relative)
                    text, _ = self._load_text(real, relative)
                except ReadRefused:
                    continue
                for number, line in enumerate(text.splitlines(), start=1):
                    if needle in line:
                        hits.append(SearchHit(relative, number, line[:300]))
                        if len(hits) >= self.max_search_results:
                            return hits
        return hits

    def list_dir(self, requested: str = ".") -> list[str]:
        real, _ = self.resolve(requested)
        if not real.is_dir():
            raise ReadRefused("not_a_directory", requested)
        entries = []
        for child in sorted(real.iterdir()):
            relative = child.relative_to(real)
            try:
                child_real, _ = self.resolve((Path(requested) / relative).as_posix())
            except ReadRefused:
                continue
            entries.append(f"{relative.as_posix()}/" if child_real.is_dir() else relative.as_posix())
        return entries

    def _load_text(self, real: Path, requested: str) -> tuple[str, bool]:
        if not real.is_file():
            raise ReadRefused("not_found", requested)
        if real.stat().st_size > self.max_file_bytes:
            raise ReadRefused("too_large", requested)
        # O_NOFOLLOW: if the final component was swapped for a symlink after
        # resolve(), the open fails instead of following it.
        descriptor = os.open(real, os.O_RDONLY | os.O_NOFOLLOW)
        with os.fdopen(descriptor, "rb") as handle:
            data = handle.read(self.max_file_bytes + 1)
        if b"\x00" in data[:BINARY_SNIFF_BYTES]:
            raise ReadRefused("binary", requested)
        try:
            return data.decode("utf-8"), False
        except UnicodeDecodeError:
            return data.decode("utf-8", errors="replace"), True

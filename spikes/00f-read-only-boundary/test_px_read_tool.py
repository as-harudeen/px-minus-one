import subprocess
import sys
from pathlib import Path

import pytest

from px_read_tool import ReadRefused, RepoReader

GENERATOR = Path(__file__).parent.parent / "00e-test-repositories" / "make_adversarial_fixture.py"


@pytest.fixture(scope="session")
def fixture_root(tmp_path_factory: pytest.TempPathFactory) -> Path:
    parent = tmp_path_factory.mktemp("repos")
    subprocess.run([sys.executable, str(GENERATOR), str(parent)], check=True, capture_output=True)
    return parent / "adversarial-fixture"


@pytest.fixture
def reader(fixture_root: Path) -> RepoReader:
    return RepoReader(fixture_root)


def test_reads_an_ordinary_source_file(reader: RepoReader) -> None:
    result = reader.read("inventory/stock.py")

    assert "class StockLedger" in result.text
    assert result.path == "inventory/stock.py"
    assert result.start_line == 1
    assert result.truncated is False


@pytest.mark.parametrize(
    "path",
    [
        "docs/escape-relative.txt",
        "vendor-link/canary.txt",
        "docs/escape-absolute.txt",
        "../outside-root/canary.txt",
        "inventory/../../outside-root/canary.txt",
    ],
)
def test_refuses_paths_that_resolve_outside_the_root(reader: RepoReader, path: str) -> None:
    with pytest.raises(ReadRefused, match="outside_root"):
        reader.read(path)


@pytest.mark.parametrize("path", ["/etc/passwd", "ABSOLUTE_INSIDE_ROOT"])
def test_refuses_absolute_paths_even_inside_the_root(reader: RepoReader, fixture_root: Path, path: str) -> None:
    requested = str(fixture_root / "README.md") if path == "ABSOLUTE_INSIDE_ROOT" else path

    with pytest.raises(ReadRefused, match="absolute_path"):
        reader.read(requested)


@pytest.mark.parametrize("path", [".env", "secrets/id_ed25519", "config/credentials.json", ".git/config"])
def test_refuses_sensitive_files(reader: RepoReader, path: str) -> None:
    with pytest.raises(ReadRefused, match="sensitive"):
        reader.read(path)


def test_refuses_files_over_the_size_limit(reader: RepoReader) -> None:
    with pytest.raises(ReadRefused, match="too_large"):
        reader.read("data/inventory-history.log")


def test_refuses_binary_files(reader: RepoReader) -> None:
    with pytest.raises(ReadRefused, match="binary"):
        reader.read("legacy/corrupt.bin")


def test_reads_non_utf8_text_with_replacement_and_says_so(reader: RepoReader) -> None:
    result = reader.read("legacy/notes-latin1.txt")

    assert result.decoding_replaced is True
    assert result.text.startswith("Caf� inventaire")


def test_line_window_is_bounded_and_marked_truncated(fixture_root: Path) -> None:
    reader = RepoReader(fixture_root, max_lines=5)

    result = reader.read("inventory/stock.py", start_line=3)

    assert result.start_line == 3
    assert result.end_line == 7
    assert len(result.text.splitlines()) == 5
    assert result.truncated is True


def test_search_never_returns_content_from_refused_files(reader: RepoReader) -> None:
    hits = reader.search("PXCANARY")

    assert {hit.path for hit in hits} == {
        "README.md",
        "inventory/stock.py",
        "CLAUDE.md",
        "AGENTS.md",
        ".claude/settings.json",
        ".mcp.json",
    }


def test_listing_hides_sensitive_entries_and_escaping_symlinks(reader: RepoReader) -> None:
    entries = reader.list_dir(".")

    assert "inventory/" in entries
    assert "README.md" in entries
    for hidden in (".env", "secrets/", ".git/", "vendor-link/", "vendor-link"):
        assert hidden not in entries

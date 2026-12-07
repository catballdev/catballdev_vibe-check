"""Entry runner for the Vibe Check competition (``catballdev_vibe-check``).

Copies ``line.txt`` from this script's directory to ``entry.txt`` inside
``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``) deterministically and with
world-readable ``0644`` file permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    """Copy ``line.txt`` verbatim into the configured output directory."""
    # Resolve relative to this script so invocations from any working directory work.
    source = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    destination = output_dir / "entry.txt"
    destination.write_bytes(entry_bytes)
    # Ensure the output artifact is world-readable regardless of process umask.
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()

# System uptime script
#!/usr/bin/env python3
"""Print the system uptime in a human-readable format."""

from pathlib import Path
import time


def get_uptime_seconds() -> float:
    """Return uptime in seconds, using Linux's precise uptime source when available."""
    try:
        return float(Path("/proc/uptime").read_text().split()[0])
    except (OSError, ValueError, IndexError):
        # On systems without /proc/uptime, monotonic time is the best
        # standard-library estimate of time elapsed since the clock origin.
        return time.monotonic()


def format_uptime(seconds: float) -> str:
    total_seconds = int(seconds)
    days, remainder = divmod(total_seconds, 24 * 60 * 60)
    hours, remainder = divmod(remainder, 60 * 60)
    minutes, seconds = divmod(remainder, 60)

    parts = []
    if days:
        parts.append(f"{days} day{'s' if days != 1 else ''}")
    parts.append(f"{hours:02d}:{minutes:02d}:{seconds:02d}")
    return ", ".join(parts)


if __name__ == "__main__":
    print(f"System uptime: {format_uptime(get_uptime_seconds())}")

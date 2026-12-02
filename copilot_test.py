# System uptime script
#!/usr/bin/env python3

"""Display system uptime in a human-readable format."""

from pathlib import Path
import math
import subprocess
import sys


def get_uptime_seconds() -> float:
    """Return system uptime in seconds."""
    uptime = float(Path("/proc/uptime").read_text().split()[0])

    if not math.isfinite(uptime) or uptime < 0:
        raise ValueError("Invalid uptime value.")

    return uptime


def format_uptime(seconds: float) -> str:
    """Format uptime into days, hours, minutes and seconds."""
    total_seconds = int(seconds)
    days, remainder = divmod(total_seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)

    parts = []
    if days:
        parts.append(f"{days} day{'s' if days != 1 else ''}")

    parts.append(f"{hours:02d}:{minutes:02d}:{seconds:02d}")
    return ", ".join(parts)


def main():
    try:
        try:
            uptime = format_uptime(get_uptime_seconds())
        except (OSError, ValueError, IndexError):
            result = subprocess.run(
                ["uptime", "-p"],
                capture_output=True,
                text=True,
                check=True,
                timeout=5
            )
            uptime = result.stdout.strip()

        print(f"System uptime: {uptime}")
        return 0

    except (OSError, subprocess.SubprocessError) as error:
        print(f"Error retrieving uptime: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

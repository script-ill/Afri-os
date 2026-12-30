from dataclasses import dataclass
from pathlib import Path
import subprocess


@dataclass(frozen=True)
class MemorySnapshot:
    total_kb: int
    available_kb: int

    @property
    def used_percent(self) -> float:
        if self.total_kb <= 0:
            return 0.0
        return round((1.0 - (self.available_kb / self.total_kb)) * 100.0, 1)


def read_memory() -> MemorySnapshot:
    values: dict[str, int] = {}
    meminfo = Path("/proc/meminfo")
    if not meminfo.exists():
        return MemorySnapshot(total_kb=0, available_kb=0)
    for line in meminfo.read_text(encoding="utf-8").splitlines():
        parts = line.split(":", 1)
        if len(parts) == 2:
            key = parts[0].strip()
            num = parts[1].strip().split()[0]
            if key in {"MemTotal", "MemAvailable"} and num.isdigit():
                values[key] = int(num)
    return MemorySnapshot(
        total_kb=values.get("MemTotal", 0),
        available_kb=values.get("MemAvailable", 0),
    )


def service_active(unit: str) -> str:
    try:
        proc = subprocess.run(
            ["systemctl", "is-active", unit],
            capture_output=True,
            text=True,
            check=False,
            timeout=5,
        )
        return proc.stdout.strip() or "unknown"
    except OSError as exc:
        return f"error: {exc}"

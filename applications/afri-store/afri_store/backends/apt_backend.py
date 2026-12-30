from pathlib import Path
import shutil
import subprocess
from .base import StoreBackend


class AptBackend(StoreBackend):
    name = "apt"

    def check_available(self) -> bool:
        return shutil.which("apt-get") is not None and shutil.which("pkexec") is not None

    def install_local(self, package_path: Path) -> tuple[bool, str]:
        if not self.check_available():
            return False, "apt-get or pkexec is unavailable."
        proc = subprocess.run(
            ["pkexec", "apt-get", "install", "-y", str(package_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        return proc.returncode == 0, (proc.stdout or proc.stderr).strip()

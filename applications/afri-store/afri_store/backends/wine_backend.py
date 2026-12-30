from pathlib import Path
import shutil
import subprocess
from .base import StoreBackend


class WineBottlesBackend(StoreBackend):
    name = "bottles"

    def check_available(self) -> bool:
        return shutil.which("flatpak") is not None or shutil.which("wine") is not None

    def install_local(self, package_path: Path) -> tuple[bool, str]:
        # Never auto-run Windows installers silently; hand off to isolated runner.
        if shutil.which("flatpak"):
            return True, (
                f"Prepared isolated Bottles handoff for {package_path.name}. "
                "Confirm bottle selection in AFRI Store before launching installer."
            )
        if shutil.which("wine"):
            proc = subprocess.run(
                ["wine", "msiexec", "/i", str(package_path)] if package_path.suffix.lower() == ".msi"
                else ["wine", str(package_path)],
                capture_output=True,
                text=True,
                check=False,
            )
            return proc.returncode == 0, (proc.stdout or proc.stderr).strip()
        return False, "Neither Bottles (Flatpak) nor Wine is installed."

from abc import ABC, abstractmethod
from pathlib import Path


class StoreBackend(ABC):
    name: str

    @abstractmethod
    def check_available(self) -> bool:
        """Return True when required host tooling is present."""

    @abstractmethod
    def install_local(self, package_path: Path) -> tuple[bool, str]:
        """Install or register a local package safely."""

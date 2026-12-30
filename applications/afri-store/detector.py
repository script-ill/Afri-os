from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import hashlib


class PackageKind(str, Enum):
    DEB = "deb"
    FLATPAK = "flatpak"
    APPIMAGE = "appimage"
    WINDOWS_EXE = "windows-exe"
    WINDOWS_MSI = "windows-msi"
    ANDROID_APK = "android-apk"
    MACOS_BUNDLE = "macos-unsupported"
    IOS_PACKAGE = "ios-unsupported"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class DetectedPackage:
    path: Path
    kind: PackageKind
    sha256: str
    supported_locally: bool
    risk_warning: str | None


EXTENSION_MAP: dict[str, tuple[PackageKind, bool, str | None]] = {
    ".deb": (PackageKind.DEB, True, None),
    ".flatpakref": (PackageKind.FLATPAK, True, None),
    ".appimage": (PackageKind.APPIMAGE, True, "Verify publisher before marking executable."),
    ".exe": (PackageKind.WINDOWS_EXE, True, "Windows executable: compatibility varies; run in isolated bottle."),
    ".msi": (PackageKind.WINDOWS_MSI, True, "Windows installer: compatibility varies; run in isolated bottle."),
    ".apk": (PackageKind.ANDROID_APK, False, "Requires optional Waydroid session on Wayland."),
    ".dmg": (PackageKind.MACOS_BUNDLE, False, "macOS packages cannot run natively on AFRI OS."),
    ".pkg": (PackageKind.MACOS_BUNDLE, False, "Apple installer packages are not supported on AFRI OS."),
    ".ipa": (PackageKind.IOS_PACKAGE, False, "iOS packages cannot run natively on AFRI OS."),
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def detect_package(path: Path) -> DetectedPackage:
    ext = path.suffix.lower()
    kind, supported, warning = EXTENSION_MAP.get(
        ext, (PackageKind.UNKNOWN, False, "Unrecognized package format.")
    )
    digest = sha256_file(path) if path.is_file() else ""
    return DetectedPackage(
        path=path,
        kind=kind,
        sha256=digest,
        supported_locally=supported,
        risk_warning=warning,
    )

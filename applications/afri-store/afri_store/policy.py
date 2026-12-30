from dataclasses import dataclass
from .detector import DetectedPackage, PackageKind

CATEGORIES = (
    "Internet",
    "Development",
    "Education",
    "Multimedia",
    "Graphics",
    "Security",
    "Productivity",
    "Windows Applications",
)


@dataclass(frozen=True)
class InstallPlan:
    allowed: bool
    requires_confirmation: bool
    backend_name: str
    reason: str


def evaluate_install(pkg: DetectedPackage, user_confirmed: bool) -> InstallPlan:
    if pkg.kind in {PackageKind.MACOS_BUNDLE, PackageKind.IOS_PACKAGE, PackageKind.UNKNOWN}:
        return InstallPlan(
            allowed=False,
            requires_confirmation=False,
            backend_name="unsupported",
            reason=pkg.risk_warning or "Format is not supported on AFRI OS.",
        )

    if pkg.kind == PackageKind.ANDROID_APK:
        return InstallPlan(
            allowed=False,
            requires_confirmation=False,
            backend_name="waydroid-optional",
            reason="Android APK installs are optional and disabled by default in AFRI OS 0.1.",
        )

    if pkg.kind in {PackageKind.WINDOWS_EXE, PackageKind.WINDOWS_MSI, PackageKind.APPIMAGE}:
        if not user_confirmed:
            return InstallPlan(
                allowed=False,
                requires_confirmation=True,
                backend_name="bottles" if pkg.kind != PackageKind.APPIMAGE else "appimage",
                reason=pkg.risk_warning or "Explicit user confirmation required.",
            )

    backend_map = {
        PackageKind.DEB: "apt",
        PackageKind.FLATPAK: "flatpak",
        PackageKind.APPIMAGE: "appimage",
        PackageKind.WINDOWS_EXE: "bottles",
        PackageKind.WINDOWS_MSI: "bottles",
    }
    return InstallPlan(
        allowed=True,
        requires_confirmation=True,
        backend_name=backend_map[pkg.kind],
        reason="Validated; execute without bypassing host security protections.",
    )

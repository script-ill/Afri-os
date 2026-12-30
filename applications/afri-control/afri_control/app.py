import sys
from .collector import read_memory, service_active


def main() -> int:
    try:
        import gi  # type: ignore[import-not-found]
        gi.require_version("Gtk", "4.0")
        from gi.repository import Gtk  # type: ignore[import-not-found]
    except ImportError:
        mem = read_memory()
        print(
            f"AFRI Control (CLI fallback) | Mem used: {mem.used_percent}% | "
            f"nftables: {service_active('nftables')} | apparmor: {service_active('apparmor')}"
        )
        return 0

    def on_activate(app: Gtk.Application) -> None:
        win = Gtk.ApplicationWindow(application=app, title="AFRI Control")
        win.set_default_size(520, 340)
        mem = read_memory()
        label = Gtk.Label(
            label=(
                f"AFRI OS Control\n\n"
                f"Memory Used: {mem.used_percent}% "
                f"({mem.available_kb // 1024} MiB available)\n"
                f"nftables: {service_active('nftables')}\n"
                f"apparmor: {service_active('apparmor')}"
            )
        )
        win.set_child(label)
        win.present()

    gtk_app = Gtk.Application(application_id="org.afrios.Control")
    gtk_app.connect("activate", on_activate)
    return gtk_app.run(sys.argv)


if __name__ == "__main__":
    raise SystemExit(main())

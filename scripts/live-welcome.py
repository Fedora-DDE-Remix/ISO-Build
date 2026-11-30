#!/usr/bin/python3 -I
# SPDX-License-Identifier: GPL-3.0-or-later
"""Show the installation choice in the DDE Live session."""

import os
from pathlib import Path
import pwd
import sys

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gio, GLib, Gtk


def activate(application):
    window = application.get_active_window()
    if window is not None:
        window.present()
        return

    chinese = any(language.startswith("zh") for language in GLib.get_language_names())
    if chinese:
        title = "欢迎使用 Fedora DDE Remix"
        description = "你可以先体验桌面，也可以现在安装。稍后仍可从桌面打开安装器。"
        install_label, dismiss_label = "安装 Fedora DDE Remix…", "暂不安装"
        launch_error = "安装器启动失败。请重试。"
    else:
        title = "Welcome to Fedora DDE Remix"
        description = "Try the desktop or install now. You can also open the installer from the desktop later."
        install_label, dismiss_label = "Install Fedora DDE Remix…", "Not Now"
        launch_error = "The installer could not start. Try again."

    window = Gtk.ApplicationWindow(application=application, title=title, resizable=False)
    window.set_default_size(540, 300)
    layout = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20,
                     margin_top=36, margin_bottom=32, margin_start=36, margin_end=36)
    window.set_child(layout)

    icon = Gtk.Image.new_from_icon_name("fedora-dde-installer")
    icon.set_pixel_size(64)
    layout.append(icon)

    heading = Gtk.Label(label=title, wrap=True, justify=Gtk.Justification.CENTER)
    heading.add_css_class("title-1")
    layout.append(heading)
    layout.append(Gtk.Label(label=description, wrap=True, max_width_chars=52,
                            justify=Gtk.Justification.CENTER))

    buttons = Gtk.Box(spacing=12, homogeneous=True, halign=Gtk.Align.CENTER)
    install = Gtk.Button(label=install_label)
    install.add_css_class("suggested-action")
    dismiss = Gtk.Button(label=dismiss_label)
    buttons.append(install)
    buttons.append(dismiss)
    layout.append(buttons)
    status = Gtk.Label(label=launch_error, visible=False, wrap=True)
    layout.append(status)

    def report_failure(error):
        print(error.message, file=sys.stderr)
        install.set_sensitive(True)
        status.set_visible(True)
        window.present()

    def installation_finished(process, result):
        try:
            process.wait_check_finish(result)
        except GLib.Error as error:
            report_failure(error)
        else:
            window.close()

    def launch(_button):
        install.set_sensitive(False)
        status.set_visible(False)
        try:
            process = Gio.Subprocess.new(
                ["/usr/bin/fedora-dde-installer-launch"], Gio.SubprocessFlags.NONE)
        except GLib.Error as error:
            report_failure(error)
            return
        window.set_visible(False)
        process.wait_check_async(None, installation_finished)

    install.connect("clicked", launch)
    dismiss.connect("clicked", lambda _button: window.close())
    window.set_default_widget(install)
    window.present()


def main():
    if (pwd.getpwuid(os.getuid()).pw_name != "liveuser"
            or "rd.live.image" not in Path("/proc/cmdline").read_text().split()
            or Path("/etc/fedora-dde-installer-target").exists()):
        return 0
    application = Gtk.Application(application_id="org.fedoradde.LiveWelcome")
    application.connect("activate", activate)
    return application.run([])


if __name__ == "__main__":
    sys.exit(main())

import unittest
from unittest.mock import patch, MagicMock
import io
import sys

# Ensure msvcrt mock exists in sys.modules during tests on Linux / macOS
if "msvcrt" not in sys.modules:
    mock_msvcrt = MagicMock()
    mock_msvcrt.getch = MagicMock(return_value=b"\r")
    mock_msvcrt.kbhit = MagicMock(return_value=False)
    sys.modules["msvcrt"] = mock_msvcrt

from bro_skills import cli


class TestSelectMenu(unittest.TestCase):
    def test_select_menu_non_tty_returns_first_option(self):
        options = [
            ("opt1", "Option 1", "Lựa chọn 1"),
            ("opt2", "Option 2", "Lựa chọn 2"),
        ]
        with patch.object(sys.stdout, "isatty", return_value=False):
            res = cli.select_menu(options, title="Select:")
            self.assertEqual(res, "opt1")

    def test_select_menu_numeric_fallback_single(self):
        options = [
            ("web_public", "Web Public", "Web Public"),
            ("fullstack", "Full-stack", "Full-stack"),
        ]
        with patch.object(sys.stdout, "isatty", return_value=True), \
             patch.object(sys.stdin, "isatty", return_value=False), \
             patch("builtins.input", return_value="2"):
            res = cli.select_menu(options, title="Select:")
            self.assertEqual(res, "fullstack")

    def test_select_menu_numeric_fallback_cancel(self):
        options = [
            ("web_public", "Web Public", "Web Public"),
            ("fullstack", "Full-stack", "Full-stack"),
        ]
        with patch.object(sys.stdout, "isatty", return_value=True), \
             patch.object(sys.stdin, "isatty", return_value=False), \
             patch("builtins.input", return_value="q"):
            res = cli.select_menu(options, title="Select:")
            self.assertEqual(res, "cancel")

    def test_select_menu_interactive_windows_down_arrow(self):
        options = [
            ("opt1", "Option 1", "Lựa chọn 1"),
            ("opt2", "Option 2", "Lựa chọn 2"),
            ("opt3", "Option 3", "Lựa chọn 3"),
        ]
        # Simulate: Down arrow (\xe0 + P), then Enter (\r)
        keys = [b'\xe0', b'P', b'\r']
        def fake_getch():
            return keys.pop(0)

        with patch("sys.platform", "win32"), \
             patch.object(sys.stdout, "isatty", return_value=True), \
             patch.object(sys.stdin, "isatty", return_value=True), \
             patch("bro_skills.cli._is_real_windows_console", return_value=True), \
             patch("msvcrt.getch", side_effect=fake_getch):
            res = cli.select_menu(options, title="Select:")
            self.assertEqual(res, "opt2")

    def test_select_menu_interactive_windows_ansi_arrow(self):
        options = [
            ("opt1", "Option 1", "Lựa chọn 1"),
            ("opt2", "Option 2", "Lựa chọn 2"),
            ("opt3", "Option 3", "Lựa chọn 3"),
        ]
        # Windows Terminal VT100 Down arrow sends \x1b, [, B, followed by Enter (\r)
        keys = [b'\x1b', b'[', b'B', b'\r']
        def fake_getch():
            return keys.pop(0)

        with patch("sys.platform", "win32"), \
             patch.object(sys.stdout, "isatty", return_value=True), \
             patch.object(sys.stdin, "isatty", return_value=True), \
             patch("bro_skills.cli._is_real_windows_console", return_value=True), \
             patch("msvcrt.getch", side_effect=fake_getch), \
             patch("msvcrt.kbhit", return_value=True), \
             patch("time.sleep", return_value=None):
            res = cli.select_menu(options, title="Select:")
            # Down arrow selected opt2
            self.assertEqual(res, "opt2")

    def test_select_menu_interactive_digit_key(self):
        options = [
            ("opt1", "Option 1", "Lựa chọn 1"),
            ("opt2", "Option 2", "Lựa chọn 2"),
            ("opt3", "Option 3", "Lựa chọn 3"),
        ]
        # Pressing '3' in single-select mode directly chooses opt3
        with patch("sys.platform", "win32"), \
             patch.object(sys.stdout, "isatty", return_value=True), \
             patch.object(sys.stdin, "isatty", return_value=True), \
             patch("bro_skills.cli._is_real_windows_console", return_value=True), \
             patch("msvcrt.getch", return_value=b'3'):
            res = cli.select_menu(options, title="Select:")
            self.assertEqual(res, "opt3")

    def test_select_menu_linux_fallback_on_termios_exception(self):
        options = [
            ("opt1", "Option 1", "Lựa chọn 1"),
            ("opt2", "Option 2", "Lựa chọn 2"),
        ]
        with patch("sys.platform", "linux"), \
             patch.object(sys.stdout, "isatty", return_value=True), \
             patch.object(sys.stdin, "isatty", return_value=True), \
             patch("termios.tcgetattr", side_effect=Exception("ioctl error")), \
             patch("builtins.input", return_value="2"):
            res = cli.select_menu(options, title="Select:")
            self.assertEqual(res, "opt2")


if __name__ == "__main__":
    unittest.main()


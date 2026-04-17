import importlib
import sys
import types
import unittest
from unittest.mock import patch


apt_stub = types.SimpleNamespace(
    progress=types.SimpleNamespace(
        text=types.SimpleNamespace(AcquireProgress=object),
    ),
    Cache=object,
)
sys.modules.setdefault("apt", apt_stub)

katoolin3 = importlib.import_module("katoolin3")


class SearchTests(unittest.TestCase):
    def test_search_uses_subprocess_without_shell(self):
        manager = katoolin3.APTManager()

        with patch("katoolin3.subprocess.run") as run_mock:
            manager.search("sql injection; rm -rf /")

        run_mock.assert_called_once_with(
            ["apt", "search", "-qq", "sql injection; rm -rf /"],
            check=False,
        )

    def test_search_skips_empty_key(self):
        manager = katoolin3.APTManager()

        with patch("katoolin3.subprocess.run") as run_mock:
            manager.search("")

        run_mock.assert_not_called()


if __name__ == "__main__":
    unittest.main()

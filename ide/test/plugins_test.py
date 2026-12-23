"""python3 -m unittest discover -s ide/test -p '*_test.py'"""
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from plugins import Plugin, newest, plugins, version_in

RATTLE = Plugin("jonnyzzz/ij-rattle", "com.jonnyzzz.rattle", "Rattle and AnTT", "Apache-2.0", "Rattle")


def release(tag, draft=False): return {"tag_name": tag, "draft": draft}


class PluginsTest(unittest.TestCase):
    def test_the_list(self):
        self.assertEqual(["com.jonnyzzz.rattle", "com.jonnyzzz.blood"], [plugin.id for plugin in plugins()])

    def test_newest_is_by_number_and_not_by_text_or_date(self):
        self.assertEqual("v1.143", newest([release("v1.99"), release("v1.143"), release("v1.142")])["tag_name"])

    def test_newest_ignores_drafts_and_the_ide(self):
        self.assertEqual("v1.142", newest([release("ide-v1.150"), release("v1.143", draft=True), release("v1.142"), release("v1.144-old")])["tag_name"])
        self.assertIsNone(newest([release("ide-v1.143")]))

    def test_version_of_a_file(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in ("ij-rattle-1.143.zip", "ij-blood-1.141.zip"): (pathlib.Path(folder) / name).touch()
            self.assertEqual("1.143", version_in(folder, RATTLE))
            (pathlib.Path(folder) / "ij-rattle-1.142.zip").touch()
            with self.assertRaises(SystemExit): version_in(folder, RATTLE)


if __name__ == "__main__": unittest.main()

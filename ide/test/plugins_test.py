"""python3 -m unittest discover -s ide/test -p '*_test.py'"""
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from next_version import next_version, platform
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


class VersionTest(unittest.TestCase):
    def test_the_first_own_version_keeps_the_platforms(self):
        self.assertEqual("263.9005.84.200", next_version("263.9005.84", ["refs/tags/ide-v1.143\n"]))
        self.assertEqual("263.9005.84.200", next_version("263.9005.84", []))

    def test_one_more_than_the_highest(self):
        tags = ["refs/tags/ide-v263.9005.84.209\n", "refs/tags/ide-v263.9005.84.99\n", "refs/tags/ide-v263.9005.84.300-old\n", "refs/tags/v1.400\n"]
        self.assertEqual("263.9005.84.210", next_version("263.9005.84", tags))

    def test_the_number_goes_on_with_a_new_platform(self):
        self.assertEqual("263.9100.7.210", next_version("263.9100.7", ["refs/tags/ide-v263.9005.84.209\n"]))

    def test_the_platform_is_that_of_the_build(self):
        self.assertRegex(platform(), r"^\d{3}\.\d+\.\d+$")


if __name__ == "__main__": unittest.main()

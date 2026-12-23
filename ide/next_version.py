#!/usr/bin/env python3
"""Prints the next version of the IDE, such as 263.9005.84.200: the platform's build number as it is, and a number of ours at the end.
It reads the tags such as ide-v263.9005.84.200 on stdin, one in each line.

Android Studio does the same: its AI-262.10968.63.2623.17261753 is built from the platform's 262.10968.63.
Our number is one more than that of the last release, and goes on when the platform changes. Until 1.143, the IDE had the version of the plugin Rattle and AnTT.
"""
import pathlib
import re
import sys

FIRST = 200


def platform():
    properties = pathlib.Path(__file__).with_name("versions.properties").read_text(encoding="utf-8")
    return re.search(r"^platform\.build=(\S+)$", properties, re.M)[1]


def next_version(platform, tags):
    numbers = [int(match[1]) for tag in tags if (match := re.fullmatch(r"(?:refs/tags/)?ide-v(?:\d+\.)+(\d+)", tag.strip()))]
    return f"{platform}.{max([FIRST - 1, *numbers]) + 1}"


if __name__ == "__main__": print(next_version(platform(), sys.stdin))

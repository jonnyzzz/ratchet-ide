#!/usr/bin/env python3
"""Gets the newest release of each plugin in plugins.txt from GitHub, and checks that each file is the released one.

    plugins.py <folder>    puts <name>-<version>.zip there for each plugin

GH_TOKEN is optional. Without it, GitHub allows fewer requests.
"""
import hashlib
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request
from collections import namedtuple

Plugin = namedtuple("Plugin", "repository id name license language")


def plugins():
    lines = pathlib.Path(__file__).with_name("plugins.txt").read_text(encoding="utf-8").splitlines()
    return [Plugin(*(part.strip() for part in line.split("|"))) for line in lines if line.strip() and not line.startswith("#")]


def folder_name(plugin):
    """The plugin's folder in the IDE, and the start of its file's name."""
    return plugin.repository.split("/")[1]


def version_in(folder, plugin):
    """The version of the plugin's file in this folder."""
    files = list(pathlib.Path(folder).glob(f"{folder_name(plugin)}-*.zip"))
    if len(files) != 1: sys.exit(f"One {folder_name(plugin)}-<version>.zip has to be in {folder}, and not {len(files)}")
    return files[0].stem.removeprefix(folder_name(plugin) + "-")


def get(address, token=False):
    headers = {"Authorization": f"Bearer {os.environ['GH_TOKEN']}"} if token and os.environ.get("GH_TOKEN") else {}
    for wait in (5, 20, None):
        try:
            with urllib.request.urlopen(urllib.request.Request(address, headers=headers), timeout=60) as response: return response.read()
        except urllib.error.URLError as error:
            if wait is None or getattr(error, "code", 500) in (401, 403, 404): sys.exit(f"{address}: {error}")
            time.sleep(wait)


def newest(releases):
    """The release with the highest version. A repository may have others too, such as ide-v1.143 in ij-rattle."""
    numbered = [(int(match[1]), release) for release in releases if not release["draft"] and (match := re.fullmatch(r"v1\.(\d+)", release["tag_name"]))]
    return max(numbered, key=lambda pair: pair[0])[1] if numbered else None


def main():
    folder = pathlib.Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    for plugin in plugins():
        release = newest(json.loads(get(f"https://api.github.com/repos/{plugin.repository}/releases?per_page=100", token=True)))
        if not release: sys.exit(f"{plugin.repository} has no release")
        name = f"{folder_name(plugin)}-{release['tag_name'][1:]}.zip"
        asset = next((asset for asset in release["assets"] if asset["name"] == name), None)
        if not asset or not asset.get("digest"): sys.exit(f"The release {release['html_url']} has no {name}, or no checksum for it")
        data = get(asset["browser_download_url"])
        if asset["digest"] != "sha256:" + hashlib.sha256(data).hexdigest(): sys.exit(f"{name} isn't the released file")
        for old in folder.glob(f"{folder_name(plugin)}-*.zip"): old.unlink()
        (folder / name).write_bytes(data)
        print(f"{name} {asset['digest']}")


if __name__ == "__main__": main()

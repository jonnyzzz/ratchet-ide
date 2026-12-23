# Ratchet IDE

A free, open-source, **IntelliJ-based IDE with no AI inside**, for Rattle, AnTT and Blood, by [jonnyzzz.com](https://jonnyzzz.com), built from the source of the [IntelliJ Platform](https://github.com/JetBrains/intellij-community).
Unofficial: not affiliated with JetBrains or Anthropic. **It is experimental:** there are [previews](https://github.com/jonnyzzz/ratchet-ide/releases/tag/ide-v1.143), and no full release yet. The preview 1.143 has no AI features, and only unused code for starting AI agents in the terminal, which is gone since.

It has our plugins [Rattle and AnTT](https://github.com/jonnyzzz/ij-rattle) and [Blood Language](https://github.com/jonnyzzz/ij-blood) (not in the preview 1.143), Bazel, Git, the terminal, an LSP client with its settings, an embedded browser (JCEF), and support for Markdown,
JSON, YAML, TOML, XML, properties, EditorConfig and shell scripts. `verify.py` has the exact list.

| System | Downloads |
|---|---|
| macOS arm64 | `.dmg` |
| Linux x64 and arm64 | `.tar.gz` |
| Windows x64 and arm64 | `.exe` installer, `.zip` |

## Build it

You need Git, Python 3 with `brotli`, and about 60 GB of disk. Bazel comes with the platform.

```shell
python3 -m pip install brotli
ide/build.sh all -Dintellij.build.target.os=current -Dintellij.build.target.arch=current
```

The results are in `ide/.work/out/artifacts`. Then check them on the system that they are for:

```shell
python3 ide/verify.py "<the unpacked IDE>"    # what is in it, for LEGAL.md
python3 ide/smoke.py "<the unpacked IDE>"     # it starts, with all plugins, and opens a project without errors
```

On macOS, add `-Dintellij.build.skip.build.steps=mac_dmg` if the disk image hangs. The workflow makes it in a step of its own.

## How it works

1. `plugins.py` gets the newest release of each plugin in `plugins.txt` from GitHub, and compares its checksum. Any step of `build.sh` starts it if `ide/.work/plugins` is empty.
   **To add a plugin,** add a line there. Then to `<essential-plugin>` in `RatchetApplicationInfo.xml`, the file types in `RatchetIdeProperties.kt`, and the test in `test/probe`. Read [LEGAL.md](LEGAL.md) first.
2. `build.sh sources` gets the commits in `versions.properties`, applies the patches in `patches`, and copies
   `product/`, `images/generated/` and `legal/` into the platform's project as the folder `rattle`.
3. `build.sh plugins` unpacks our plugins, and builds the Bazel plugin from [its source](https://github.com/JetBrains/hirschgarten).
   `unpack_bazel_plugin.py` changes its layout to that of a bundled plugin.
4. `build.sh dist` runs the platform's own build with our product: `RatchetIdeProperties.kt` has the plugins and names, and
   `RatchetPlugin.xml` the core. `licenses.py` and `spdx.py` add the license texts and correct the SPDX files.

**The version**, such as 263.9005.84.200, is the platform's build number as it is, with a number of ours at the end. Android Studio does the same: its `AI-262.10968.63.2623.17261753` is built
from the platform's 262.10968.63. So everybody sees which platform it is, and compatibility with plugins works as in JetBrains' IDEs. Each release gets the next number by itself, and it goes on when the platform
changes. Until 1.143, the version was that of the plugin Rattle and AnTT.

**The pictures** in `images/generated` come from the SVG files there: `python3 ide/images/generate.py`, on macOS with Chrome.

## The workflows

- **Ratchet IDE** (`ide.yml`) takes the newest release of each plugin, builds the IDE for all systems on Linux, then checks and starts each build on its own system.
  Its artifacts are encrypted with the secret `IDE_BUILD_KEY`, because the builds may not be passed on yet. To start one yourself,
  build it locally.
- **IDE platform update** (`ide-update.yml`) looks for a new stable platform once a day, and proposes it in a branch with a full build.
  For the pull request, turn on **Settings | Actions | General | Allow GitHub Actions to create and approve pull requests**.
  Without it, the workflow opens an issue.

After an update, `verify.py`, `sources.py` or `spdx.py` may fail because something is new. That is their purpose: find out where it
comes from and what its license is, and only then add it.

## Release it

Read the open points in [LEGAL.md](LEGAL.md#open-points-for-a-person) first. **They block a release.** Then:

1. Run the workflow **Ratchet IDE** on `main` with **release** on. It puts the files of the plugins' newest releases, as they are, into the IDE for each system, starts each
   IDE, and makes a draft of a pre-release, `ide-v<version>`: the plugins, the downloads, their SPDX files, checksums, and the source archives that the
   GPL and the LGPL ask for. Release new versions of the plugins first. Only people who can write to the repository see a draft.
2. Try the downloads from the draft, and publish it. Published releases can't be changed.

**Signing:** the downloads aren't signed by a known developer. The Mac app has an ad hoc signature, without which macOS would call it damaged. macOS still says that it can't check the app, and Windows
SmartScreen warns. That needs an Apple Developer ID and a Windows certificate.

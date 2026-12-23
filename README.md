# Ratchet IDE

**An IntelliJ-based IDE with no AI inside.** Open source, experimental, by [jonnyzzz.com](https://jonnyzzz.com), and built from the source of [IntelliJ Community](https://github.com/JetBrains/intellij-community), for macOS, Windows and Linux.
No assistant, no model, no agent, and nothing that asks you to install one. Unofficial: not affiliated with JetBrains or Anthropic.

**Website: [ratchet-ide.dev](https://ratchet-ide.dev)** · **[Try the preview](https://github.com/jonnyzzz/ratchet-ide/releases/tag/ide-v1.143)**, as is and not signed

<a href="https://buy.stripe.com/7sYbJ21sDddO25n1AZaZi0b"><img align="right" src="docs/images/coffee.svg" alt="Treat me to a coffee" height="20"></a>[![Ratchet IDE](https://github.com/jonnyzzz/ratchet-ide/actions/workflows/ide.yml/badge.svg?branch=main)](https://github.com/jonnyzzz/ratchet-ide/actions/workflows/ide.yml)

> **This repository is being prepared.** The IDE and its website are moving here from [ij-rattle](https://github.com/jonnyzzz/ij-rattle), with their history. Until that is done, the
> live website is there. [What is left to do](https://github.com/jonnyzzz/ratchet-ide/issues/1)

## The plugins in it

| Plugin | For | |
|---|---|---|
| [Rattle and AnTT](https://github.com/jonnyzzz/ij-rattle) | Rattle and its proof language AnTT | Included |
| [Blood Language](https://github.com/jonnyzzz/ij-blood) | Blood | In the next preview |
| [Bazel](https://github.com/JetBrains/hirschgarten), by JetBrains | Bazel projects | Included, built from its source |

For daily work, install the [Rattle and AnTT plugin](https://plugins.jetbrains.com/plugin/37607-rattle-and-antt) in the IDE that you have.

## What is where

- [`ide`](ide/README.md): how the IDE is built, checked and released, and [the decisions about other people's code](ide/LEGAL.md)
- [`service`](service/README.md): the service for license keys, which isn't deployed yet
- [`website`](website): the website, with [the theorems on its gift cards](website/proofs/README.md)
- [docs/development.md](docs/development.md): what to mind when changing any of it

## License

[Apache License 2.0](LICENSE.md). The IDE contains other people's work under their own licenses: see [NOTICE.txt](ide/legal/NOTICE.txt) and [SOURCES.txt](ide/legal/SOURCES.txt).
[How to contribute](CONTRIBUTING.md).

<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# Packaging beonux.github.io

Nobody packages this repository: it is a website, and its readers use a browser. So there is no recipe for a distribution, and none is missing.

Nothing is released yet. The names below are those that a release will have.

## What a release has

| File | What it is |
| :--- | :--- |
| `beonux.github.io-VERSION.tar.gz` | The source of beonux.com, as Git has it at the tag |
| `beonux.github.io-VERSION-site.tar.gz` | The finished pages |
| `beonux.github.io-VERSION.spdx.json`, `.cdx.json` | The list of parts, in the two usual forms |
| `SHA256SUMS` | The checksums of the files above |

[Check who signed it](VERIFYING.md) says how to compare the files with the tag and the signature.

## How it is made

`make release` rehearses the whole way on your computer, and sends nothing. It packs the last commit, unpacks it in an empty folder and runs `make build` there. It does this twice, and stops when one byte differs. So the source is complete, and the same commit gives the same files.

A signed tag starts the same program on GitHub. It makes a draft, and the owner publishes it. Two steps run only then, so a rehearsal cannot show them: the signature that says who built the files, and the draft itself.

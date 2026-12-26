# Jihoop Script website

[Website](https://jihoop-lang.github.io/jihoop-script/) ·
[Manual](https://jihoop-lang.github.io/jihoop-script/docs/) ·
[한국어 문서](https://jihoop-lang.github.io/jihoop-script/docs/ko/)

## Build and test

Run from the repository root on Linux with Git, GNU tar, gzip
and a recent Node.js. The first build downloads the revisions of
[jihoop](../compiler/jihoop.lock) and [Folio](builder/jihoop.lock)
recorded in the lock files. `JIHOOP` selects an existing compiler and
`FOLIO_DIR` selects a local Folio checkout.

```sh
jbuild test site
# Install the current Folio CLI with jpm install folio to preview the site.
FOLIO_PORT=4178 folio serve out/script-site/dist
```

Open [the preview](http://127.0.0.1:4178/). The
[Pages workflow](../.github/workflows/pages.yml) tests changes and deploys
the contents of `out/script-site/dist/` on `main`. Keep asset URLs relative
to support the `/jihoop-script/` deployment path.

For a browser check, use a current Folio CLI, Playwright and Chrome.
Set `CHROME` to a Chromium binary or `BASE` to a different URL ending in `/`.

`jbuild test browser` starts a temporary Folio server and closes it when the check finishes.

```sh
npm install --prefix out/browser --no-save playwright-core
NODE_PATH="$PWD/out/browser/node_modules" jbuild test browser
```

## Edit the manual and playground

- Keep [English](../docs/) and [Korean](../docs/ko/) headings in the same order.
  Both the offline reader and Folio use the chapter links in `README.md`.
  List each chapter once as `- [Title](name.md)`. Put section links such as
  `script.md#language-server` in the chapter description.
  Check both indexes and the search results with `jbuild test cli/manual examples/offline`.
- Mark editable code fences with `jhps`. The
  [worker test](../tests/playground.mjs) compares the examples with the
  Markdown and checks their output in both languages.
- [assets.jhps](assets.jhps) assembles the playground files, support modules
  and installer checksums. [worker.jhps](worker.jhps) extends the pinned
  Folio worker with Script arguments and standard input.
- [build](build) packages the executable, libraries, command reference,
  manual and license for x86-64 Linux, AArch64 Linux, Apple Silicon macOS,
  Windows x64 and WASI. Linux CI [extracts and checks](../testing/archives.jhps)
  every archive, including the Apple Silicon Mach-O executable. Windows
  runs [the native fixture](../testing/native.jhps) with its download. The Linux
  [installer](install.sh) uses a separate directory and command for Script.

The layout and rabbit icon come from the [jihoop website](https://github.com/jihoop-lang/jihoop/tree/main/site).
The station illustration was generated with ImageGen. Font licenses are
included in [public/assets](public/assets/).

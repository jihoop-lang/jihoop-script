# Jihoop Script

> **Archived.** For new scripts, build [Jihoop from main](https://github.com/jihoop-lang/jihoop)
> and run `jihoop file.jhp`. Port `.jhps` programs to typed Jihoop using
> the [migration guide](https://github.com/jihoop-lang/jihoop/blob/main/docs/script.md).
> The instructions below describe the last standalone version.
>
> **보관된 저장소입니다.** 새 스크립트는 [Jihoop의 main 브랜치](https://github.com/jihoop-lang/jihoop)를
> 빌드한 뒤 `jihoop file.jhp`로 실행하세요. 기존 `.jhps` 프로그램은
> [이전 안내](https://github.com/jihoop-lang/jihoop/blob/main/docs/ko/script.md)에 따라
> 타입이 있는 Jihoop 코드로 옮기세요. 아래 내용은 마지막 독립 버전을 설명합니다.

[The Jihoop Project](https://jihoop-lang.github.io/) · [Contributing](https://github.com/jihoop-lang/.github/blob/main/CONTRIBUTING.md)

A scripting language for data processing and automation. Run `.jhps` files
from the first line, try expressions in a REPL, import functions written in
[jihoop](https://github.com/jihoop-lang/jihoop) or build a standalone executable.

[Playground](https://jihoop-lang.github.io/jihoop-script/#playground) ·
[English manual](https://jihoop-lang.github.io/jihoop-script/docs/) ·
[한국어 문서](https://jihoop-lang.github.io/jihoop-script/docs/ko/)

**Jihoop Script 0.5.0** lets you write [one-line functions](docs/script.md#functions-and-pipelines)
like `fn square(n) = n * n` in both languages. Import a native function
with an inferred result and hover over its name in Script to see the
checked signature. The [unpaid orders example](examples/script/invoices.jhps)
uses [native postage rules and a checked Bool definition](examples/script/prices.jhp).

## Install

With [jpm](https://github.com/jihoop-lang/jpm) 0.3.0 on Linux x86-64 or ARM64,
Apple Silicon macOS or Windows x64, run
`jpm install jihoop-script --tag v0.5.0`. The [release recipe](release.jbuild)
ships the compiler, its matching libraries and the offline manual.
Use `--source` to build the same version locally with jbuild 0.3.0.

On Linux x86-64 or AArch64, install the command, runtime, libraries and
offline manual in `~/.local`. The installer checks the archive's SHA-256
digest and creates `~/.local/bin/jihoop-script`. It leaves `jihoop` alone.

```sh
curl -fsSL https://jihoop-lang.github.io/jihoop-script/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
jihoop-script -c 'println(sum(range(10)))'
jihoop-script doc script
```

The example prints `45`. Use `jihoop-script repl` to keep variables across
lines. To choose another prefix, download [install.sh](https://jihoop-lang.github.io/jihoop-script/install.sh)
and run `sh install.sh --prefix "$HOME/tools"`. The [manual downloads](https://jihoop-lang.github.io/jihoop-script/#install)
include native builds for Apple Silicon macOS and Windows x64, plus a
WASI Preview 1 module. Extract the archive, keep `bin/`, `lib/` and `docs/`
together and add `bin/` to `PATH` for native execution. Windows uses
`bin/jihoop-script.exe`.

The REPL, native Jihoop imports and standalone programs work on all four
native targets. Use `host_target()` in a script to identify its runtime.
Unix socket operations require Linux. WASI runs pure scripts and can
cross-compile scripts with native imports.

## Try a script

Save the [word counter](examples/script/count.jhps) as `count.jhps`.
Pass arguments directly after the filename or after `--` with `run`.

```sh
jihoop-script count.jhps red blue red
jihoop-script run count.jhps -- red blue red
jihoop-script build count.jhps -o count
./count red blue red
```

Try a function and an order report from the repository root. The first
command prints `49`. The report reads sample orders by default.

```sh
jihoop-script -c 'fn square(n) = n * n; println(square(7))'
jihoop-script examples/script/invoices.jhps
```

See the [CSV report](examples/script/sales.jhps), [request log analysis](examples/script/logs.jhps)
and [native calls](examples/script/native.jhps). Existing scripts use
`jihoop-script` in place of `jihoop`, including in `#!/usr/bin/env jihoop-script`.

## Build from source

Use [jbuild](https://github.com/jihoop-lang/jbuild) on Linux x86-64 or AArch64 with Git, gzip and standard shell utilities.
The first build fetches the [pinned Jihoop 0.19 sources](compiler/jihoop.lock).
The build uses the seed in that checkout even if an older compiler is on
`PATH`. Set `JIHOOP` to choose a compatible compiler explicitly. Later builds
can use the cached sources offline.

```sh
jbuild build
out/jihoop-script examples/script/pipeline.jhps
out/jihoop-script examples/script/orders.jhps
jbuild test
jbuild build wasm
jbuild build desktop
```

`jbuild build desktop` puts `jihoop-script-aarch64-macos` and
`jihoop-script-x86_64-windows.exe` in `out/bin/` next to the host compiler.
`jbuild build dist` builds all five targets. To cross-compile a script,
use `jihoop-script build --target x86_64-windows demo.jhps -o demo.exe`.
See [target names and aliases](docs/script.md#check-and-build).

To use the [language server](docs/script.md#language-server) in this build,
configure your editor to start `out/jihoop-script lsp --stdio` for both
`.jhps` and `.jhp` files. Open [native.jhps](examples/script/native.jhps)
and jump from `square` in the pipeline to its Jihoop definition.

Use `jbuild test --list` to see every case and its location in the [test plan](build.jbuild).
Read the setup and expectations with `jbuild test --show language/argv`.
Run `jbuild test language/argv` for just that case or `jbuild test language` for the group.

`jbuild test` runs [CLI and REPL checks](tests/cli.jtest), exercises
[the language](tests/language.jtest) with an empty `PATH` and tests imports
against a local Git repository.
`jbuild test platforms` checks native execution and every target alias.
`jbuild test cross` compares images from Linux and WASI compilers using
QEMU and Node. The Pages workflow builds all five downloads on Linux and
checks the executable format and contents of each archive. It also runs
the Windows download on Windows.
`jbuild build site` writes the same Markdown and examples to a local preview
directory. See [website tests](site/README.md).

The [front end](compiler/script/) and [virtual machine](lib/std/script.jhp)
are written in jihoop. This project carries the scripting code split from
[jihoop](https://github.com/jihoop-lang/jihoop). Earlier commits record the
original revision in `Source-commit`.

[Apache-2.0](LICENSE). The [Unicode tables](lib/std/script/unicode_data.jhp)
include the Unicode License v3. Their [generator](scripts/unicode.jhps)
uses the Unicode 18.0.0 Character Database.

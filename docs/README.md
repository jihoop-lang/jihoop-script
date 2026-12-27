# Jihoop Script documentation

After [installing](https://jihoop-lang.github.io/jihoop-script/#install),
type `sum(range(10))` in `jihoop-script repl`. In the
[playground](https://jihoop-lang.github.io/jihoop-script/#playground) you can also
set arguments and standard input.

For macOS on Apple Silicon or Windows x64, extract the corresponding
[download](https://jihoop-lang.github.io/jihoop-script/#install), keep
`bin/`, `lib/` and `docs/` together and add `bin/` to `PATH`. Windows
uses `jihoop-script.exe`. CI cross-compiles the Apple Silicon executable
on Linux and checks its Mach-O layout and entry point before publishing.
See [target names](script.md#check-and-build) for standalone builds.

With jpm 0.2.0 on Linux x86-64 or ARM64, Apple Silicon macOS or Windows x64,
run `jpm install jihoop-script --tag v0.5.0` to install the compiler, libraries
and offline manual. Add `--source` to build locally with jbuild 0.2.0.

## Writing scripts

- [Jihoop Script](script.md) covers syntax, functions, built-ins and native calls.
  In 0.5.0, try [one-line functions](script.md#functions-and-pipelines) and
  [call native functions with inferred results](script.md#import-a-module).
  [Group orders with missing fields](script.md#missing-values-and-defaults)
  to learn about nullable values.
  See [Language server](script.md#language-server) to set up `jihoop-script lsp`
  for both `.jhps` and `.jhp` files.
- [Modules and runtime](api.md) lists the standard modules, virtual machine and source files.

Run `jihoop-script doc script` for the guide or `jihoop-script search CSV` to
search offline. For the syntax of `.jhp` files, see the
[jihoop language guide](https://jihoop-lang.github.io/jihoop/docs/language/).

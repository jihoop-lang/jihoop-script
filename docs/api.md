# Modules and runtime

Use `import "@std/csv.jhps" as csv` and call `csv.csv_parse("a,42")` to
get `[["a", "42"]]`. To import a single function directly, use
`import "@std/csv.jhps" { csv_parse }`.

## Standard modules

| Module | Example |
| --- | --- |
| [argparse](../lib/std/argparse.jhps) | [Command-line arguments](script.md#command-line-arguments) |
| [csv](../lib/std/csv.jhps) | [Read and write CSV](script.md#read-and-write-csv) |
| [datetime](../lib/std/datetime.jhps) | [Dates and times](script.md#dates-and-times) |
| [itertools](../lib/std/itertools.jhps) | [Processing streams](script.md#processing-streams) |
| [path](../lib/std/path.jhps) | [Paths and file discovery](script.md#paths-and-file-discovery) |
| [re](../lib/std/re.jhps) | [Regular expressions](script.md#regular-expressions) |
| [statistics](../lib/std/statistics.jhps) | [Descriptive statistics](script.md#descriptive-statistics) |
| [testing](../lib/std/testing.jhps) | [Testing commands](script.md#testing-commands) |

## Read the implementation

The [builtin table](../lib/std/script/signatures.jhp) defines names, arities and
keywords for both the compiler and VM. The [dispatcher](../lib/std/script/builtins.jhp)
matches the operation type exhaustively, so a missing case is a build error.

The [compiler](../compiler/script/compiler.jhp) translates the source to
bytecode. The [virtual machine](../lib/std/script.jhp) executes it, and
the [native bridge](../compiler/script/link.jhp) links public `.jhp` functions.
The reference below lists jihoop declarations used by the implementation.

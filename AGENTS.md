# Working on jihoop-script

When a script needs a workaround, reproduce it in a small script and inspect the
compiler, VM, std modules and the pinned Jihoop version. Native builtin names,
operations, arities and parameter order belong in
`lib/std/script/signatures.jhp`. Check for a Jihoop improvement before packing
typed values into bytes or integers.

Run `./dev test` and test actual consumers. For bytecode and bridge changes,
compare direct and standalone behavior with `./dev test --cross`. Preserve
keyword calls, failure locations and runtime compatibility checks.

In a sibling checkout, see `../.github/AGENTS.md` for cross-project guidance.

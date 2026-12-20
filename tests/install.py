"""Install from the built Pages files in a disposable home, without a network."""

import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import tarfile
import tempfile


SITE = Path("out/script-site/dist").resolve()
VERSION = subprocess.check_output(["out/jihoop-script", "--version"], text=True).split()[1]
INSTALL = "curl -fsSL https://jihoop-lang.github.io/jihoop-script/install.sh | sh"


def check_archives():
    html = (SITE / "index.html").read_text()
    script = (SITE / "install.sh").read_text()
    library = sorted(p for p in Path("out/lib").rglob("*") if p.suffix in (".jhp", ".jhps"))
    assert json.loads((SITE / "lib.json").read_text()) == {
        str(p.relative_to("out")): p.read_text() for p in library}
    assert INSTALL in html.replace("<wbr>", "") and 'href="install.sh"' in html
    assert 'href="downloads/SHA256SUMS"' in html
    sums = []
    for host in ("aarch64-linux", "wasm32-wasi", "x86_64-linux"):
        name = f"jihoop-script-v{VERSION}-{host}"
        file = SITE / "downloads" / (name + ".tar.gz")
        assert f'href="downloads/{file.name}"' in html
        digest = hashlib.sha256(file.read_bytes()).hexdigest()
        sums.append(f"{digest}  {file.name}\n")
        with tarfile.open(file) as archive:
            for path in [Path("LICENSE"), *Path("docs").rglob("*.md"), *library]:
                relative = path.relative_to("out") if path.parts[0] == "out" else path
                assert archive.extractfile(f"{name}/{relative}").read() == path.read_bytes(), path
            if host == "wasm32-wasi":
                assert archive.extractfile(f"{name}/bin/jihoop-script.wasm").read() == (SITE / "jihoop.wasm").read_bytes()
            else:
                assert digest in script
                assert archive.getmember(f"{name}/bin/jihoop-script").mode == 0o755
    assert (SITE / "downloads/SHA256SUMS").read_text() == "".join(sums)


def install(tmp):
    # Serve the exact command shown on the website, including the pipe to sh.
    home = tmp / "test home"
    home.mkdir()
    fake = tmp / "commands"
    fake.mkdir()
    curl = fake / "curl"
    curl.write_text("""#!/bin/sh
set -eu
if [ "$2" = https://jihoop-lang.github.io/jihoop-script/install.sh ]; then
    exec cat "$SITE/install.sh"
fi
while [ "$#" -gt 0 ]; do
    case "$1" in
        https://jihoop-lang.github.io/jihoop-script/downloads/*) name=${1##*/} ;;
        -o) shift; output=$1 ;;
    esac
    shift
done
case ${TRANSFER-ok} in
    fail) exit 22 ;;
    corrupt) echo broken > "$output" ;;
    ok) cp "$SITE/downloads/$name" "$output" ;;
esac
""")
    curl.chmod(0o755)
    uname = fake / "uname"
    uname.write_text('#!/bin/sh\nif [ "$1" = -m ]; then echo "$ARCH"; else echo Linux; fi\n')
    uname.chmod(0o755)
    arch = platform.machine()
    env = {"PATH": f"{fake}:{os.environ['PATH']}", "HOME": str(home), "ARCH": arch, "SITE": str(SITE)}

    def run(*args, fail=False, **settings):
        command = ["sh", SITE / "install.sh", *args] if args else ["sh", "-c", INSTALL]
        proc = subprocess.run(command, env={**env, **settings}, cwd=tmp, capture_output=True, timeout=15)
        assert (proc.returncode != 0) == fail, (command, proc.stdout, proc.stderr)
        return proc

    run(ARCH="unsupported", fail=True)
    run("--prefix", "relative", fail=True)
    assert not list(home.iterdir())
    sibling = home / ".local/bin/jihoop"
    sibling.parent.mkdir(parents=True)
    sibling.write_bytes(b"existing compiler")
    assert b"PATH" in run().stdout
    assert sibling.read_bytes() == b"existing compiler"
    link = home / ".local/bin/jihoop-script"
    assert link.is_symlink()
    binary = link.resolve(strict=True)
    assert binary.is_relative_to(home / ".local/share/jihoop-script")
    run(TRANSFER="fail")  # An identical installation needs no second archive.
    assert link.resolve() == binary
    other = "aarch64" if arch == "x86_64" else "x86_64"
    # A failed replacement must keep the working link and clean up staging.
    for failure in ("fail", "corrupt"):
        run(ARCH=other, TRANSFER=failure, fail=True)
        assert link.resolve() == binary
        assert list(binary.parents[2].iterdir()) == [binary.parents[1]]

    # Only the installed compiler is on PATH. No checkout, cache or overrides.
    def cli(*args, cwd=home, **settings):
        return subprocess.check_output(["jihoop-script", *args], cwd=cwd, env={"PATH": str(link.parent), **settings}, timeout=15)

    assert cli("--version") == f"jihoop-script {VERSION}\n".encode()
    for lang in ("", "ko"):
        reader_env = {"JIHOOP_DOCS": binary.parents[1] / "docs" / lang} if lang else {}
        for name in ("script", "api", "README"):
            assert cli("doc", name, **reader_env) == (Path("docs") / lang / f"{name}.md").read_bytes()
        assert b"jihoop-script doc script " in cli("search", "csv_dicts", **reader_env)
    # Imported functions and the Script runtime are available in the installation.
    for name in ("math.jhp", "native.jhps", "pipeline.jhps", "sales.jhps"):
        (home / name).write_bytes((Path("examples/script") / name).read_bytes())
    assert cli("run", "--offline", "pipeline.jhps") == b"20\n"
    assert cli("run", "--offline", "native.jhps") == b"20\n"
    assert cli("sales.jhps") == "노트, A5  10,500원\n연필  2,400원\n합계  12,900원\n".encode()
    assert cli("-c", 'import "@std/csv.jhps" { csv_parse }; println(csv_parse("a,42")[0][1])') == b"42\n"
    cli("build", "--offline", "pipeline.jhps", "-o", "pipeline")
    assert subprocess.check_output([home / "pipeline"], cwd=home, env={"PATH": ""}) == b"20\n"
    assert cli("search", "pipelines").startswith(b"jihoop-script doc script ")
    assert cli("run", "--offline", "-c", "println(sum(range(10)))") == b"45\n"

    prefix = tmp / "other prefix"
    run("--prefix", prefix, ARCH=other)
    second = prefix / "bin/jihoop-script"
    assert f"-{other}-linux" in str(second.resolve(strict=True))
    assert second.read_bytes() != binary.read_bytes()
    run("--prefix", prefix)
    assert second.read_bytes() == binary.read_bytes()
    second.unlink()
    second.write_text("my own command")
    run("--prefix", prefix, fail=True)
    assert second.read_text() == "my own command"
    second.unlink()
    second.symlink_to("unrelated")
    run("--prefix", prefix, fail=True)
    assert os.readlink(second) == "unrelated"


if __name__ == "__main__":
    check_archives()
    with tempfile.TemporaryDirectory(dir="out") as folder:
        install(Path(folder).resolve())
    print("Website archives, Linux installer, failed upgrades and offline Script use passed")

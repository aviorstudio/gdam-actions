"""Record and verify the exact files the composite actions ship."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
ACTIONS = ("install", "publish", "release")
RECORD = ROOT / ".artifacts/build/action-sources.json"


def sources():
    names = subprocess.check_output(
        ["git", "ls-files", "-z", "--", *ACTIONS], cwd=ROOT, text=True
    ).strip("\0").split("\0")
    result = {}
    for name in names:
        path = ROOT / name
        if not path.is_file() or path.is_symlink() or path.stat().st_nlink != 1:
            raise ValueError(f"Action source must be a regular tracked file: {name}")
        content = path.read_bytes()
        if path.suffix == ".py":
            ast.parse(content, filename=name)
        result[name] = hashlib.sha256(content).hexdigest()
    if any(f"{action}/action.yml" not in result for action in ACTIONS):
        raise ValueError("The complete set of composite action entry points is required")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("record", "check", "verify"))
    record = json.dumps(sources(), indent=2, sort_keys=True) + "\n"
    operation = parser.parse_args().operation
    if operation == "check":
        return
    if operation == "verify":
        if not RECORD.is_file() or RECORD.is_symlink() or RECORD.read_text() != record:
            raise ValueError("The current composite action source differs from the build record")
        return
    RECORD.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", dir=RECORD.parent, delete_on_close=False) as output:
        output.write(record)
        output.flush()
        Path(output.name).replace(RECORD)


if __name__ == "__main__":
    main()

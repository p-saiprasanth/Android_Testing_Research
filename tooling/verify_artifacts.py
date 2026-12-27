"""Verify fingerprints of existing Android benchmark artifacts; never execute or unpack them."""
import argparse
import hashlib
import json
import re
from pathlib import Path


def verify(root: Path, manifest: dict) -> tuple[list[str], list[str]]:
    root = root.resolve()
    passed, errors = [], []
    seen = set()
    rows = manifest.get("artifacts")
    if manifest.get("schema_version") != 1 or not isinstance(rows, list) or not rows:
        return [], ["Invalid or empty inventory"]
    for row in rows:
        if not isinstance(row, dict):
            errors.append("Invalid inventory entry")
            continue
        path = row.get("path")
        expected_size = row.get("size_bytes")
        expected_hash = row.get("sha256")
        if (not isinstance(path, str) or not path or "\\" in path or
                not isinstance(expected_size, int) or expected_size < 0 or
                not isinstance(expected_hash, str) or not re.fullmatch(r"[0-9a-f]{64}", expected_hash)):
            errors.append("Malformed inventory entry")
            continue
        rel = Path(path)
        if rel.is_absolute() or ".." in rel.parts or rel.as_posix() != path or path in seen:
            errors.append(f"{path}: unsafe or duplicate path")
            continue
        seen.add(path)
        candidate = root / rel
        try:
            candidate.resolve().relative_to(root)
            if any((root / Path(*rel.parts[:i])).is_symlink() for i in range(1, len(rel.parts) + 1)):
                raise ValueError("symlink")
            if not candidate.is_file():
                errors.append(f"{path}: missing regular file")
                continue
            if candidate.stat().st_size != expected_size:
                errors.append(f"{path}: unexpected size")
                continue
            digest = hashlib.sha256()
            with candidate.open("rb") as f:
                for chunk in iter(lambda: f.read(1024 * 1024), b""):
                    digest.update(chunk)
            if digest.hexdigest() != expected_hash:
                errors.append(f"{path}: SHA-256 mismatch")
                continue
            passed.append(path)
        except (OSError, ValueError):
            errors.append(f"{path}: invalid or unreadable file")
    return passed, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        with (args.root / "artifact_inventory.json").open(encoding="utf-8") as f:
            manifest = json.load(f)
        if not isinstance(manifest, dict):
            raise ValueError("invalid inventory")
    except (OSError, ValueError):
        print("FAIL: cannot read artifact_inventory.json")
        return 1
    passed, errors = verify(args.root, manifest)
    for path in passed:
        print("OK", path)
    for error in errors:
        print("FAIL", error)
    print(f"{len(passed)} verified; {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

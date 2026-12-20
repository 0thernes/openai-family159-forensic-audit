"""Read two external snapshots without running their code or changing the archived receipt."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re

ROOT = Path(__file__).resolve().parent
FROZEN = "baebe4fe00b504013a4d253cbf4845f04e1539fd1ec2b83b03f7a93043be4f2f"
TREE = "61ae1de8e7aa207d88c194802e1d3540b543cd11fce2c6bef3de0727f03efa1e"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def lf(raw):
    return raw.replace(b"\r\n", b"\n")


def match_hash(raw, expected, label):
    # The receipt includes Windows checkout bytes. Only CRLF/LF may vary.
    normalized = lf(raw)
    require(expected in {sha(raw), sha(normalized), sha(normalized.replace(b"\n", b"\r\n"))},
            f"Source digest mismatch at {label}")


def source(root, name):
    p = root
    require(not p.is_symlink() and not p.is_junction(), "Linked source root")
    for part in name.parts:
        require(part not in ("..", ".") and not Path(part).anchor, "Unsafe source path")
        p = p / part
        require(not p.is_symlink() and not p.is_junction(), f"Linked source at {name}")
    return p


def compare_snippets(root, snapshot):
    for label, item in snapshot["snippets"].items():
        rel = PureWindowsPath(item["file"]).relative_to(PureWindowsPath(snapshot["repo_path"]))
        raw = source(root, rel).read_bytes()
        match_hash(raw, item["sha256"], label)
        lines = lf(raw).decode("utf-8").splitlines()
        lo, hi = (int(t[1:]) for t in item["lines"].split("-"))
        excerpt = "\n".join(f"{i}: {lines[i-1]}" for i in range(lo, hi + 1))
        require(excerpt == item["text"], f"Line mismatch at {label}")


def fail(error):
    raise error


def scan(root):
    counts = dict(total_progressions_lean_files=0, sorry_or_admit_count=0,
                  custom_axiom_count=0, double_log_occurrences=0, single_log_exp_occurrences=0)
    hashes = {}
    pattern = re.compile(r"Real\.exp\s*\([^)]*Real\.log\s+N[^)]*\^")
    for parent, dirs, files in os.walk(root, onerror=fail, followlinks=False):
        for name in dirs + files:
            p = Path(parent) / name
            require(not p.is_symlink() and not p.is_junction(), "Linked path in Progressions")
        for name in files:
            if not name.endswith(".lean"):
                continue
            p = Path(parent) / name
            raw = lf(p.read_bytes())
            hashes[p.relative_to(root).as_posix()] = sha(raw)
            counts["total_progressions_lean_files"] += 1
            for line in raw.decode("utf-8").splitlines():
                code = line.split("--", 1)[0]
                double = "Real.log (Real.log" in code
                counts["sorry_or_admit_count"] += bool(re.search(r"\b(sorry|admit)\b", code))
                counts["custom_axiom_count"] += bool(re.match(r"^\s*axiom\b", code))
                counts["double_log_occurrences"] += double
                counts["single_log_exp_occurrences"] += bool(pattern.search(code)) and not double
    payload = json.dumps(hashes, sort_keys=True, separators=(",", ":")).encode()
    return counts, sha(payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family", type=Path, required=True)
    parser.add_argument("--torus", type=Path, required=True)
    args = parser.parse_args()
    raw = (ROOT / "audit_results.json").read_bytes()
    require(sha(raw) == FROZEN, "Historical receipt changed")
    record = json.loads(raw)
    original = record["point_30_openai_family159"]
    compare_snippets(args.family, original)
    lean = source(args.family, Path("lean"))
    config = source(lean, Path("ComparatorChallenges/ErdosReciprocal.json"))
    require(json.loads(config.read_bytes()) == original["comparator_config"], "Comparator changed")
    require(source(lean, Path("lean-toolchain")).read_text().strip() == original["lean_toolchain"],
            "Toolchain changed")
    witness = source(args.torus, Path("data/witnesses.json")).read_bytes()
    cycles = record["point_45_zero_error_torus_lovasz"]
    match_hash(witness, cycles["sha256"], "witnesses.json")
    records = json.loads(witness)["records"]
    require(set(records) == {"C25", "C27", "C29", "C31"}, "Cycle inventory")
    for row in cycles["records"]:
        value = records[row["cycle"]]
        require(value["n"] == row["n"] and
                value["lovasz_upper_bound"] == row["recorded_lovasz_upper_bound"], row["cycle"])
    counts, digest = scan(source(lean, Path("OAI/Combinatorics/Progressions")))
    require(all(original[key] == count for key, count in counts.items()), "Line counts changed")
    print(json.dumps(counts, sort_keys=True))
    print("SHA-256 of the normalized source inventory", digest)
    require(digest == TREE, "Different source inventory")
    print("Nine excerpts, comparator, toolchain, static counts and four witness inputs match.")
    print("This comparison does not run Lean.")


if __name__ == "__main__":
    main()

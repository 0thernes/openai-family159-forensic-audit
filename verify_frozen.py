"""Check the archived evidence offline. No external source scan or Lean build."""
import hashlib
import json
import math
from pathlib import Path
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parent
FROZEN = "baebe4fe00b504013a4d253cbf4845f04e1539fd1ec2b83b03f7a93043be4f2f"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def inventory():
    raw = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    paths = raw.decode("utf-8").split("\0")[:-1]
    require(len(paths) == len(set(paths)) and "audit_results.json" in paths, "invalid index")
    rows = []
    for name in sorted(paths):
        if name == "CHECKSUMS.sha256":
            continue
        path = ROOT / name
        require(path.is_file() and not path.is_symlink(), name)
        rows.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {name}\n")
    return "".join(rows).encode()


def check_receipt(data):
    p = data["point_30_openai_family159"]
    expected = dict(total_progressions_lean_files=4774, sorry_or_admit_count=0,
                    custom_axiom_count=0, double_log_occurrences=53, single_log_exp_occurrences=0)
    for key, count in expected.items():
        require(type(p[key]) is int and p[key] == count, key)
    config = p["comparator_config"]
    require(config["enable_nanoda"] is False and p["conclusions_olean_prebuilt"] is False,
            "replay scope")
    require(config["theorem_names"] == ["OAI.Erdos3.manuscriptReciprocalProgressionTheorem"],
            "comparator target")
    snippets = p["snippets"]
    require(len(snippets) == 9, "snippet count")
    for name, item in snippets.items():
        start, end = (int(v[1:]) for v in item["lines"].split("-"))
        lines = item["text"].splitlines()
        require(len(lines) == end - start + 1 and
                all(line.startswith(f"{i}: ") for i, line in enumerate(lines, start)), name)
    require("Real.log (Real.log N)" in snippets["model_lean_defs"]["text"], "density bound")
    require("outside this statement" in snippets["lean_docs_159_scope"]["text"], "scope")
    require("32:   sorry" in snippets["comparator_challenge"]["text"], "challenge stub")
    cycles = data["point_45_zero_error_torus_lovasz"]
    rows = cycles["records"]
    require(cycles["all_pass"] is True and sorted(r["n"] for r in rows) == [25, 27, 29, 31],
            "cycle coverage")
    for row in rows:
        n = row["n"]
        c = math.cos(math.pi / n)
        theta = n * c / (1 + c)
        error = abs(theta - float(row["recorded_lovasz_upper_bound"]))
        require(row["cycle"] == f"C{n}" and row["pass"] is True and error < 5e-11
                and abs(theta - float(row["exact_theta_Cn"])) < 5.1e-13
                and abs(error - row["abs_error"]) < 1e-14, f"C{n}")
    doi = data["point_46_simplex_laver_mazzotta_doi"]
    hits = doi["files_with_canonical_doi"]
    require(doi["all_pass"] is True and doi["canonical_doi"] == "10.46298/cm.12763"
            and len(hits) == len(set(hits)) == 18 and doi["files_with_legacy_wrong_doi"] == [],
            "DOI receipt")


def main():
    raw = (ROOT / "audit_results.json").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == FROZEN, "changed historical receipt")
    check_receipt(json.loads(raw))
    with tarfile.open(ROOT / "dist/arxiv_submission.tar.gz", "r:gz") as bundle:
        entries = bundle.getmembers()
        require(len(entries) == 1 and entries[0].isfile() and entries[0].name == "main.tex",
                "unexpected TeX archive")
        source = bundle.extractfile(entries[0]).read()
        require(source.replace(b"\r\n", b"\n") == (ROOT / "paper/main.tex").read_bytes(),
                "TeX archive differs from source")
    require((ROOT / "paper/main.pdf").read_bytes() ==
            (ROOT / "dist/Donahue_2026_openai_family159_forensic_audit.pdf").read_bytes(),
            "PDF copies differ")
    hashes = inventory()
    require((ROOT / "CHECKSUMS.sha256").read_bytes() == hashes, "stale or incomplete manifest")
    print(f"Verified {len(hashes.splitlines())} hashes, archived receipt, four cycle values, "
          "TeX bundle and PDF copies. No external scan or Lean run.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Forensic, reproducible audit of:
  1. Dossier Point 30: openai/math (openai-math-verify) Family 159 PDF/metadata vs Lean 4 formalization
     (single-log quasipolynomial claim vs double-log Lean theorem QuantitativeDensityBound).
  2. Dossier Point 45: zero-error-torus-frontier Lovasz theta upper bounds (C25, C27, C29, C31).
  3. Dossier Point 46: simplex-laver-frontier Mazzotta DOI hygiene (10.46298/cm.12763).

Author: Alexander Stephen Donahue (ORCID 0009-0006-8168-9648)
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
OAI_ROOT = Path(r"Z:\[Vibe Coded (AI)]\ANTIGRAVITY\openai-math-verify")
ZET_ROOT = Path(r"Z:\[Vibe Coded (AI)]\ANTIGRAVITY\zero-error-torus-frontier")
SLF_ROOT = Path(r"Z:\[Vibe Coded (AI)]\ANTIGRAVITY\simplex-laver-frontier")


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def extract_snippet(p: Path, start_line: int, end_line: int) -> dict:
    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    return {
        "file": str(p),
        "sha256": sha256_file(p),
        "lines": f"L{start_line}-L{end_line}",
        "text": "\n".join(f"{i}: {lines[i-1]}" for i in range(start_line, min(end_line, len(lines)) + 1)),
    }


def audit_openai_family159() -> dict:
    prog_root = OAI_ROOT / "lean" / "OAI" / "Combinatorics" / "Progressions"
    lean_files = sorted(prog_root.rglob("*.lean"))
    sorry_hits = []
    axiom_hits = []
    single_log_hits = []
    double_log_hits = []

    for p in lean_files:
        txt = p.read_text(encoding="utf-8", errors="ignore")
        rel = str(p.relative_to(prog_root))
        for idx, line in enumerate(txt.splitlines(), 1):
            code = line.split("--", 1)[0]
            if re.search(r"\b(sorry|admit)\b", code):
                sorry_hits.append({"file": rel, "line": idx, "code": line.strip()})
            if re.match(r"^\s*axiom\b", code):
                axiom_hits.append({"file": rel, "line": idx, "code": line.strip()})
            if "Real.log (Real.log" in code:
                double_log_hits.append({"file": rel, "line": idx, "code": line.strip()})
            if re.search(r"Real\.exp\s*\([^)]*Real\.log\s+N[^)]*\^", code) and "Real.log (Real.log" not in code:
                single_log_hits.append({"file": rel, "line": idx, "code": line.strip()})

    comp_json = json.loads((OAI_ROOT / "lean" / "ComparatorChallenges" / "ErdosReciprocal.json").read_text(encoding="utf-8"))
    toolchain = (OAI_ROOT / "lean" / "lean-toolchain").read_text(encoding="utf-8").strip()

    # Key forensic snippets
    snippets = {
        "contents_md_claim": extract_snippet(OAI_ROOT / "CONTENTS.md", 3793, 3806),
        "overview_tex_claim": extract_snippet(OAI_ROOT / "overview.tex", 405, 405),
        "lean_docs_159_scope": extract_snippet(OAI_ROOT / "lean" / "docs" / "159.md", 1, 17),
        "comparator_challenge": extract_snippet(OAI_ROOT / "lean" / "ComparatorChallenges" / "ErdosReciprocal.lean", 1, 36),
        "model_lean_defs": extract_snippet(prog_root / "Model.lean", 31, 42),
        "conclusions_lean": extract_snippet(prog_root / "Results" / "Conclusions.lean", 26, 40),
        "density_from_invariant": extract_snippet(prog_root / "Probability" / "DensityBoundFromInvariant.lean", 51, 88),
        "uniform_patch_double_log_bottleneck": extract_snippet(prog_root / "Estimates" / "UniformRelativePatchSource.lean", 450, 472),
        "uniform_patch_reciprocal_chain": extract_snippet(prog_root / "Estimates" / "UniformRelativePatchSource.lean", 18, 44),
    }

    return {
        "repo_path": str(OAI_ROOT),
        "lean_toolchain": toolchain,
        "total_progressions_lean_files": len(lean_files),
        "sorry_or_admit_count": len(sorry_hits),
        "custom_axiom_count": len(axiom_hits),
        "double_log_occurrences": len(double_log_hits),
        "single_log_exp_occurrences": len(single_log_hits),
        "comparator_config": comp_json,
        "conclusions_olean_prebuilt": (OAI_ROOT / "lean" / ".lake" / "build" / "lib" / "lean" / "OAI" / "Combinatorics" / "Progressions" / "Results" / "Conclusions.olean").exists(),
        "verdict": {
            "pdf_and_metadata_claim": "r_k(N) <= C_k * N * exp(-c_k * (log N)^(epsilon_k)) [single-log quasipolynomial]",
            "lean_formalized_theorem": "r_k(N) <= C * N * exp(-c * (log log N)^(1 + eta)) [super-polylogarithmic double-log, Model.lean:L31-38]",
            "comparator_selected_theorem": "ReciprocalProgressionTheorem only (lean/docs/159.md:L11; enable_nanoda=false)",
            "exact_root_cause": (
                "UniformRelativePatchSource.lean:L451-471 bounds log U <= D * p^(1/4) * log(2+p) and requires "
                "Real.exp U <= N (i.e. U <= log N => log U <= log log N), producing the invariant "
                "A * p^beta + C_0 <= log(log N) (0 < beta < 1). Failure of this invariant in "
                "DensityBoundFromInvariant.lean:L51-56 forces p >= c * (log log N)^(1/beta) = c * (log log N)^(1 + eta) "
                "with eta = 1/beta - 1 > 0, giving exp(-c * (log log N)^(1+eta)) rather than single-log exp(-c_k * (log N)^(eps_k))."
            ),
            "impact_on_erdos_3": "SUFFICIENT: exp(-c*(log log N)^(1+eta)) <= (log N)^(-B) for every B > 0 (L18-43), so sum_m r_k(2^m)/2^m < infty (L81-108) and Erdos Problem #3 follows.",
            "impact_on_erdos_142_quantitative_frontier": (
                "STRICTLY WEAKER than Kelley-Meka exp(-c*(log N)^(1/12)) for k=3 and EXPONENTIALLY WEAKER than "
                "the advertised single-log quasipolynomial bound exp(-c_k*(log N)^(eps_k)) for all k>=3; "
                "STRICTLY STRONGER than Green-Tao N/(log N)^c for k=4 and Leng-Sah-Sawhney exp(-(log log N)^(c_k)) for k>=5 "
                "(pending full Lean compilation + Nanoda/kernel replay, since enable_nanoda=false and .oleans are not prebuilt locally)."
            ),
        },
        "snippets": snippets,
    }


def audit_point45_lovasz() -> dict:
    wpath = ZET_ROOT / "data" / "witnesses.json"
    data = json.loads(wpath.read_text(encoding="utf-8"))
    rows = []
    all_ok = True
    for key, rec in data["records"].items():
        n = int(rec["n"])
        true_val = n * math.cos(math.pi / n) / (1.0 + math.cos(math.pi / n))
        recorded = float(rec["lovasz_upper_bound"])
        diff = abs(true_val - recorded)
        ok = diff < 1e-9
        all_ok = all_ok and ok
        rows.append({
            "cycle": key,
            "n": n,
            "recorded_lovasz_upper_bound": rec["lovasz_upper_bound"],
            "exact_theta_Cn": f"{true_val:.12f}",
            "abs_error": diff,
            "pass": ok,
        })
    return {
        "file": str(wpath),
        "sha256": sha256_file(wpath),
        "all_pass": all_ok,
        "records": rows,
    }


def audit_point46_mazzotta() -> dict:
    good_files = []
    bad_files = []
    skip_dirs = {".venv", ".lake", ".git", "__pycache__"}
    skip_ext = {".pdf", ".png", ".jpg", ".exe", ".o", ".olean", ".c", ".zip", ".gz"}
    for p in sorted(SLF_ROOT.rglob("*")):
        if any(part in skip_dirs for part in p.parts):
            continue
        if not p.is_file() or p.suffix.lower() in skip_ext:
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        rel = str(p.relative_to(SLF_ROOT)).replace("\\", "/")
        if "10.46298/cm.12763" in txt:
            good_files.append(rel)
        if re.search(r"10\.1007/s00233|10\.1142|10\.1016.*Mazzotta|Mazzotta.*10\.1007", txt, re.I):
            bad_files.append(rel)
    return {
        "repo_path": str(SLF_ROOT),
        "canonical_doi": "10.46298/cm.12763",
        "files_with_canonical_doi": good_files,
        "files_with_legacy_wrong_doi": bad_files,
        "all_pass": len(good_files) > 0 and len(bad_files) == 0,
    }


def main() -> None:
    report = {
        "author": "Alexander Stephen Donahue",
        "orcid": "0009-0006-8168-9648",
        "point_30_openai_family159": audit_openai_family159(),
        "point_45_zero_error_torus_lovasz": audit_point45_lovasz(),
        "point_46_simplex_laver_mazzotta_doi": audit_point46_mazzotta(),
    }
    out_json = OUT_DIR / "audit_results.json"
    out_json.write_text(json.dumps(report, indent=2), encoding="utf-8")
    p30 = report["point_30_openai_family159"]
    p45 = report["point_45_zero_error_torus_lovasz"]
    p46 = report["point_46_simplex_laver_mazzotta_doi"]
    print(f"[Point 30] OAI Progressions: {p30['total_progressions_lean_files']} .lean files, "
          f"sorry={p30['sorry_or_admit_count']}, axiom={p30['custom_axiom_count']}, "
          f"double_log_hits={p30['double_log_occurrences']}, single_log_hits={p30['single_log_exp_occurrences']}, "
          f"enable_nanoda={p30['comparator_config'].get('enable_nanoda')}")
    print(f"[Point 45] zero-error-torus-frontier Lovasz bounds: all_pass={p45['all_pass']} ({len(p45['records'])} cycles)")
    print(f"[Point 46] simplex-laver-frontier Mazzotta DOI: all_pass={p46['all_pass']} "
          f"(canonical={len(p46['files_with_canonical_doi'])}, wrong={len(p46['files_with_legacy_wrong_doi'])})")
    assert p45["all_pass"] and p46["all_pass"]
    print("Wrote", out_json)


if __name__ == "__main__":
    main()

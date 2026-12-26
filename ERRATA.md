# Metadata and evidence-status errata (26 December 2026 UTC)

**Audit author:** Alexander Stephen Donahue, Independent Researcher, Spokane,
Washington, USA. [ORCID 0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648).
The upstream mathematics, Lean formalization and manuscript are authored by
**OpenAI**, not the author of this independent audit.

**MSC2020:** 11B25 (arithmetic progressions; primary), 11B30 (arithmetic
combinatorics and higher-degree uniformity), 03B35 (mechanization of proofs
and logical operations). These classifications describe this audit's subject,
not a claim of solving the target problem.

## Release metadata correction

The archived [Zenodo DOI 10.5281/zenodo.25644987](https://doi.org/10.5281/zenodo.25644987)
belongs to the GitHub release
[reconstruction-v0.3.0](https://github.com/0thernes/openai-family159-forensic-audit/releases/tag/reconstruction-v0.3.0).
Its metadata initially inherited the historical title containing "4,774 Lean Files"
and version "1.0.0". That title described the historical scan, not the
source-complete v3 package. The live Zenodo metadata was corrected on
26 December 2026 UTC to version **0.3.0** and title
"OpenAI Family 159: Source-Complete Reproducibility Projection and Forensic Audit for Erdős Problem #3".
The archived file MD5 remained 1b960a0c06db9cf5e4be95346707e60c.
The DOI remains a citation of that v0.3.0 snapshot; it is not a DOI for
this next metadata revision. Independent retrieval established that all
71 files in the archived GitHub ZIP exactly match the pinned public Git
blobs at commit 85511f570f1c2ef7bf73915be6e260048ec65f59. The full Zenodo
archive SHA-256 is
426f74386857fe9f39004d0baadae25990781b04e1e5b6022497998bedd72223
(not the inner source-complete ZIP checksum). The official archive page
links Software Heritage outer extracted directory
[swh:1:dir:55dc3e8f0c8f7b3062a7ac7bb4a028f83864ffc8](https://archive.softwareheritage.org/swh:1:dir:55dc3e8f0c8f7b3062a7ac7bb4a028f83864ffc8/).
Its resolved nested directory permalink is
[swh:1:dir:ac232679727c6d891ebea8fa366d994198a44efd](https://archive.softwareheritage.org/swh:1:dir:ac232679727c6d891ebea8fa366d994198a44efd/),
exactly the Git tree identifier of that commit. The archive snapshot is
[swh:1:snp:79b9bab368b4726e0a1e265263649c2e3246cf1b](https://archive.softwareheritage.org/swh:1:snp:79b9bab368b4726e0a1e265263649c2e3246cf1b/).
The outer directory identifier is distinct from the nested Git tree identifier.
See the [archive verification receipt](ARCHIVE-RECEIPT-v0.3.json).
These are v0.3.0 archival identifiers, not any identifier for v0.4.0.

The corrected next-release metadata version is **0.4.0**, and the title is
"OpenAI Result Family 159 (Erdős Problem #3): Source-Complete Reproducibility
and Statement-Fidelity Audit". The corrected metadata identifies Erdős #3
as the direct mathematical target; Erdős #142 is a cross-reference, not a
claim that this result solves #142. No new DOI, Software Heritage identifier,
registry acceptance, or v0.4.0 external metadata update is asserted in this file.
The historical snapshot, original sources, and v1-v3 companions are preserved.

## Exact evidence boundary

| Item | Status at this checkpoint |
|---|---|
| Historical scanner | 4,774 progression-tree Lean files; byte-pinned frozen receipt, not a kernel run |
| Source-complete v3 | 4,775 Lean modules in the exact lexical transitive closure of Main, Conclusions and comparator challenge; 30 manuscript objects; 4,810 exact upstream Git blobs |
| Source archive | [v3 ZIP](reconstruction/2026-12-26-v3-source-complete/Family159-OpenAI-Source-3344da59.zip), SHA-256 788a575bc068daa1e7bbe5370f5e4336b1e0c35dba5f0ee01dbcf1bdb8221340; deterministic regeneration and all internal source manifests independently verified |
| Upstream source identity | OpenAI [commit 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6), Lean 4.34.1 and exact Mathlib lock |
| v3 frozen audit CI | [51879730459](https://github.com/0thernes/openai-family159-forensic-audit/actions/runs/51879730459), successful offline artifact check; not a kernel replay |
| Independent local Conclusions build | Incomplete at checkpoint: exact Mathlib dependency IntegralRepresentation failed writing its .olean.server output (filesystem error), after many source modules compiled. The build path was shortened, the missing cache artifact decompressed successfully, and a retry launched. The retry is not complete. This is not a demonstrated mathematical failure. No complete named-theorem axiom audit or fresh kernel replay is claimed. |
| Independent hosted Conclusions build | [51879793597](https://github.com/0thernes/openai-family159-forensic-audit/actions/runs/51879793597), in progress when checked; follow the immutable run receipt for eventual result. No success claim yet. |
| Comparator challenge | Separate original template contains a placeholder. Its inclusion is for source completeness, not a proof certification. |

The named upstream Lean quantitative statement has the form
r_k(N) <= C N exp(-c (log log N)^(1+eta)), for positive constants
depending on k. The manuscript states r_k(N) <= C_k N exp(-c_k (log N)^eps_k).
These are distinct rate statements. Source fidelity and an eventual build
of Conclusions would confirm exactly its named declarations, not prove
their equivalence or the stronger manuscript rate. The reciprocal-sum
comparator is a separate theorem statement. The independent audit neither
refutes the manuscript nor introduces an independent complete proof of
Erdős #3. Erdős #142 remains open.


## Development clarification (not a release)

The rational-quotient metric development note's phrase "full rank use empty P" has been corrected to full **row** rank (surjectivity onto the ambient target). A full-column-rank rectangular matrix may require a nonempty annihilator. The independent review explicitly gives the counterexample and verifies the existing pivot formula; original manifest/member digests and the one corrected public copy are recorded in the development provenance. This does not alter historical papers, source archives, registry receipts or upstream declarations. Conditional reconstruction coverage is not a complete independent theorem or Lean replay.

## Selected-plane and active/partner scope clarification
Normalized source selected-plane counting includes full-column-rank V only. The linear kernel-minor estimate does not replace the independent integer cokernel or nonlinear block estimates. Joint graded fast image after quotient is (U+L0)/L0, not U/L0 under an unproved inclusion. Field meshes apply to the fixed short source path-index menu, not arbitrary simultaneous adaptive labels. Prior released claims remain unchanged.

## Unmarked globalization partner degree correction

The source reconstruction under fresh-rank unmarked globalization Section 2 originally called the selected ambient partner lower-degree. Actual source uses degree at most current r, possibly equal r. Joint fast annihilation needs zero marked/partner projection; counterexample (1,1)·(1,-1)=0 does not imply original coordinate zero. The original archived text is retained alongside the separately sealed corrigendum and independent review. Ordinary-major degree d-1 detector in Section 1 is a different invocation; ordinary nonabelian stepdrop remains a premise. Prior frozen materials unchanged.

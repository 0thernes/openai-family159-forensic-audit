# Family 159 reconstruction companion, v1 (26 December 2026 UTC)

This additive companion preserves the historical forensic audit at [a8f4902](https://github.com/0thernes/openai-family159-forensic-audit/tree/a8f4902eac83186ab174692eb96d4ad922983853). It is a **source-bound reconstruction and replay preparation**, not a fresh build or external comparator acceptance of the upstream proof.

## Verified evidence

- [Manuscript map (PDF)](manuscript-map/Family159-Manuscript-Map.pdf), [TeX](manuscript-map/Family159-Manuscript-Map.tex), [source manifest](manuscript-map/exact-source-manifest.json): 30 manuscript objects plus 13 selected Lean/docs/config/license objects, 124 indexed theorem environments, 316 labels, 777 references and zero unresolved references. This mapping is not independent proof verification.
- [Rate-engine reconstruction](rate-audit/README.md): 25 pinned source files unchanged between the two source revisions. [Exact arithmetic controls](rate-audit/arithmetic-replay.json) reproduce scoped examples and countermodels; do not generalize them into a new asymptotic theorem.
- [Source closure graph](lean-graph/graph-3344da59.json), [prior graph](lean-graph/graph-adc7f124.json), [replay preparation receipt](lean-graph/prepared-replay.json): 4,775 upstream modules across three roots, 4,136 in the actual Conclusions closure. Both pinned graphs have identical source dependencies.
- [Independent minimal replay review](lean-replay-review/README.md), [receipt](lean-replay-review/review.json): all 4,136 target source hashes checked; zero recognized executable lexical trust/placeholder markers in the target closure; challenge definition bodies match 3/3 after whitespace normalization. This cannot replace the actual Lean kernel, full official comparator or peer review.
- [Portable replay receipt](PORTABLE-REPLAY-RECEIPT.json): regenerated eight artifact byte streams and the exact source preparation manifest from immutable upstream Git objects. Original/public byte hashes and portability edits are captured in [SOURCE_PROVENANCE.json](SOURCE_PROVENANCE.json). Historical receipt digests refer to original local bytes; public normalization to LF is explicitly recorded and does not rewrite those receipts.

## Mathematical and proof-status boundaries

The public manuscript's single-log quasipolynomial rate and the named quantitative Lean statement's double-log exponent are distinct. Both imply the selected reciprocal-sum consequence. The selected official comparator covers the reciprocal theorem only. Its specification intentionally has a placeholder, excluded from the actual source proof audit. A complete exact upstream Lean build and independent fresh-kernel/official comparator replay are not established by this companion. No new unconditional 4c coefficient, exact extremal value, proof of the manuscript's stronger rate, or Erdős #142 solution is asserted.

The independent elementary reciprocal-summability bridge is separately published at [0thernes/erdos-3-reciprocal-sums, exact commit 5f501ff](https://github.com/0thernes/erdos-3-reciprocal-sums/tree/5f501ff6617bc4317d2870ebed52b79dec5cc902). This separate archive does not verify the full upstream density source and is not duplicated here. Hosted CI status is distinct from repository publication.

## Reproduce with a local upstream Git object library

Python 3.9+ and Git suffice for these read-only source extraction and arithmetic steps. First obtain an authorized checkout of [openai/math](https://github.com/openai/math) containing both exact commits, 3344da59991ed94f9ba711217b29c1d760badfa6 and adc7f1241b42e322a6451854ab7e4b4c146bf78a. Run from this companion directory, choosing fresh output directories; scripts refuse to overwrite existing output. Run source scripts with assertions enabled (no Python -O).

~~~sh
python -B verify_reconstruction.py
python -B rate-audit/arithmetic-check.py --output ../replay-arithmetic
python -B rate-audit/bind-sources.py --upstream /path/to/math --output ../replay-rate
python -B manuscript-map/inventory.py --upstream /path/to/math --output ../replay-inventory
python -B lean-graph/dependency_graph.py --upstream /path/to/math --output ../replay-graphs
python -B lean-graph/prepare_replay.py --upstream /path/to/math --graph-dir ../replay-graphs --output ../replay-prepared
~~~

The final command extracts exact source objects into a new directory, creates a minimal Lake project with the exact upstream Lean/Mathlib pins and a source-only SHA manifest. The prepared source/replay receipt has the same content as the published historical preparation receipt; it includes a deliberate challenge specification but does not treat it as a solution. Follow the [minimal replay review](lean-replay-review/README.md) for compile/axiom/fresh-kernel stages and resource limitations. The official comparator uses the upstream Main solution module; the minimal Conclusions target is a distinct local audit.

All eight historical generated artifacts are reproduced byte-for-byte after CRLF-to-LF normalization. The prepared source manifest is identical. The verifier checks artifact hashes and key status consistency offline; all original frozen repository tests remain in force.

## Attribution and license

Upstream: OpenAI, [openai/math](https://github.com/openai/math), exact pins above, [Apache License 2.0 at the selected pin](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/LICENSE). The companion contains original audit commentary, independently written reproduction tools, source-object hashes, source/statement locators, and metadata, not a republication of upstream manuscript PDFs or large Lean source. Portable replay scripts extract exact upstream source from the reader's local Git object store; they copy the upstream license into the replay directory. Original companion material is distributed under the root repository LICENSE (Apache-2.0). Original upstream authorship is preserved; no claim of priority or independent discovery is made for Family 159.
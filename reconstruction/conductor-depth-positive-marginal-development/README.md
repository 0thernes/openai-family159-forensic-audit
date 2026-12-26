# Positive conductor-depth marginal for the actual Family159 conditioned transfer

[Original analytical proof (TeX)](paper.tex) · [PDF](paper.pdf) · [independent mathematical review](INDEPENDENT-REVIEW.md) · [source provenance](SOURCE-PROVENANCE.json).

At the existing post-model-comparison positive score and unchanged discounted target, replace each retained prime density with its actual nonnegative lower-conductor conditional expectation. The true lower-modulus polynomial law survives; each charge is controlled by the source's local Fourier estimates. For d=P-m>=2, E=ceil(P1), k>0, C*=2^k(D0D)^E, B a pre bound on the no-modular weight L1 and 0<s0<=min(S0,1), set Z=4k C* B/s0 and r_p=min(A_p,ceil(E/d)(b_p+e_p)+ceil(log_p Z)). The exact uniform product error is <=s0/(2B); the new score is >=S0/2. CRT gives a late modulus with log M <=ceil(E/d)log(D0D)+k log Z+sum log p. k=0 is trivial. The source's late slot recovery uses this M with the same rank and support radius 1/q_h; reserve another S0/4 for smooth spatial freezing.

This is a source-specific local analytical refinement under the existing model-comparison and charge hypotheses, not an integrated stronger headline proof. No unconditional elimination of Q from earlier comparison, no universal strict improvement of all parameter regimes, no new Lean, fresh independent kernel result, DOI, release, or external acceptance. Source author OpenAI and exact source commit remain credited. Original research and internal review are AI-assisted under Alexander Stephen Donahue's direction; internal review is not external peer review.

## Reproduce

- Offline: `python -B verify.py` checks every packaged member, both portable exact finite replays, and provenance. Original source pins and private predecessor manifests are metadata only for offline replay; no claim they were publicly packaged.
- Optional exact source: `python -B verify.py --upstream path/to/openai/math` reads the immutable Git source path at the stated commit and rechecks blob/SHA; no source execution or Lean.
- Original source-checked result and independent review result preserved, apart from line-ending/encoding normalization. Replays compare identical arithmetic counters while setting source_checked according to whether the optional source was actually read. The original private source manifests and exact member hashes are recorded separately from normalized publication bytes. Third-party raw source, private paths, logs and nonpublic data are not added.

See original [OpenAI 06-transfer source](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/foundations/06-transfer.tex), local Fourier lines 297-305, pre cap 541-555, discounted score 725-745, retained modulus 748-760, source late slot 761-803.

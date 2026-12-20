# Strong eigenstate thermalization in a fixed translation-invariant Floquet rule

Manuscript dated 20 December 2026 (`output/pdf/PC5219.pdf` and `strong-eth.tex`). The manuscript gives analytic proofs without mechanized proof-assistant formalization.

## Scope

* Theorem 1 treats every eigenvector, all degeneracies and the entire Hilbert space, for all sufficiently large lengths of the form 3^a 7^b with a ≥ 1, b ≥ 0. The relative gaps tend to zero. Infinitely many sizes are still omitted. The explicit upper bound decays as a negative power of log N.
* Theorem 2 works at every cell count m ≥ 1. On a ring of 4m six-level sites it specifies total occupation, the number of occupied intervals and ordinary translation momentum. The active dimension is 5^M with M/N tending to one. This is an atypical sector. A completely vacant state violates the analogous unrestricted statement.
* Theorem 3 excludes all sufficiently large multiples of 2q for every bounded-propagation translation-invariant generalized Pauli Clifford model of site dimension q. Its tests include separated sites and may depend on lattice size. In odd prime dimension the multiple q suffices.
* Thus the two positive results address the mathematical problem with a growing sequence of periodic lattices or an explicit symmetry resolution. The stronger formal target demanding every sufficiently large size AND the whole space for one rule remains open here. A sector or a cofinal sequence alone cannot certify that target.

The contribution relative to the prior sector construction and the prior Singer-cycle route is the unprojected five-state rule on an arithmetic sequence, the elementary two-charge extension, and explicit scope obstructions. Section 1 links to the public sources. These are research claims subject to expert verification. No private task text or external manuscript is included in the review archive.

## Suggested independent checks

1. Verify Lemma 6 over the field with 5^6 elements and the involution in Section 4, including torsion characters, support wraparound and the case that 5 divides the exponent e.
2. Attack the two-stage recovery of actual roots after elimination in Lemma 7. Check both the unique paired directions and the lift of the squared-product identity.
3. In Section 6 test whether a competing orientation or a term of smaller degree could give the same character coefficient in characteristic five.
4. In Section 7 check the interval with exactly one vacancy, the full momentum-sector projector and the O(k^2/N) error bound, including operators that change occupation.
5. In Section 8 verify the disappearance of scalar phases for repeated generators when q is even and the rank of the resulting invariant projector.

## Reproduction

Use ordinary Python 3 with assertions enabled. No external packages or network services are needed. Run in this directory.

    python3 check_lengths.py
    python3 check.py

The combined output is in verification.txt. The scripts check 140 arithmetic cases, 1,248 translated folded cycles, repeated operator identities for seven local dimensions, all generator matrix entries at N=3, and normalized sparse columns and sampled time patterns. They are consistency checks and do not establish the asymptotic theorem. At N=3 some sparse columns have zero h or vanishing tested commutators. This finite exception is printed explicitly.

Run bash build.sh to rebuild the PDF using pdfLaTeX with standard AMS, Latin Modern, color, hyperref, fancyhdr, geometry, microtype and booktabs packages, and Poppler utilities. Build metadata includes the local time, so checksums of new PDF builds may vary. To verify the delivered files before rebuilding use shasum -a 256 -c SHA256SUMS.

## Arithmetic & non-Clifford supplements

See [SUPPLEMENTS.md](SUPPLEMENTS.md), [output/pdf/PC5219-arithmetic.pdf](output/pdf/PC5219-arithmetic.pdf) (`arithmetic.tex`), [NONCLIFFORD.md](NONCLIFFORD.md), and `python3 -B check_density.py` (`density-verification.txt`).

## AI trajectory

- Chronological sanitized trace: [trace/session_trace.jsonl](trace/session_trace.jsonl) (62 UTC events across 2 sessions)
- Overview: [AI_TRAJECTORY.md](AI_TRAJECTORY.md)

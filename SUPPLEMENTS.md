# Second review package for PC5219

The first manuscript and its verification files are unchanged. Read README.md and output/pdf/PC5219.pdf first for the five-state circuit, the every-size sector solution and the separation from the stronger formal target.

## New proofs

1. output/pdf/PC5219-arithmetic.pdf and arithmetic.tex contain the arithmetic addendum. Section 2 proves the zero-density obstruction without any propagation bound and needs no positive theorem from the first manuscript. Section 3 tests an additional even-length obstruction. Section 4 extends the positive theorem using a smaller cyclic projection and explicitly needs the first manuscript. Section 5 gives a counting lower bound by a quadratic sieve.
2. NONCLIFFORD.md treats three larger classes of circuits. The bounded-power reduction applies to entire periods, including ones whose individual gates need not meet any of the stated symmetry conditions.
3. These files contain proposed mathematical proofs. There is no claim of a formal verification, a complete all-sizes unrestricted solution, or exhaustive literature priority.

## Independent review targets

* Check the cancellation of all phase characters on the cyclic code, even in characteristic two. The Weyl multiplication scalar is already one on that code.
* Check the sparse six-site witness for even lengths and the centered-Weyl convention.
* In Section 4 distinguish the two groups carefully. Sparse autocorrelation uses the actual modulus N. The mode direction test uses L = N/g. Each formal monomial coefficient retains the original full N-th root.
* In the counting argument check the uniform sieve estimate, the choice of the powers of three and the passage from dyadic bands to any large X. The successful set depends on the desired slowly varying loss f.
* For the separate non-Clifford obstructions, check that the antiunitary is a symmetry of a bounded power of the period up to phase. A time-reversal relation by itself does not suffice.

## Reproduction

Verify the extracted files with shasum -a 256 -c SHA256SUMS before rebuilding. Use the first manuscript's instructions in README.md, then run the following commands in this directory.

    PYTHONDONTWRITEBYTECODE=1 python3 check_density.py
    bash build_arithmetic.sh

The arithmetic test uses check.py from the first manuscript. All three Python scripts are standard-library only. The small examples in density-verification.txt test consistency, and they are independent of the asymptotic argument. The second PDF was compiled without warnings, rendered and visually inspected.

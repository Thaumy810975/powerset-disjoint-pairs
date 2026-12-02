# Disjoint pairs in partitions of the nonempty powerset

## Problem Statement

Partition the nonempty subsets of an $n$-point set into exactly $n$ nonempty blocks. Each point lies in members of at most $m$ blocks. Let $F(n,m)$ be the least number of unordered disjoint pairs lying in the same block. [Original problem by Fabius Wiesner, MathOverflow 455610](https://mathoverflow.net/questions/455610/lower-bound-for-couples-of-disjoint-sets-in-some-partitions-of-the-power-set).

## Main Result

For all $n\ge3$ we prove Wiesner’s conjecture $F(n,n-1)=1$ and compute the other extreme $F(n,2)$ exactly.

```math
F(n,2)=\frac{3^n-2^{n+1}+1}{2}-(2n+1)2^{n-2}+\binom n2+2n.
```

[English paper (PDF)](proof.pdf) · [LaTeX source](proof.tex) · [中文证明](中文证明.md)

## How to Verify

Run `python3 verify.py` with Python 3.10 or later. The program checks both constructions through $n=11$ and certifies the minima for $(n,m)=(3,2),(4,2),(4,3)$ by exhaustive search. The output matches [certificate.txt](certificate.txt) and ends with `PASS: constructions and small exact minima.` The all-$n$ arguments are in the paper. Run `tectonic proof.tex` to rebuild the PDF.

## Proof Overview

When each point misses a color and the singletons have distinct colors, following missing colors gives a cycle. The cycle's vertex set must be colored by a singleton outside the cycle, producing the required disjoint pair. When each point sees at most two colors, the supports of all blocks besides the one containing the full set are pairwise disjoint. Their sizes reduce the problem to two configurations, which can be compared by exact counting.

## AI Assistance Disclosure

Zhang Weizhi directed the investigation. OpenAI Codex developed the proofs, wrote and ran the verification program, and drafted the materials. The work is available for independent review. No independent human review has been recorded.

## License

The code is available under the [MIT License](LICENSE). The paper and documentation are available under [CC BY 4.0](LICENSE-CC-BY-4.0.txt).

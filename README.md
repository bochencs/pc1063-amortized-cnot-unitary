# PC-1063: exact polynomial amortized CNOT complexity

`main.pdf` is the paper and `main.tex` its source. The stated bound is
O((n+1)^33) per register for arbitrary unitaries and O(n²) for diagonals.
The theorem is nonuniform. Its batch size and clean space may be enormous;
it gives no polynomial-time classical algorithm for finding the gate angles.

## External input

The explicit exponent uses Proposition 6.2 of OpenAI, *Polynomial-Time
Unitary Synthesis from a Boolean Oracle* (October 5, 2026), before Boolean
compilation. The last section gives another derivation of polynomiality from
Theorem 1.1 of the same preprint. These are not independent source papers.
The exactification, amplification and batching arguments are in `main.tex`.

Pinned source: [paper PDF](https://raw.githubusercontent.com/openai/math/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Polynomial-Time-Unitary-Synthesis-from-a-Boolean-Oracle-October-5-2026/paper.pdf).
SHA-256: `198849e472386b7a14e8cd7ff52e8ec305c1b6ebc596ec846bcd947bb04b101c`.

## Reproduction

From this directory, run `sha256sum -c SHA256SUMS` and `python3 verify.py`
(Python 3.10 or newer, standard library). The checks exhaust all batches of
two one-bit words and four two-bit words, plus four larger examples. A small
fixed bubble network substitutes for AKS to test the routing identity. A
rational orthogonal example tests the full amplification including leakage.
These checks do not prove the general theorem or verify the external input.

Build in a separate directory with pdfLaTeX, `geometry`, AMS and Latin Modern:

```sh
build=$(mktemp -d)
for pass in 1 2 3; do
  pdflatex -halt-on-error -output-directory="$build" main.tex || exit 1
done
qpdf --check "$build/main.pdf"
```

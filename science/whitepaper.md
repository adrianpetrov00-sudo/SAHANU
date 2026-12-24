# SAHANU: a lexicographic model of numbers, dimensions, universes and multiverses

**Petrov Adrian-Marian** · Technical whitepaper for version 2.4.0 · 24 December 2026

*Prepared with AI assistance at the author's direction. Not peer reviewed. Code and data: github.com/adrianpetrov00-sudo/SAHANU, AGPL-3.0-only with attribution terms.*

## Abstract

SAHANU is a formal model with one rule: a whole position contains parts that never run out, and only after all of them comes the next whole position. The rule is applied at four levels, called number, dimension, universe and multiverse. We state the model as a lexicographic order on eight rational coordinates, prove its basic properties, and describe an engine that computes with it exactly. We then attach working definitions that let the order meet geometry and simple physics: a curve for every subdimension, an orbit between three and four dimensions, and a clap in a dimension that need not be whole. The order itself is known mathematics. What the project adds is the vocabulary, the assignment of levels, and the resulting experiments. Nothing here is a claim about physical dimensions or universes.

## 1. How to read the claims

| Label | Meaning |
|---|---|
| Rule | Chosen by the author. Neither true nor false |
| Proposition | Follows from the definitions, with a proof |
| Known | Established by others before this project |
| Working definition | A reading that makes a question computable. It can be replaced |
| Computed | Output of the published code |
| Open | Undecided or unexplained |

Artistic pictures and films made for SAHANU are illustrations. They are not evidence.

## 2. The Ladder

**Definition 1 (Rule).** An *address* is a tuple a = (M, m, U, u, D, d, N, n), where M, U, D, N are whole numbers from 1 and m, u, d, n are rational numbers from 0. We write it as `M1[m] U1[u] D3[d] N8[n]`. Capital letters are *positions*, lower-case letters are *parts*.

**Definition 2 (Rule).** Addresses are compared from the left. The first coordinate that differs decides.

**Definition 3.** A *walk* of s steps of size q > 0 at one level adds s·q to the part of that level. A *jump* by k at one level adds k to the position of that level, sets its part to 0, and sets every lower level to position 1 and part 0.

**Proposition 1.** The order is total. *Proof.* It is a lexicographic product of total orders. ∎

**Proposition 2 (no walk reaches the next position).** Let b come from a by any finite number of walks at one level. Then b comes before the address that a reaches with a jump at that level. *Proof.* A walk leaves the position of its level and everything to the left unchanged. The jump raises that position by at least 1, and this coordinate is compared before the part. ∎

**Proposition 3 (no smallest part and no last part).** Inside every position, for each part p > 0 there is a smaller part above 0, and for each part there is a larger one. *Proof.* Take p/2 and p + 1. ∎

**Proposition 3a (always something between, always something after).** Between any two different addresses there is another address, and after every dimension there is a next one. *Proof.* Let a < b differ first at coordinate i. If i is a part, take the average and set every later level to position 1 and part 0. If i is a position, raise the part that follows it in a by 1. The result lies strictly between. A jump gives a later dimension. ∎

**Proposition 3b (no dimension closest to GPT).** Put dimension D at D/(1+D) on a line and GPT at 1 (Working definition). Every dimension lies before GPT and each one lies closer than the one before. So no dimension with a number is the closest. *Proof.* D/(1+D) < (D+1)/(D+2) < 1. ∎ The author's rule that there is a dimension closest to infinity is therefore read as a direction that can be followed without end.

**Proposition 4 (the order alone forgets the levels).** The set of all addresses, with the order of Definition 2, is isomorphic to the non-negative rational numbers. *Proof.* The set is countable, has a least element, and has no greatest one. It is dense: let a < b differ first at coordinate i. If i is the last coordinate, take the average of the two parts. If not, raise the last part of a by 1. The result is above a and still below b. By Cantor's theorem on countable dense orders the claim follows. ∎

Proposition 4 matters for honest reading. The levels are extra structure that the author puts on the order. They cannot be recovered from the order alone.

**Proposition 5 (whole steps).** Restrict every part to whole numbers. Then the order type is ω⁸, so the order is well-founded and every strictly descending path is finite. *Proof.* It is the lexicographic product of eight copies of ω. Well-ordering is Cantor's result. ∎

With fractional parts this fails, because 1, 1/2, 1/4, … descends for ever.

**Adding walks (Known).** Finite steps and whole levels add like ordinals. In Ladder terms 1 + 8 = 8, while 8 + 1 = `8[1]`. Order of addition matters.

**Lying numbers (Rule).** Numbers lean at 90° in 3D, 75° in 4D and 45° in 5D. A lying 8 looks like the sign ∞ and is still the finite position 8, followed by 9.

**Limit (Rule).** A true infinity lies beyond every walk and every jump. It has no address.

## 3. Working definitions

**Dimension of a subdimension.** Give subdimension nD[x] the dimension n + x/(1+x). This keeps the order: as x grows without end the value rises towards n + 1 and never reaches it. The map is an order isomorphism from all pairs (n, x) to the rational numbers from 1. Many other maps would do.

**Shape.** Draw 1D[x] as a Cesàro curve whose similarity dimension is 1 + x/(1+x). Each segment is replaced by four segments of ratio r = 4^(−1/D).

**Angles above 5D.** The drops 15° and 30° are continued as 45°, 60° and so on. Then the angle in dimension k is 90 − 15·(k−3)(k−2)/2 degrees, modulo 360. The sequence repeats every 48 dimensions, and its fourth value is 0°, so numbers would stand upright in 6D. The author has not fixed this.

**Speed.** The author's starting speed is 2,997,924,580,000,000 steps per second. A growth of 10³⁰ per dimension has been used as an example and is not a rule.

## 4. Computed results

### 4.1 Counting

The engine visited every dimension from 1D to 1,000,000D with 13 stops in each: 999,999 jumps and 12,999,988 stops, all strictly in order. The path has a SHA-256 fingerprint in `count-to-1000000D.json`. A second run started in dimension 10²⁴, called 1 quadrillion on the long scale, and visited 100,001 dimensions from there, also strictly in order. Neither run is a border: `count` can start in any dimension. In a separate check, 200,000 random addresses were written, read back and compared without an error.

### 4.2 Shapes

| Subdimension | Defined | Box counting |
|---|---|---|
@SHAPES

Box counting does not use the definition. It overestimates by a few hundredths on drawings of this depth.

### 4.3 Orbits between 3D and 4D

Let attraction fall as 1/r^(d−1). For a nearly circular orbit the angle between two closest points is 2π/√(4−d) (Known, from Newton's work on turning orbits). With d = 3 + x/(1+x) this becomes √(1+x) turns.

| Subdimension | Law | Flown by the engine |
|---|---|---|
@ORBITS

Read backwards, the measured motion of Mercury leaves room only for x below about 1.1·10⁻¹¹, if every remaining uncertainty is put into x. Hall's exponent of 1894, which was meant to explain Mercury, corresponds to `3D[0.00000016]`. General relativity explains the same motion without it.

### 4.4 A clap

The engine solves the radial wave equation in dimension d with a finite-volume grid and measures what is left after a short pulse has passed, relative to its peak.

| Dimension | Left after the clap |
|---|---|
@CLAPS

The exact answer for 3D, 5D and 7D is zero (Known, Huygens' principle, for a pulse that has ended). The small values there show the error of the grid.

### 4.5 Many dimensions

Two people who rate 70 songs at random stand at 90° ± 7° (Known behaviour of random directions). The ball in the middle of a box with unit balls in its corners has radius √d − 1, so it leaves the box above 9D (Known).

### 4.6 The digits of the world

The average of 600 digits from 60 writing systems correlates best with the Bengali 4, which is written like an 8 (0.713, against 0.644 for the western 8). The control, 590 letters from the same fonts, reaches 0.568 with its best digit. The result depends on scaling: at equal scale the Bengali 4 came first in 387 of 400 resamplings, and in 70 of 400 when every digit was stretched to equal height. Why digits behave this way is Open.

## 5. The engine

Addresses use Python integers and fractions, so the order is exact and has no rounding. Geometry, orbits and waves use double precision. One layer checks inputs and wraps every answer with its basis. The command line, the MCP server, the agent skill, the npm launcher and the browser application all call this layer. There is one copy of the mathematics.

Limits belong to one call on a computer and not to the model, which has no largest number. One call holds whole numbers of up to 4,000 digits and addresses of up to 40,000 characters, and visits up to 1,000,000 dimensions one by one, starting anywhere. Orbits accept any subdimension. They are flown up to `3D[5000]`, and above that only the law is given. Waves run from 1D to 12D.

All rules of the author, 54 entries, are stored in `rulebook.json` with the words of the notes, an explanation and a status. The document, the website and the tools read this one file.

## 6. Benchmarks

@MACHINE Median of five runs.

| Task | Seconds |
|---|---|
@BENCH

These are timings of one machine. They are not a comparison with other software.

## 7. Limitations

1. The model is a choice. Its rules cannot be confirmed or refuted by observation.
2. Because of Proposition 4, statements that need levels do not follow from the order.
3. The map from subdimension to dimension is a convention. A different one changes the numbers in sections 4.2 to 4.4, but not the physics behind them.
4. Orbits use one light planet and a fixed centre. Claps use an ideal medium without walls or loss.
5. The font survey used the open fonts that were available. Other fonts give other values.
6. Novelty was checked with short searches only. Absence of a match is not proof of novelty.
7. No printed horn or funnel has been measured for this project yet.

## 8. Open questions

- Why does the average of all digits look like an 8 and the average of letters not?
- Which rule should fix the angles above 5D?
- Is there a natural map from subdimension to dimension, singled out by a property that the author cares about?
- Does a printed 5D horn show the predicted loss of low notes?

## 9. Reproduce

```
pip install sahanu
sahanu check
sahanu count 1000000
sahanu shape 1/3 --no-points
sahanu orbit 3
sahanu clap 4
sahanu discover
```

From the repository: `python test_ladder.py`, `python test_discoveries.py`, `python tools/benchmark.py`. The digit survey is stored in `discoveries.json`. Its fonts are not included.

## References

1. G. Cantor. Beiträge zur Begründung der transfiniten Mengenlehre. *Mathematische Annalen* 46 (1895) and 49 (1897).
2. I. Newton. *Philosophiæ Naturalis Principia Mathematica*, Book I, Proposition 45 (1687).
3. A. Hall. A suggestion in the theory of Mercury. *Astronomical Journal* 14 (1894).
4. P. Ehrenfest. In what way does it become manifest in the fundamental laws of physics that space has three dimensions? *Proceedings of the Amsterdam Academy* 20 (1917).
5. J. Hadamard. *Lectures on Cauchy's Problem in Linear Partial Differential Equations* (1923).
6. R. S. Park and others. Precession of Mercury's perihelion from ranging to the MESSENGER spacecraft. *Astronomical Journal* 153 (2017). doi 10.3847/1538-3881/aa5be2.

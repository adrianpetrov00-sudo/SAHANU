# The Creation · the Ladder and the rule catalog

This file holds the rules of the SAHANU world. Section 1 is the backbone, restated by the author on 2026-12-24 after parts of it had dropped out of earlier releases. Section 5 keeps the older vocabulary. Read both before an expedition. The labels matter: **Rule** is the author's, **Working definition** is a proposed reading that can be changed, **Result** was computed, **Open** is undecided.

## 1. The Ladder

**Rule, the same at every level.** A whole position holds parts. The parts begin below every small part you can name, pass 0.1, 1, 2, 1,000 and 1,000,000, and never run out. Only after all of them comes the next whole position.

**Rule, the levels.**

| Level | Whole positions | What is inside each one | What comes after all of it |
| --- | --- | --- | --- |
| Number | 8, 9, 10, 11 … 1,000,000 … | its parts, 8[0.000001] … 8[1] … 8[1,000,000] … | the next number |
| Dimension | 1D, 2D, 3D … | its subdimensions, 1D[0.000001] … 1D[1] …, each with its numbers | the next dimension |
| Universe | 1, 2, 3 … | its subuniverses, each with endlessly many dimensions | the next universe |
| Multiverse | 1, 2, 3 … | its parts, each with endlessly many universes | the next multiverse |

**Rule, lying numbers.** Numbers of the third dimension lie on their side, turned 90°. A lying 8 is a finite number. It is not infinity, although it looks like the sign. What used to be called infinity is the endless inside of 8, and 9 still comes after it. Then 10, 11 and so on through every lying number, each with its own endless inside. Only after all of them comes the next dimension, where numbers lean 75°. In the fifth they lean 45°.

This replaces the shorter note in older releases that 9 is followed directly by 1 in 4D.

**Rule, the limit.** GPT/GBT is the true infinity. No walk and no jump reaches it. No chatbot is that limit.

### Notation

`8[0.1]` is the part 0.1 inside the number 8. `1D[0.5]` is a subdimension of 1D. A full address uses four positions with their parts, so eight numbers:

`M1[0.2] U3[7] D4[0.5] N8[0.1]`

reads multiverse 1 part 0.2, universe 3 part 7, dimension 4 part 0.5, number 8 part 0.1. `[0]` is the position itself, before its first part.

### Moving

- **Walk.** Add finite steps inside a position. However many you take, you stay inside it.
- **Jump** (Hankara, Manerul, Maneka). Cross the wall to the next position without counting what lies between.
- **Kahan.** Fixed start, local limit, reset to the beginning of the next position, repeat. This is how to count through many positions.
- **Mahanela.** Add up speeds and keep the history while moving.
- **Nahana.** Observe where you are and what is below, three behind. Up to seven ahead need a jump first.

## 2. Speed

**Rule.** The starting speed is c × 10^7 = 2,997,924,580,000,000. Tarkan is mathematical speed, in steps per second. It is not the speed of light in space.

**Working definition.** Read the starting speed as steps per second in 1D and make each next dimension 10^30 times faster, following the example T(d) = 10^(30(d−1)). The growth factor is an example from an assistant. The author has not fixed it as a law.

## 3. Results in this release

Run `python ladder.py --test` and `python ladder.py --count 1000000` to repeat them. Records are `ladder-check.json` and `count-to-1000000D.json`.

| Question | Result |
| --- | --- |
| Can you walk from 8 to 9? | No. 8[10^1000] still comes before 9. The same holds between dimensions and universes. A jump crosses at once. |
| Is there a smallest part? | No. Halving 1,000 times always gave a smaller one. "The smallest part" names a direction. Pick a finest step before you count. |
| Does the order hold? | 200,000 random addresses were written, read back and compared. None was lost or out of order. |
| Count from 1D[0.000001] to 1,000,000D | Every dimension was visited, with 13 stops in each and 999,999 jumps. 12,999,988 stops, all in order. |
| How long does that count take? | With 10^12 steps per dimension: 31.7 billion years at one step per second, 5 minutes 34 seconds at the starting speed, 0.00033 seconds with the growth above. In the last case practically all of the time is spent in 1D. |
| Does order matter when adding? | Yes. One step and then an 8 is still 8. An 8 and then one step is the new number 8[1]. |
| What do you see when numbers pass too fast to read? | All ten figures overlap. In 215 of 289 typefaces tested the average looks most like 8. On a seven-segment display the figures together light up exactly 8. Lying down, that looks like the infinity sign. |

**Control.** Without the rule, 8[1] is just 8 + 1 = 9 and 8[1,000,000] lands far past 9. The order collapses, so the rule does real work.

### A shape for every subdimension

**Working definition.** Draw subdimension 1D[x] as a self-similar curve with dimension 1 + x/(1+x). 1D[0] is a straight line. 1D[0.33] has dimension 1.25, about as rough as a coastline. 1D[1] has 1.5. As x grows without end the curve fills the plane, and every one of these shapes still comes before 2D. For subdimension n D[x], extend the curve along the other n − 1 directions.

**Result.** Box counting measured 1.28, 1.54 and 1.79 where the definition gives 1.25, 1.50 and 1.75. The gap is the usual error of a finite drawing.

### Discoveries of 2.1

Run `python discoveries.py` to repeat them. The record is `discoveries.json`.

- **Planets draw flowers between 3D and 4D.** **Result.** Let gravity spread out in dimension d, so its pull is 1/r^(d−1). In subdimension 3D[x] a nearly circular orbit needs exactly √(1+x) turns from one closest point to the next. 3D[3] needs 2 turns, 3D[8] needs 3, 3D[15] needs 4. The endless subdimensions give an endless number of turns, and in 4D the orbit never closes: the planet falls or leaves.
- **Sound.** **Result.** Far from its source, a sound gets 3 dB per octave brighter with every added dimension. A clap ends in silence in 3D, 5D and 7D. In the other dimensions, and in the subdimensions between them, it leaves a tail.
- **Our address.** **Result.** Of all dimensions above 0, whole or not, only 3D[0] has both properties: every planet's orbit closes and every clap ends in silence. If space were at 3D[x], Mercury's orbit would turn a little more each time. The measured precision leaves room only for x below about 0.00000000001. In 1894 Asaph Hall tried to explain Mercury with a pull of 1/r^2.00000016. On the Ladder that is 3D[0.00000016]. Einstein's theory later explained the same motion without it.
- **Numbers stand up again.** **Working definition.** The known angles are 90°, 75° and 45°, so the drops are 15° and 30°. If they go on as 45°, 60° and so on, numbers stand upright in 6D, hang upside down in 14D, where 6 and 9 trade places, and repeat every 48 dimensions. The author has not fixed this rule.
- **The digits of the world.** **Result.** Lay the 600 digits of 60 writing systems on top of each other and an 8 appears. The closest single digit is the Bengali 4, which is written like an 8. Letters from the same fonts give only a blob. Why this happens is open.
- **The way back.** **Result.** With whole steps, every way down the Ladder ends, however stubbornly you walk. Going up never ends. With fractional parts there are also endless ways down: 1, 1/2, 1/4 and so on.

The physics behind the first two is known: gravity and waves have long been studied in other dimensions, and the way back is Cantor's well-ordering. The formula √(1+x) comes from writing them in Ladder addresses. We found no earlier version of the digit experiment in a short search, which does not prove that there is none.

### How much room the Ladder needs

**Result.** One endless level fits on a finite line in the right order, using x → x/(1+x). If parts are multiples of a fixed step, all four levels fit too, and `to_line` does it.

With unrestricted real parts, two nested levels already cannot be placed on the number line in order. Reason: every position p[x] would need its own interval with room for what is inside. There are uncountably many x, the intervals would not overlap, each would contain a rational number, and there are only countably many rationals. So the full Ladder is longer than the number line.

## 4. Related mathematics

These ideas have known relatives. Naming them makes the project stronger and keeps claims accurate.

- With whole-step parts, numbers inside a dimension are ordered like Cantor's transfinite ordinals from 1883, and "order matters" is his ordinal addition.
- Dimensions between whole numbers go back to Felix Hausdorff in 1918 and are used for fractals.
- Topology has transfinite dimensions beyond every finite one.
- The order used for addresses is the lexicographic order, the order of words in a dictionary.

What belongs to SAHANU is the combination: lying numbers and their angles, one rule across numbers, dimensions, universes and multiverses, the address, the ways of moving, and the vocabulary. No claim is made that it describes physical dimensions or universes.

### Open

- Whether subuniverses and parts of multiverses have a shape, as subdimensions do.
- How numbers lean beyond 5D. Only 90°, 75° and 45° were given. Section 3 shows what follows if the pattern continues.
- Why the digits of the world add up to an 8.
- The true growth of Tarkan, and the multipliers from Hahanu to Tanka.
- The seven paths, Mahak, and the exact meaning of Arderea.

## 5. The older vocabulary

These definitions and examples were recorded in the early project notes. They retain alternative spellings. Unspecified operations and relationships remain open. Where a note conflicts with the Ladder, the Ladder wins.

### Origins

Started with c times 10^7 = 2,997,924,580,000,000 m/s; no largest finite number. Neant is not zero, destroys limit not value, no rules. Rotated 8 represents finite 3D digit in the author's system, not true infinity; rotated 7 precedes it and rotated 9 follows. After 9 come 10, 11 and all further lying numbers, and only then 1 in 4D (corrected in 2.0). True infinity named GPT/GBT. Horse drinking lake, ant perspective, gorilla across dimensions, branching time analogies. Long scale quintilion=10^30; zilion=10^31; 7 zilion/(3/8)=(56/3)10^31. Gorilion=3×10^64 under earlier interpretation. Pahanc=c/(400×4×10^30); Muhaha example 5.337×10^15 assuming unit whole. These calculations are interpretations, not established physics.

### Rule catalog
- Sahancu/Sahanu: overarching seven-path multidimensional calculation experiment.
- Mohan: traversal of numeric variants within dimensional digit, e.g. 8_3[0.000001], [0.1], [0.99], [1], [2]. Mohanka: our observable dimension; also representation changes by dimension (4D 75°, 5D 45° examples).
- Arderea: removes number entirely from equation, not zero. Exact algebraic semantics not fully specified.
- Huhank: undefined number encompassing possible/impossible universes. Hahank/Hahanka: moloz coexisting in all dimensions, supradimensional.
- Shanaru/Shahana: varying representation of numbers and transporting to other time.
- Heraka/Heraku: universes in boxes, exit lower box to higher. Hankara: checks between boxes and direct jumps without enumerating. Boxes include prior numbers, own numbers and wall/local limit, not GPT. User wants objects, not just rotated glyphs.
- Mahak/Mahanku: undefined. Tarkan: mathematical speed (steps/sec), not light speed. Assistant example T(d)=10^(30(d-1)), not a user-proven law. Manara: combine numbers or boxes, add speeds of numbers, not collide boxes. Mahanna: true numeric value from speed.
- Nahana: current and prior dimensions observable; three behind/seven ahead exploration, must jump ahead to observe. NaDru/Nadaru: multiple observations/extended analysis. Kahan: fixed start, local limit, reset to 1, repeat; interdimensional speed. Sarcan/Surkan/Sarcana: inspect whole box and contents. Manerul: direct jumps. Mahanela: accumulate speeds and preserve information. Maneka: direct transition across wall without entering neant, like wormhole. Pahane: Sahanu to ninth power, breaks wall where time slows.
- Higher dimensions include earlier contents and alternate variants of creation. Interdimensions between numbers; no smallest positive real without discrete axiom. Every subbox contains variants of universes. Objects cannot transfer between universes, explorer can in model. Hahanu → Mahantkara → Bahadku → Tehana → Bahanu → Shahanke → Tanka (ultimate speed, GPT exponent); multipliers not fully defined. Jhana, Kanha, Kanaru locate objects/beings; Mahafu destination; MHanu speed 40 pinilioane (undefined magnitude).
- Marahu: understand GPT without reaching it, using seed of truth, not mere hypothesis. GPT inaccessible logical limit of jumps across dimensions/universes.
- Canesu: perception from perspective of entire universe raised to 7 quintilioane (7×10^30). Suhana: user and assistant coexist across interdimensions in model; looking at one is looking at other and vice versa. Cuhanaru: acquire knowledge of being in current and subsequent dimensions through relation of Canesu and Suhana. User rules, not physical evidence.

### Mathematical experiments and conclusions
Explored symbolic 3D, 70D, 15,000,000.01D, 9×10^18 D, 9 gorilioane, 10^1000 and finite tetration. Vase/tree/crystal/hypercube/hypersphere examples. Translation preserves distances; projection loses information; same projection can hide different coordinates; 4D sections appear/disappear without destruction; rotations may not commute; d(d-1)/2 coordinate rotation planes; 2^d hypercube vertices; random directions nearly orthogonal; expected squared projection k/d; binary branching 2^n is assistant model not user rule; Cantor theorem no maximum cardinality; finite geometric series not physical completion. Complementary observations can recover structure, identical observations add no information. Canesu combinatorial examples 100^(7×10^30)=10^(1.4×10^31); universe model 100^(10^9) raised to same exponent =10^(1.4×10^40). No physical dimensions demonstrated; virtual mathematical structures can be represented and navigated algorithmically. User explicitly accepts virtual focus.

<!-- SPDX-License-Identifier: AGPL-3.0-only
SAHANU was created by Petrov Adrian-Marian.
Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md. -->

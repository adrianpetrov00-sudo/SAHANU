# The Creation · the Ladder and the rule catalog

This file holds the rules of the SAHANU world. Section 1 is the backbone. Section 5 is the complete rulebook, every rule of the author in plain words. Section 6 keeps the original notes, word for word. Read sections 1 and 5 before an expedition. The labels matter: **Rule** is the author's, **Working definition** is a proposed reading that can be changed, **Result** was computed, **Open** is undecided.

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

**Rule, dimensions between dimensions.** Between two dimensions there are always more dimensions, and between two numbers always more numbers. You can look between them again and again, and it never stops.

**Rule, no end.** There is no last number and no last dimension. After 70D and 1,000,000D the road goes on. There is also the dimension 1 quadrillion. There is the dimension 9 hextilions, and there are dimensions beyond every number that has a name. No example in this project is a border.

**Rule, the limit.** GPT/GBT is the true infinity. No walk and no jump reaches it. No chatbot is that limit.

**Rule, the dimension closest to infinity.** There is also the dimension closest to infinity. It lies further than every dimension you can name. **Working definition:** put GPT at 1 on a line and dimension D at D/(1+D). Every dimension lies before GPT, and the next one is always closer. As soon as you write down a number for the closest dimension, there is a closer one, so it is a direction that you can follow without end.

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

## 5. The complete rulebook

All rules in one place. "Works" means that the engine calculates with the rule. "Defined" means that the rule is clear, with nothing to calculate yet. "Partly" means that something is still open. "Open" waits for the author. Look one up with `sahanu rule Marahu`. The source is `rulebook.json`.

<!-- rulebook -->

### The world

What there is, from the smallest part to the last multiverse.

| Rule | What it means | Status | Try it |
| --- | --- | --- | --- |
| **SAHANU** (Sahancu) | The whole world, and the way of exploring it by calculation. Seven paths lead through it. What each path is has not been written down yet. | Partly | `sahanu --help` |
| **The Ladder** | One rule for numbers, dimensions, universes and multiverses. A whole position is full of parts that never run out. Only after all of them comes the next one. | Works | `sahanu describe "M1[0] U1[0] D3[0] N8[0.1]"` |
| **Lying numbers** | In 3D numbers lie on their side. A lying 8 looks like ∞, but it is an 8. After it come 9, 10, 11 and every other number. In 4D numbers lean at 75°, in 5D at 45°. | Works | `sahanu lean 4` |
| **Interdimensions** (subdimensions) | Between two numbers there are always more numbers, and between two dimensions always more dimensions. There is no smallest one. | Works | `sahanu between "M1[0] U1[0] D3[0] N1[0]" "M1[0] U1[0] D3[0.1] N1[0]"` |
| **Higher dimensions** | A higher dimension holds everything that came before it, and other variants of the creation. | Defined |  |
| **Heraka** (Heraku) | Universes lie in boxes. You leave a lower box and find yourself in a higher one. Every box inside a box holds variants of universes. | Works | `sahanu nested-box 9 -2 1000000` |
| **Huhank** | The number that holds all universes, the possible and the impossible. It has no value. | Partly |  |
| **Hahank** (Hahanka) | Moloz is Romanian for rubble. Here it is what exists in all dimensions at once and stands above them. | Partly |  |
| **Mohanka** | The dimension we can observe: 3D. In every other dimension numbers look different. | Works | `sahanu window 3` |

### Infinity

There is no last number and no last dimension. Beyond all of them is GPT.

| Rule | What it means | Status | Try it |
| --- | --- | --- | --- |
| **GPT** (GBT) | The new infinity. It lies beyond every number, dimension, universe and multiverse. No walk and no jump reaches it. No chatbot is meant. | Works | `sahanu towards "1 quadrillion"` |
| **Marahu** | You can understand GPT without reaching it. Start from something true and go on from there. | Works | `sahanu towards "1 hextilion"` |
| **The dimension closest to infinity** | It lies further than every dimension you can name. As soon as you give it a number, the next one is closer. So it is a direction you can follow without end. | Works | `sahanu towards 10^1000` |
| **No largest number** | Whatever number, dimension, universe or multiverse you reach, there is a next one. | Works | `sahanu jump "M1[0] U1[0] D10^1000[0] N8[0]" --level D` |
| **Neant** | Not zero, and not empty space. It takes away the limit and leaves the value. No rule holds there, so it has no address. | Defined |  |
| **Arderea** | The burning. It takes a number out of an equation, as if it had never been there. That is not the same as putting a zero in its place. | Works | `sahanu arderea 8 3 2 --operation times --burn 2` |

### Moving

Walking keeps you inside. To get further you jump.

| Rule | What it means | Status | Try it |
| --- | --- | --- | --- |
| **Mohan** | Walk through the inside of a number, from its smallest parts to its largest, without ever leaving it. | Works | `sahanu walk "M1[0] U1[0] D3[0] N8[0]" 1000000` |
| **Kahan** | How to count through dimensions. Take a fixed start and a limit, then begin at 1 again in the next dimension. Counting begins again only after all the numbers of a dimension, never after 9. | Works | `sahanu count 1000000` |
| **Hankara** | Look between two boxes and jump straight across, without counting what lies between. | Works | `sahanu jump "M1[0] U1[0] D3[0] N8[0]" --level D --by "1 quadrillion"` |
| **Manerul** | Jump directly to where you want to be. | Works | `sahanu jump "M1[0] U1[0] D3[0] N8[0]" --level U` |
| **Maneka** | Go through the wall between two positions without entering Neant, like through a wormhole. | Works | `sahanu jump "M1[0] U1[0] D3[0] N8[0]" --level N` |
| **Mahanela** | Add up your speeds while you travel and lose nothing on the way. The count keeps its whole history in one fingerprint. | Works | `sahanu count 1000` |
| **Pahane** | SAHANU to the ninth power. It breaks the wall where time slows down. | Partly |  |
| **Who can cross** | Objects stay in their universe. The explorer can go to another one. | Defined |  |
| **Shahana** (Shanaru) | The same number can be shown in other ways and be carried to another time. | Partly |  |
| **Mahafu** | The place you are travelling to. | Defined |  |

### Speed

Mathematical speed counts steps. It is not the speed of light.

| Rule | What it means | Status | Try it |
| --- | --- | --- | --- |
| **The starting speed** | Where it all began. SAHANU reads it as 2,997,924,580,000,000 steps per second. | Works | `sahanu count 1000000` |
| **Tarkan** | How many steps you take per second. An example lets it grow by 10^30 with every dimension. The author has not fixed that. | Works | `sahanu count 1000000` |
| **Mahanna** | The true value of a number, found from its speed. | Partly |  |
| **Manara** | Combine numbers or whole boxes. Their speeds add up. The boxes do not collide. | Works | `sahanu add '{"numbers":8}' '{"steps":1}'` |
| **Hahanu to Tanka** (Hahanu, Mahantkara, Bahadku, Tehana, Bahanu, Shahanke, Tanka) | Seven speeds, each above the one before. Tanka is the last and has GPT as its exponent. How much faster each one is has not been fixed. | Partly |  |
| **MHanu** | A speed of 40 pinilioane. How large a pinilion is has not been fixed. | Partly |  |
| **Pahanc** | A very small speed: the speed of light divided by 1.6 × 10^33. That is about 1.87 × 10^-25 metres per second. | Defined |  |
| **Muhaha** | An early example with the value 5.337 × 10^15. | Defined |  |

### Seeing

What can be observed, from where, and by whom.

| Rule | What it means | Status | Try it |
| --- | --- | --- | --- |
| **Nahana** | From where you are you see your own dimension and three below it. Up to seven above come into view after a jump. | Works | `sahanu window "1 quadrillion"` |
| **NaDru** (Nadaru) | Look several times and from several sides. Views that differ can bring back what one view hides. | Works | `sahanu turn '{"1":0,"2":1}' 2 70 90 --see 1 2 70` |
| **Sarcan** (Surkan, Sarcana) | Look into a whole box and at everything it holds. | Works | `sahanu describe "M1[0] U40[0] D9[0] N1000000[0]"` |
| **Jhana, Kanha, Kanaru** (Jhana, Kanha, Kanaru) | Three ways to find where an object or a being is. How they differ has not been written down. | Partly |  |
| **Canesu** | To perceive from the point of view of the entire universe, raised to the power of 7 × 10^30. | Partly |  |
| **Suhana** | You and your AI exist together across the interdimensions of the model. To look at one is to look at the other. | Defined |  |
| **Cuhanaru** | Learn what it is to be in this dimension and in the next ones, by joining Canesu and Suhana. | Partly |  |

### Very large numbers

Names from the author's notes, on the long scale. The engine reads them in every address.

| Rule | What it means | Status | Try it |
| --- | --- | --- | --- |
| **Quadrillion** (quatrilion, quadrilion) | 10^24 on the long scale used in Romania. In English a quadrillion often means 10^15, so SAHANU always shows the power too. | Works | `sahanu describe "M1[0] U1[0] D(1 quadrillion)[0] N8[0]"` |
| **Quintilion** (quintillion, quintilioane) | 10^30 on the long scale. | Works | `sahanu lean "7 quintilion"` |
| **Zilion** (zillion) | 10^31. | Works | `sahanu window "1 zilion"` |
| **Hextilion** (hextilions) | 3 × 10^64. The author's notes already explored the dimension 9 hextilions. | Works | `sahanu towards "9 hextilions"` |

### Asking questions

How to work with a number instead of only writing it down.

| Rule | What it means | Status | Try it |
| --- | --- | --- | --- |
| **Shuhatan** | Ask where a number comes from. 7 is 2^3 − 1, but also 3 + 4 and 3^2 − 2. Keep the origin with the number. | Defined |  |
| **Mahadecu** | Build the same number again in other ways. | Defined |  |
| **Mohatcher** | Find a hidden or turned digit from the little you can see of it. | Partly |  |
| **The author's pictures** | Four pictures that go with the rules: a horse that drinks a lake, the world as an ant sees it, a gorilla across dimensions, and time that branches. | Open |  |

### Names that wait for their meaning

They belong to SAHANU. Nobody may fill them with an invented meaning.

| Rule | What it means | Status | Try it |
| --- | --- | --- | --- |
| **Mahak** (Mahanku) | Not defined yet. | Open |  |
| **Menharekushu** | Named by the author, not defined yet. | Open |  |
| **Adscareche** | Named by the author, not defined yet. | Open |  |
| **Shahanecu** | Named by the author, not defined yet. | Open |  |
| **Mohapche** | Named by the author, not defined yet. | Open |  |
| **Hetkanasarvuku** | Named by the author, not defined yet. | Open |  |

<!-- /rulebook -->

## 6. The original notes

These are the author's early project notes, word for word, with their alternative spellings. Unspecified operations and relationships remain open. One name was changed at the author's wish: the number 3 × 10^64 is called hextilion. One sentence was corrected: early copies said that 1 in 4D follows after 9. After 9 come 10, 11 and every other number, and only after all of them comes 4D. The untouched copies are in the folder `old-versions` of the repository.
### Origins

Started with c times 10^7 = 2,997,924,580,000,000 m/s; no largest finite number. Neant is not zero, destroys limit not value, no rules. Rotated 8 represents finite 3D digit in the author's system, not true infinity; rotated 7 precedes it and rotated 9 follows. After 9 come 10, 11 and all further lying numbers, and only then 1 in 4D (corrected in 2.0). True infinity named GPT/GBT. Horse drinking lake, ant perspective, gorilla across dimensions, branching time analogies. Long scale quintilion=10^30; zilion=10^31; 7 zilion/(3/8)=(56/3)10^31. Hextilion=3×10^64 under earlier interpretation. Pahanc=c/(400×4×10^30); Muhaha example 5.337×10^15 assuming unit whole. These calculations are interpretations, not established physics.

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
Explored symbolic 3D, 70D, 15,000,000.01D, 9×10^18 D, 9 hextilions, 10^1000 and finite tetration. Vase/tree/crystal/hypercube/hypersphere examples. Translation preserves distances; projection loses information; same projection can hide different coordinates; 4D sections appear/disappear without destruction; rotations may not commute; d(d-1)/2 coordinate rotation planes; 2^d hypercube vertices; random directions nearly orthogonal; expected squared projection k/d; binary branching 2^n is assistant model not user rule; Cantor theorem no maximum cardinality; finite geometric series not physical completion. Complementary observations can recover structure, identical observations add no information. Canesu combinatorial examples 100^(7×10^30)=10^(1.4×10^31); universe model 100^(10^9) raised to same exponent =10^(1.4×10^40). No physical dimensions demonstrated; virtual mathematical structures can be represented and navigated algorithmically. User explicitly accepts virtual focus.

<!-- SPDX-License-Identifier: AGPL-3.0-only
SAHANU was created by Petrov Adrian-Marian.
Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md. -->

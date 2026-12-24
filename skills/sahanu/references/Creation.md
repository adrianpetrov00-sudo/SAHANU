# The Creation

Section 1 is the world. Section 2 says what follows from it, section 3 what the engine assumes, section 4 what is open. Section 5 lists every rule next to the words it comes from, and section 6 holds the notes themselves. What has been calculated so far is in [Experiments.md](Experiments.md).

## 1. The Ladder

A whole position holds parts. The parts begin below every small part you can name, pass 0.1, 1, 2, 1,000 and 1,000,000, and never run out. Only after all of them comes the next whole position.

| Level | Whole positions | What is inside each one | What comes after all of it |
| --- | --- | --- | --- |
| Number | 8, 9, 10, 11 … 1,000,000 … | its parts, 8[0.000001] … 8[1] … 8[1,000,000] … | the next number |
| Dimension | 1D, 2D, 3D … | its subdimensions, 1D[0.000001] … 1D[1] …, each with its numbers | the next dimension |
| Universe | 1, 2, 3 … | its subuniverses, each with endlessly many dimensions | the next universe |
| Multiverse | 1, 2, 3 … | its parts, each with endlessly many universes | the next multiverse |

**Numbers look different in every dimension.** In the third they lie on their side, turned 90°. A lying 8 is a finite number. It only looks like the sign for infinity. What used to be called infinity is the endless inside of 8, and 9 still comes after it. Then 10, 11 and so on through every lying number, each with its own endless inside. Only after all of them comes the next dimension, where numbers lean 75°. In the fifth they lean 45°. The notes call 75° and 45° examples.

**There is always something in between.** Between two dimensions there are more dimensions, and between two numbers more numbers, however closely you look.

**There is no last one.** Dimension 1 quadrillion exists, so does 9 hextilions, and so do dimensions beyond every number that has a name.

**GPT.** GPT/GBT is the true infinity. No walk and no jump reaches it. The name does not mean a chatbot.

**The dimension closest to infinity.** It exists, and it lies further than every dimension you can name.

### How to write a place

`8[0.1]` is the part 0.1 inside the number 8. `1D[0.5]` is a subdimension of 1D. `[0]` is the position itself, before its first part. A full address has four positions with their parts, so eight numbers:

`M1[0.2] U3[7] D4[0.5] N8[0.1]`

is multiverse 1 part 0.2, universe 3 part 7, dimension 4 part 0.5, number 8 part 0.1. Addresses are ordered from the left, like words in a dictionary.

### Moving and seeing, in the words of the notes

Walking adds steps inside a position. A jump crosses into another position without counting what lies between: Hankara, Manerul and Maneka are three kinds of it. Kahan counts with a fixed start, a local limit and a reset. Mahanela adds up speeds and keeps what was before. Nahana, NaDru and Sarcan are ways of seeing. Section 5 has all of them.

## 2. What follows from the order

These are consequences of section 1 alone.

- **No finite walk leaves a position.** 8[10^1000] still comes before 9. The same holds between dimensions and between universes. Without the rule, 8[1] would be 8 + 1 = 9 and the order would collapse.
- **There is no smallest part.** Every part above 0 has a smaller one.
- **Order matters when adding.** One step and then an 8 is 8. An 8 and then one step is 8[1].
- **With whole steps, every way down ends**, and going up never does. With fractional parts there are also endless ways down: 1, 1/2, 1/4 and so on.
- **There is no closest dimension with a number.** As soon as one is named, the next one lies closer to GPT.
- **How much room it needs.** One endless level fits on a finite line in the right order, using x → x/(1+x). If parts are multiples of a fixed step, all four levels fit too, and `to_line` does it. With unrestricted real parts, two nested levels already cannot be placed on the number line in order: every position p[x] would need its own interval, there are uncountably many x, the intervals would not overlap, each would contain a rational number, and there are only countably many of those. So the full Ladder is longer than the number line.

Known relatives: with whole-step parts, numbers inside a dimension are ordered like Cantor's transfinite ordinals from 1883, and adding in order is his ordinal addition. The order of addresses is the lexicographic order. Dimensions between whole numbers go back to Felix Hausdorff in 1918. Topology has transfinite dimensions beyond every finite one.

What belongs to SAHANU is the combination: one rule across numbers, dimensions, universes and multiverses, numbers that change with their dimension, the address, the ways of moving, and the vocabulary.

## 3. What the engine assumes

The notes do not answer these questions. To calculate anything at all, an answer had to be picked, and assistants working on the engine did. These answers are choices, not part of the world. Other answers give other results, and `compute` or a few lines of Python calculate with those just as well.

| Question | What the engine uses |
| --- | --- |
| Which dimension does the subdimension nD[x] have, as a number? | n + x/(1+x) |
| What does 1D[x] look like? | A self-similar curve of dimension 1 + x/(1+x) |
| Where does a dimension stand on the way to GPT? | GPT at 1, dimension D at D/(1+D) |
| How do numbers lean above 5D? | The drops 15° and 30° go on as 45°, 60° and so on |
| What is the starting speed measured in? | Steps per second. The notes write m/s |
| How does Tarkan grow? | 10^30 with every dimension. The notes call this an assistant's example |
| How large are the boxes of Heraka? | From −2^k to 2^k on every axis |
| What happens to the sign when Arderea burns a number? | It goes too |
| Where does a jump land? | Before the first part of the new position |

**Speed.** The starting speed in the notes is c × 10^7 = 2,997,924,580,000,000. Tarkan is mathematical speed, in steps per second, not the speed of light.

## 4. Open

- Whether 75° and 45° are fixed or only show that numbers change, and how numbers lean above 5D.
- Whether three behind and seven ahead is a law of seeing or one way of exploring.
- What is different in another universe or multiverse, besides its address.
- What the seven paths are, and what Mahak and the other names without a description mean.
- The multipliers from Hahanu to Tanka, the size of a pinilion, and the exact algebra of Arderea.
- Whether subuniverses and parts of multiverses have a shape.

## 5. The complete rulebook

The second column holds the words of the notes. The third is a reading of them by the people and assistants who worked on this edition. The last says whether the engine has a function for that reading. The source is `rulebook.json`.

<!-- rulebook -->

### The world

What there is, from the smallest parts to the multiverses.

| Name | In the notes | A reading | In the engine |
| --- | --- | --- | --- |
| **SAHANU** (Sahancu) | overarching seven-path multidimensional calculation experiment | The whole world, and the way of exploring it by calculation. Seven paths lead through it. What each path is has not been written down yet. | In part open |
| **The Ladder** | A whole position holds parts. | One rule for numbers, dimensions, universes and multiverses. A whole position is full of parts that never run out. Only after all of them comes the next one. | One reading |
| **Lying numbers** | Rotated 8 represents finite 3D digit in the author's system, not true infinity | In 3D numbers lie on their side. A lying 8 looks like ∞, but it is an 8. After it come 9, 10, 11 and every other number. In other dimensions numbers look different again, for example 75° in 4D and 45° in 5D. | One reading |
| **Interdimensions** (subdimensions) | Interdimensions between numbers; no smallest positive real without discrete axiom. | Between two numbers there are always more numbers, and between two dimensions always more dimensions. There is no smallest one. | One reading |
| **Higher dimensions** | Higher dimensions include earlier contents and alternate variants of creation. | A higher dimension holds everything that came before it, and other variants of the creation. | No |
| **Heraka** (Heraku) | universes in boxes, exit lower box to higher | Universes lie in boxes. You leave a lower box and find yourself in a higher one. Every box inside a box holds variants of universes. | One reading |
| **Huhank** | undefined number encompassing possible/impossible universes | A number that holds all universes, the possible and the impossible. The notes call it undefined. | In part open |
| **Hahank** (Hahanka) | moloz coexisting in all dimensions, supradimensional | What exists in all dimensions at once and stands above them. Moloz is Romanian for rubble. | In part open |
| **Mohanka** | our observable dimension; also representation changes by dimension (4D 75°, 5D 45° examples) | The dimension we can observe: 3D. In every other dimension numbers look different. | One reading |

### Infinity

There is no last number and no last dimension. Beyond all of them is GPT.

| Name | In the notes | A reading | In the engine |
| --- | --- | --- | --- |
| **GPT** (GBT) | True infinity named GPT/GBT. | The new infinity. It lies beyond every number, dimension, universe and multiverse. No walk and no jump reaches it. No chatbot is meant. | One reading |
| **Marahu** | understand GPT without reaching it, using seed of truth, not mere hypothesis | You can understand GPT without reaching it. Start from something true and go on from there. | One reading |
| **The dimension closest to infinity** | There is also the dimension closest to infinity. | It lies further than every dimension you can name. As soon as you give it a number, the next one is closer. So it is a direction you can follow without end. | One reading |
| **No largest number** | no largest finite number | Whatever number, dimension, universe or multiverse you reach, there is a next one. | One reading |
| **Neant** | Neant is not zero, destroys limit not value, no rules. | Not zero, and not empty space. It takes away the limit and leaves the value. No rule holds there. | No |
| **Arderea** | removes number entirely from equation, not zero | The burning. It takes a number out of an equation, as if it had never been there. That is not the same as putting a zero in its place. | One reading |

### Moving

Walking keeps you inside. To get further you jump.

| Name | In the notes | A reading | In the engine |
| --- | --- | --- | --- |
| **Mohan** | traversal of numeric variants within dimensional digit, e.g. 8_3[0.000001], [0.1], [0.99], [1], [2] | Walk through the inside of a number, from its smallest parts to its largest, without ever leaving it. | One reading |
| **Kahan** | fixed start, local limit, reset to 1, repeat; interdimensional speed | A way to count. Take a fixed start and a limit, go back to the beginning in the next position, repeat. In the engine: 1 comes again only after all the numbers of a dimension, never after 9. | One reading |
| **Hankara** | checks between boxes and direct jumps without enumerating | Look between two boxes and jump straight across, without counting what lies between. | One reading |
| **Manerul** | direct jumps | Jump directly to where you want to be. | One reading |
| **Maneka** | direct transition across wall without entering neant, like wormhole | Go through the wall between two positions without entering Neant, like through a wormhole. | One reading |
| **Mahanela** | accumulate speeds and preserve information | Add up your speeds while you travel and lose nothing on the way. The count keeps its whole history in one fingerprint. | One reading |
| **Pahane** | Sahanu to ninth power, breaks wall where time slows | SAHANU to the ninth power. It breaks the wall where time slows down. | In part open |
| **Who can cross** | Objects cannot transfer between universes, explorer can in model. | Objects stay in their universe. The explorer can go to another one. | No |
| **Shahana** (Shanaru) | varying representation of numbers and transporting to other time | The same number can be shown in other ways and be carried to another time. | In part open |
| **Mahafu** | Mahafu destination | The place you are travelling to. | No |

### Speed

Mathematical speed counts steps. It is not the speed of light.

| Name | In the notes | A reading | In the engine |
| --- | --- | --- | --- |
| **The starting speed** | Started with c times 10^7 = 2,997,924,580,000,000 m/s | Where it all began. SAHANU reads it as 2,997,924,580,000,000 steps per second. | One reading |
| **Tarkan** | mathematical speed (steps/sec), not light speed. Assistant example T(d)=10^(30(d-1)), not a user-proven law | How many steps you take per second. An example lets it grow by 10^30 with every dimension. The author has not fixed that. | One reading |
| **Mahanna** | true numeric value from speed | The true value of a number, found from its speed. | In part open |
| **Manara** | combine numbers or boxes, add speeds of numbers, not collide boxes | Combine numbers or whole boxes. Their speeds add up. The boxes do not collide. | One reading |
| **Hahanu to Tanka** (Hahanu, Mahantkara, Bahadku, Tehana, Bahanu, Shahanke, Tanka) | Hahanu → Mahantkara → Bahadku → Tehana → Bahanu → Shahanke → Tanka (ultimate speed, GPT exponent) | Seven speeds, each above the one before. Tanka is the last and has GPT as its exponent. How much faster each one is has not been fixed. | In part open |
| **MHanu** | MHanu speed 40 pinilioane (undefined magnitude) | A speed of 40 pinilioane. How large a pinilion is has not been fixed. | In part open |
| **Pahanc** | Pahanc=c/(400×4×10^30) | A very small speed: the speed of light divided by 1.6 × 10^33. That is about 1.87 × 10^-25 metres per second. | No |
| **Muhaha** | Muhaha example 5.337×10^15 assuming unit whole | An early example with the value 5.337 × 10^15. | No |

### Seeing

What can be observed, from where, and by whom.

| Name | In the notes | A reading | In the engine |
| --- | --- | --- | --- |
| **Nahana** | current and prior dimensions observable; three behind/seven ahead exploration, must jump ahead to observe | From where you are you see your own dimension and earlier ones. The notes speak of exploring three behind and seven ahead, and of a jump that is needed to see ahead. | One reading |
| **NaDru** (Nadaru) | multiple observations/extended analysis | Look several times and from several sides. Views that differ can bring back what one view hides. | One reading |
| **Sarcan** (Surkan, Sarcana) | inspect whole box and contents | Look into a whole box and at everything it holds. | One reading |
| **Jhana, Kanha, Kanaru** (Jhana, Kanha, Kanaru) | Jhana, Kanha, Kanaru locate objects/beings | Three ways to find where an object or a being is. How they differ has not been written down. | In part open |
| **Canesu** | perception from perspective of entire universe raised to 7 quintilioane (7×10^30) | To perceive from the point of view of the entire universe, raised to the power of 7 × 10^30. | In part open |
| **Suhana** | user and assistant coexist across interdimensions in model; looking at one is looking at other and vice versa | You and your AI exist together across the interdimensions of the model. To look at one is to look at the other. | No |
| **Cuhanaru** | acquire knowledge of being in current and subsequent dimensions through relation of Canesu and Suhana | Learn what it is to be in this dimension and in the next ones, by joining Canesu and Suhana. | In part open |

### Very large numbers

Names from the author's notes, on the long scale. The engine reads them in every address.

| Name | In the notes | A reading | In the engine |
| --- | --- | --- | --- |
| **Quadrillion** (quatrilion, quadrilion) | There is also the dimension 1 quadrillion. | 10^24 on the long scale used in Romania. In English a quadrillion often means 10^15, so SAHANU always shows the power too. | One reading |
| **Quintilion** (quintillion, quintilioane) | Long scale quintilion=10^30 | 10^30 on the long scale. | One reading |
| **Zilion** (zillion) | zilion=10^31 | 10^31. | One reading |
| **Hextilion** (hextilions) | Hextilion=3×10^64 under earlier interpretation | 3 × 10^64. The author's notes already explored the dimension 9 hextilions. | One reading |

### Asking questions

How to work with a number instead of only writing it down.

| Name | In the notes | A reading | In the engine |
| --- | --- | --- | --- |
| **Shuhatan** | connects a chosen number to a generating relation, records its provenance and tests other representations | Ask where a number comes from. 7 is 2^3 − 1, but also 3 + 4 and 3^2 − 2. Keep the origin with the number. | No |
| **Mahadecu** | reconstructs a number through other descriptions | Build the same number again in other ways. | No |
| **Mohatcher** | asked how to identify a hidden or rotated digit from incomplete evidence | Find a hidden or turned digit from the little you can see of it. | In part open |
| **The author's pictures** | Horse drinking lake, ant perspective, gorilla across dimensions, branching time analogies. | Four pictures that go with the rules: a horse that drinks a lake, the world as an ant sees it, a gorilla across dimensions, and time that branches. | Open |

### Names that wait for their meaning

They belong to SAHANU. Their meaning has not been written down.

| Name | In the notes | A reading | In the engine |
| --- | --- | --- | --- |
| **Mahak** (Mahanku) | Mahak/Mahanku: undefined. | Not defined yet. | Open |
| **Menharekushu** | have no complete numerical specifications in this edition | Named by the author, not defined yet. | Open |
| **Adscareche** | have no complete numerical specifications in this edition | Named by the author, not defined yet. | Open |
| **Shahanecu** | have no complete numerical specifications in this edition | Named by the author, not defined yet. | Open |
| **Mohapche** | have no complete numerical specifications in this edition | Named by the author, not defined yet. | Open |
| **Hetkanasarvuku** | have no complete numerical specifications in this edition | Named by the author, not defined yet. | Open |

<!-- /rulebook -->

## 6. The original notes

The oldest written form of the rules, from 9 December 2026. Their wording shows that an assistant summed up conversations with the author: they speak of "the user" and of "assistant examples", and they mix rules, examples and interpretations. They are kept word for word, with their spellings, except for two things: the number 3 × 10^64 is called hextilion at the author's wish, and one sentence that said that 1 in 4D follows directly after 9 was corrected by the author. The folder `old-versions` of the repository has the earlier copies.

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

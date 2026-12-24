# The research record

What people and AI agents have calculated with SAHANU so far, with the questions they happened to ask.

## 2.0 · 2026-12-24

Repeat with `python ladder.py --test` and `python ladder.py --count 1000000`. Records: `ladder-check.json` and `count-to-1000000D.json`.

| Question | Result |
| --- | --- |
| Can you walk from 8 to 9? | No. 8[10^1000] still comes before 9. The same holds between dimensions and universes. A jump crosses at once. |
| Is there a smallest part? | No. Halving 1,000 times always gave a smaller one. "The smallest part" names a direction. Pick a finest step before you count. |
| Does the order hold? | 200,000 random addresses were written, read back and compared. None was lost or out of order. |
| Count from 1D[0.000001] to 1,000,000D | Every dimension was visited, with 13 stops in each and 999,999 jumps. 12,999,988 stops, all in order. |
| How long does that count take? | With 10^12 steps per dimension: 31.7 billion years at one step per second, 5 minutes 34 seconds at the starting speed, 0.00033 seconds with the growth above. In the last case practically all of the time is spent in 1D. |
| Does order matter when adding? | Yes. One step and then an 8 is still 8. An 8 and then one step is the new number 8[1]. |
| What do you see when numbers pass too fast to read? | All ten figures overlap. In 215 of 289 typefaces tested the average looks most like 8. On a seven-segment display the figures together light up exactly 8. Lying down, that looks like the infinity sign. |

The typeface survey used every readable font on one machine: 289 fonts, closest figure 8 in 215, 3 in 54, and 0, 5, 6 or 9 in the other 20. Another set of fonts will give other counts.

### A shape for every subdimension

With the assumption that 1D[x] has dimension 1 + x/(1+x), 1D[0] is a straight line, 1D[0.33] is about as rough as a coastline and 1D[1] has 1.5. As x grows the curve fills the plane, and every one of these shapes still comes before 2D. Box counting measured 1.28, 1.54 and 1.79 where the assumption gives 1.25, 1.50 and 1.75. The gap is the usual error of a finite drawing.

### Discoveries of 2.1

Run `python discoveries.py` to repeat them. The record is `discoveries.json`.

- **Planets draw flowers between 3D and 4D.** **Result.** Let gravity spread out in dimension d, so its pull is 1/r^(d−1). In subdimension 3D[x] a nearly circular orbit needs exactly √(1+x) turns from one closest point to the next. 3D[3] needs 2 turns, 3D[8] needs 3, 3D[15] needs 4. The endless subdimensions give an endless number of turns, and in 4D the orbit never closes: the planet falls or leaves.
- **Sound.** **Result.** Far from its source, a sound gets 3 dB per octave brighter with every added dimension. A clap ends in silence in 3D, 5D and 7D. In the other dimensions, and in the subdimensions between them, it leaves a tail.
- **Our address.** **Result.** Of all dimensions above 0, whole or not, only 3D[0] has both properties: every planet's orbit closes and every clap ends in silence. If space were at 3D[x], Mercury's orbit would turn a little more each time. The measured precision leaves room only for x below about 0.00000000001. In 1894 Asaph Hall tried to explain Mercury with a pull of 1/r^2.00000016. On the Ladder that is 3D[0.00000016]. Einstein's theory later explained the same motion without it.
- **Numbers stand up again.** **Assumption.** The known angles are 90°, 75° and 45°, so the drops are 15° and 30°. If they go on as 45°, 60° and so on, numbers stand upright in 6D, hang upside down in 14D, where 6 and 9 trade places, and repeat every 48 dimensions. The notes give no angle above 5D.
- **The digits of the world.** **Result.** Lay the 600 digits of 60 writing systems on top of each other and an 8 appears. The closest single digit is the Bengali 4, which is written like an 8. Letters from the same fonts give only a blob. Why this happens is open.
- **The way back.** **Result.** With whole steps, every way down the Ladder ends, however stubbornly you walk. Going up never ends. With fractional parts there are also endless ways down: 1, 1/2, 1/4 and so on.

The physics behind the first two is known: gravity and waves have long been studied in other dimensions, and the way back is Cantor's well-ordering. The formula √(1+x) comes from writing them in Ladder addresses. We found no earlier version of the digit experiment in a short search, which does not prove that there is none.

### Historical records recovered from the project

These are archival reports. A check count only describes what its author tested. Files in records.json are indexed by their historical paths. The selected scripts in historical-sources.json are inert text for inspection. Check dependencies and destinations before trying to reuse them. Some expect companion files, a particular renderer or external programs. The one out-of-scope audit aside in 006 has been shortened in both copies. Original numbers are retained.

| ID | Question or model | What the archive records |
| --- | --- | --- |
| 004 | What happens when an observer exits a nested box? | 42 checks, six crossings through seven levels. |
| 005 | Can a narrated flight follow those same events? | 42 mathematical checks. The visuals add a camera and timing. |
| 006 | Can different planets share a transition rule? | Seven designed planetary scenes, 79 reported checks. |
| 007 | Can a changing coordinate affect a landscape? | Hidden Valley, 22 checks. Earlier dimensions were examples. |
| 008 | What changes while the observer remains fixed? | The results file records 54 passes. An older catalog said 55. The discrepancy is unresolved. |
| 009 | How do two slices of the same model differ? | Beyond the River, 59 checks and four crossings. |
| 010 | When does a path exit a box in four dimensions? | 60 checks, trace of 1,152 samples. The film used an artistic projection. |
| 011 | What survives a dimensional transition? | 51 numerical checks. Separate visual checks were reported. |
| 012 | How far can symbolic addressing go? | 58 scene checks plus five address checks. A four-trillion index was a label. |
| 013 | Can a rotating 4D shape keep its edges while its section changes? | 144 frames. Unit-ball sections and projected hypercube, 32 edges. |
| 014 | What happens to a tree under projection? | 18,042 vertices and 49 reported checks. |
| 015 | Can complementary views recover missing coordinates? | 221 passes recorded. Test 128 points with known axes and matching identities. New views recover coordinates, duplicate views add no rank. Verify box membership through level 4096. |
| 016 | Can an equation produce an observable map? | Newton, 758,386 converged out of 760,000. Also 45,001 Lorenz points and a five-wave field. |
| 017 | Can we sample a very large vector? | All 36,172,828 entries of cos(2π ((j² mod N)/N)) were evaluated in the historical run. Sampled symmetry error zero. This one test is dense. |
| Shuhatan | Can one infer an origin uniquely from a result? | 7 fits 2³−1, 3+4 and 3²−2. Keep the chosen origin with the result. |
| Mahadecu | How can one value be rebuilt? | 10 as a sum, product, binary value, sum of squares and number of pairs in K5. Rechecked in lab-1.5.py. |

The earlier numbering is retained. 001–003 belong to a separate application and are outside this edition. The historical catalog and personal exchanges are incomplete. No results are attributed here to an unavailable run.

### Historical trailer experiments (reference only)

Run `python lab-1.5.py --out my-run` with a new output directory. The CSV grid and the film's display resolution differ. The accompanying result file summarizes the independent checks.

1. For a massless moon with radius and tangential speed both 1, specific energy is 1/2 − GM. GM above 1/2 binds the orbit. At exactly 1/2 escape is parabolic. At 1/3 it is hyperbolic. The reference film integrates the differential equation with DOP853. The included RK4 integrator independently checks energy drift over 13 units in steps of 0.002. These are normalized units. Textures, relative body sizes, camera and timeline are illustrations.
2. Count cycles in 1/110 of a second. A 220 Hz tone makes two and 440 Hz makes four. Change window or frequency. The screen slows the signal for inspection.
3. For each starting value iterate z ← z − (zⁿ−1)/(n zⁿ⁻¹). Compare powers five and six. Retain the unresolved points. Each CSV uses 129 by 129 points and tolerance 1e-8 over at most 80 updates. The film samples denser grids. Color encodes the root, brightness the iterations.
4. In a sparse embedding use x₁=cos(t), x₂=sin(t)cos(p), x_D=sin(t)sin(p). At p=π/2, projection on the first two axes becomes a line and axes 1,D recover the circle. Squared radius stays 1. D is 10^1000 and then 10^1000+1. The model stores only active coordinates. The tunnel illustrates a change of address.
5. The final sky is an invented two-sun Earth. Choose the top edges of the discs as 39(8−t) and 39(14−t) relative to a flat horizon at zero. One video second equals one simulated minute from 18:00. The six-minute gap follows from those inputs. This is a timed illustration, not a prediction about stellar dynamics.

<!-- SPDX-License-Identifier: AGPL-3.0-only
SAHANU was created by Petrov Adrian-Marian.
Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md. -->

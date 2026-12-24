# The research record

## Results of 2.0 · 2026-12-24

The questions, results and controls are listed in [Creation.md](Creation.md), sections 2 and 3. The raw records are `results/ladder-check.json` and `results/count-to-1000000D.json`. The typeface survey used every readable font on one machine: 289 fonts, closest figure 8 in 215, 3 in 54, and 0, 5, 6 or 9 in the other 20. Another set of fonts will give other counts.

## Reading the evidence

SAHANU's creator asked for an open investigation. Examples demonstrate a method. Extend it to new questions. Treat concepts, computational results, and artistic illustrations separately. A landscape, an object or a named location needs explicit inputs for a simulation. In particular a numeric dimension alone does not determine geography.

### Historical records recovered from the project

These are archival reports. A check count only describes what its author tested. Files in archive/records.json are indexed by their historical paths. The selected scripts in archive/historical-sources.json are inert text for inspection. Check dependencies and destinations before trying to reuse them. Some expect companion files, a particular renderer or external programs. The one out-of-scope audit aside in 006 has been shortened in both copies. Original numbers are retained.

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
| Mahadecu | How can one value be rebuilt? | 10 as a sum, product, binary value, sum of squares and number of pairs in K5. Rechecked in archive/lab-1.5.py. |

The earlier numbering is retained. 001–003 belong to a separate application and are outside this edition. The historical catalog and personal exchanges are incomplete. No results are attributed here to an unavailable run.

### Historical trailer experiments (reference only)

Run `python archive/lab-1.5.py --out my-run` with a new output directory. The CSV grid and the film's display resolution differ. The accompanying result file summarizes the independent checks.

1. For a massless moon with radius and tangential speed both 1, specific energy is 1/2 − GM. GM above 1/2 binds the orbit. At exactly 1/2 escape is parabolic. At 1/3 it is hyperbolic. The reference film integrates the differential equation with DOP853. The included RK4 integrator independently checks energy drift over 13 units in steps of 0.002. These are normalized units. Textures, relative body sizes, camera and timeline are illustrations.
2. Count cycles in 1/110 of a second. A 220 Hz tone makes two and 440 Hz makes four. Change window or frequency. The screen slows the signal for inspection.
3. For each starting value iterate z ← z − (zⁿ−1)/(n zⁿ⁻¹). Compare powers five and six. Retain the unresolved points. Each CSV uses 129 by 129 points and tolerance 1e-8 over at most 80 updates. The film samples denser grids. Color encodes the root, brightness the iterations.
4. In a sparse embedding use x₁=cos(t), x₂=sin(t)cos(p), x_D=sin(t)sin(p). At p=π/2, projection on the first two axes becomes a line and axes 1,D recover the circle. Squared radius stays 1. D is 10^1000 and then 10^1000+1. The model stores only active coordinates. The tunnel illustrates a change of address.
5. The final sky is an invented two-sun Earth. Choose the top edges of the discs as 39(8−t) and 39(14−t) relative to a flat horizon at zero. One video second equals one simulated minute from 18:00. The six-minute gap follows from those inputs. This is a timed illustration, not a prediction about stellar dynamics.

### Further questions

Vary mass, velocity, sampling grid, observation axes, time step, starting guess or boundary. Record units, independent and fixed variables, a comparison case, the raw series, numerical error and a condition that would refute the claim. When asking for a new house, ecosystem, planet, alternate Earth or stellar system, decide which properties follow from data and which the investigator chooses. A house seen only from the front may have several compatible backs. A shared projection cannot by itself resolve that ambiguity.

<!-- SPDX-License-Identifier: AGPL-3.0-only
SAHANU was created by Petrov Adrian-Marian.
Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md. -->

# How do we do this in real life?

After any SAHANU test you can ask the AI: **"Okay, but how do we get there?"** or **"How can we do this in real life?"** It should answer with something real.

## What a good answer looks like

1. **It says which kind of answer it is.**

| Kind | Meaning |
| --- | --- |
| At home | You can build it, measure it or see it yourself |
| In a lab | Scientists have done it, with a source |
| In nature | You can find or measure it, but not build it |
| Only in the model | Nobody can do it today, and the AI says so plainly |

2. **It says what the real thing copies and what it doesn't.** Nobody has travelled to another spatial dimension. What we can do is build something that follows the same rule.
3. **It gives steps, materials and the number you should get**, so that you can check whether it worked.
4. **It names the risks**, and it never invents a source, a lab or a measurement.

The key idea behind most answers: a dimension tells you how fast space opens up around you. If you build something that opens up just as fast, the world inside it follows that dimension's rule.

## Five tests with their answers

Run `python reallife.py` to repeat the numbers.

### 1. In 70D, one step back and your voice is gone

**The test.** Sound spreads over a surface that grows as distance^(d−1). From 1 m to 2 m you lose 6 dB in 3D and 208 dB in 70D.

**How do we get there?** *At home, up to about 5D.* Print a horn whose cross-section grows as distance^(d−1). An ordinary cone is 3D. For 5D the width grows with the square of the distance:

| Distance from the virtual tip | 10 cm | 15 cm | 20 cm | 25 cm | 30 cm |
| --- | --- | --- | --- | --- | --- |
| Inside width, 3D cone | 8 mm | 12 mm | 16 mm | 20 mm | 24 mm |
| Inside width, 5D horn | 8 mm | 18 mm | 32 mm | 50 mm | 72 mm |

Speak into the narrow end of each. The 5D horn should cut the low notes much more. In a simulation of the air inside this horn, sound followed the 5D rule with a typical difference below 1% of the peak. The program is [horn-air.c](horn-air.c).

**What it doesn't copy.** The match holds along the horn while its walls open gently, and until an echo returns from the open end. A 70D horn would have to open so steeply that the rule breaks.

### 2. In 70D, any two strangers stand at a right angle

**The test.** Two random directions in 70D are 90° apart, give or take 7°. In 3D they can be anything.

**How do we get there?** *At home.* Rate 70 songs from 1 to 10. Your 70 numbers are one point in 70D. Let a friend rate the same songs. Subtract each person's own average, then work out the angle: cos(angle) = sum(a·b) / (|a|·|b|). With random ratings, only about 2 pairs in 1,000 come below 70°. An angle well below 90° means you really share a taste.

**What it doesn't copy.** The space is made of answers, not of distances you can walk. If everyone loves the same songs, strangers come out below 90° too. Subtract each song's average rating to remove that.

### 3. Halfway between 2D and 3D

**The test.** On the Ladder, 2D[1] has dimension 2 + 1/2 = 2.5.

**How do we get there?** *At home.* Crumple a sheet of paper. Take squares of the same paper with sides of 5, 10, 20 and 40 cm, crumple each one just as tightly and measure the width of the balls. The mass grows as width^D. Published classroom measurements give a D of about 2.5. When the side doubles, the mass is 4 times larger. A ball at 2.5 then gets about 1.74 times wider. A solid ball would get only 1.59 times wider, and a flat sheet 2 times.

**What it doesn't copy.** D depends on the paper and on how hard you squeeze. Values between about 2.3 and 2.7 are normal.

### 4. In 4D, nothing stays in orbit

**The test.** Gravity in 4D falls as 1/r³. The smallest push sends a planet into its star or away for good.

**How do we get there?** *At home.* Print two funnels, 25 cm wide with a 4 cm hole, and roll a small steel ball around each one.

| Funnel | Depth below the rim at radius r (mm) | Total depth |
| --- | --- | --- |
| 3D | 625/r − 5 | 26 mm |
| 4D | 78,125/r² − 5 | 190 mm |

Start the ball at r = 85 mm, sideways, at about 23 cm/s in the 3D funnel and 39 cm/s in the 4D one. In the simulation the ball circles the 3D funnel for about half a minute and leaves the 4D funnel after about a second. With more friction the 3D time drops to 8 seconds, and the 4D ball is still gone first.

**What it doesn't copy.** A ball on a funnel is not exactly a planet. Physicists have shown that no funnel gives perfect planetary orbits. The difference between the two funnels is what you are looking for.

### 5. In 4D, a left hand can turn into a right hand

**The test.** Half a turn through a fourth direction mirrors an object without breaking it.

**How do we get there?** *Only in the model for a real hand.* Nobody can turn a body through 4D. *At home for a flat hand:* take a strip of clear film, give it half a twist and tape the ends together. Draw a hand on a small piece of film, lay it on the strip and slide it around once. It comes back mirrored.

*In a lab:* in 2018 two teams reported experiments in Nature in which light in glass and ultracold atoms followed the rules of a four-dimensional quantum Hall system. They used ordinary space plus extra "synthetic" dimensions. Papers: doi 10.1038/nature25011 and doi 10.1038/nature25000.

**What it doesn't copy.** The strip gives a flat world a twist. It does not open a door to the fourth dimension.

<!-- SPDX-License-Identifier: AGPL-3.0-only
SAHANU was created by Petrov Adrian-Marian.
Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md. -->

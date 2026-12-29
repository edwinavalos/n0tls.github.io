---
title: DIY EverPlay Expansion Set
date: 2026-12-29
tags:
  - 3d-printing
  - marble-run
excerpt: The Models Must Flow
---

## Presents

For Christmas this year, my son received a marble run set with some 50 pieces, mostly tubes that connect to some studded tiles that are compatible with Magnatiles and their 75mm form factor. I think I was more excited to play with it than my kid was initially, but now that we’ve built a few bigger runs, I think I’ve hooked him.

He’s been a fan of marble runs on YouTube for a while. I usually think of them as pretty lowbrow, turn-your-brain-off content, but some of the setups are actually quite funny, especially the ones with play-by-play commentary. My son has been doing his own broadcaster voice as he follows the marbles down the track. Very cute.

## Moderation is not my forte

I immediately realized I wanted to build way more than the set would allow, so I did a quick search for “everplay marble run 3d print,” hoping to find someone who’d already created the models. Much to my surprise, I couldn’t find any!

I’d been reading on Hacker News that Anthropic’s models had recently gotten really good at 3D modeling. I haven’t had an Anthropic subscription for a while, so I wanted to see what I could do with OpenAI’s models.

Surprisingly (or unsurprisingly), Astra was able to help me out a lot. I say “unsurprisingly” because I don’t think the gap between frontier models is as large as folks seem to think it is. Once I gave Astra a good description of what I wanted, we came up with a set of models that I think will make great additions to our marble runs.

## My process

I gathered all my pieces and asked Astra, “What do I need to measure for you?” It did a bit of research to see what came with the kit and created a diagram. Eventually, it made me a little interactive HTML worksheet that showed me which measurements to take and let me enter them right there.

![Tube measurement worksheet](/images/everplay-tube-measurements.png)

My calipers are a bit lacking. One of the curved pieces was longer than my calipers could open, and I had a hard time measuring the horizontal and vertical distances.

So instead of going whole hog and printing a few of the pieces Astra had generated from my measurements, I asked it to make a test plate with a range of tolerances. I’m glad I did. Only one of the eight test pieces fit well enough to keep going.

![Eight yellow test pieces laid out in two rows beside a purple tile](/images/20261228_112752.jpg)

Now that I’d confirmed the printed pieces would connect to the ones that came with the kit, I was off to the races.

The first designs included a spiral, a Y merge, an alternating splitter and a curved drop. I liked them, but I immediately realized I’d left out something important. I wanted to be able to print the same piece twice, flip one copy over and use it as a lid for the other. In other words, I wanted the assembled tube to have twofold rotational symmetry. Rotate it 180° around the right axis and the halves swap places.

![First track designs](/images/everplay-overview.png)

The original spiral had a taller outside wall, so a second copy wouldn’t work as a lid.

![Original EverPlay spiral with a taller outside wall](/images/everplay-original-spiral.png)

I asked Astra to change the design. Then I asked it to show me how the two copies would fit together to form a tube. I was struggling to picture it in my mind’s eye, so I was very happy to see the animation it made for me.

![Spiral assembly animation](/images/everplay-spiral.gif)

I printed a Y merge, checked the fit against the original kit and was happy with it. I then asked for a few more of the pieces I’d found most useful in the kit and ended up with a whole expansion set!

![A pink and blue 3D-printed Y merge](/images/20261228_112619.jpg)

Of course, now we were running out of Magna-Tiles. We were using so many of them just to hold the track up that I made a stand to do the job instead.

![Tile stand designs](/images/everplay-stand-preview.png)

All in all, it took a few hours spread over a few days. I ended up with 18 distinct parts across 19 Bambu Studio plates for my A1 mini, including three batches of turns.

![EverPlay expansion parts](/images/everplay-parts.png)

I’ll need to print these all out, slowly but surely, before I upload them to MakerWorld and other model sites. Over the last few years, it’s brought me a lot of joy to see people using models I’ve created or modified to fit their printers. It’s great to be able to help others with their 3D prints.

## The models

If you want to play around with these, here’s what I have so far. I’m still working my way through printing everything. I’d start with the connector on plate 1 to make sure it fits your tiles.

- [Bambu Studio project for the A1 mini, all 19 plates (3MF, 17.6 MB)](/downloads/everplay/Marble_Run_Expansion.3mf)
- [All 18 individual STL files (ZIP, 11.9 MB)](/downloads/everplay/EverPlay_STLs.zip)
- [Illustrated assembly guide (PDF, 2.9 MB)](/downloads/everplay/Marble_Run_Guide.pdf)

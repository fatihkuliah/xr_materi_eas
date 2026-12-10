# Same Build, Two Headsets · Week 12 · EF234711 | EA234505 Extended Reality

Sumber: https://giga-xr.github.io/course/lectures/w12-same-build-two-headsets/index.html

\[Deskripsi visual: Back to the course index\]

[![GIGA](https://giga-xr.github.io/course/_ds/assets/logos/giga-mark.svg)

\[Gambar: GIGA\]

EF234711 | EA234505  
Extended Reality · GIGA](https://giga-xr.github.io/course/index.html "All lectures · course index")Assignment 4 and what comes next

Lab theme

\[Deskripsi visual: Sections\]

Extended Reality · EF234711 | EA234505Week 12 of 16 · Sub-CPMK 5 · 12 minutes

# Same Build, Two Headsets

Performance and cross device testing on standalone headsets. A budget is a number you promised for one chipset; this week you find out, on real headsets, whether you kept it. Group Assignment 4 starts.

Begin the lectureScroll at your own pace; the page holds your place.

\[Deskripsi visual: Gi\]

\[Grafik/SVG — label: ?\]

Gi

\[Deskripsi visual: Ga\]

Ga

Gi asks the questions you are probably about to ask. Ga answers them.

What we cover

1.  01A promise made before anything was measured
2.  02Gi's question
3.  03Your promise, on real headsets
4.  04Frame time and two classes
5.  05What the overlay says
6.  06CPU or GPU?
7.  07The worst view
8.  08Foveated rendering
9.  09Four levers, one at a time
10.  10Split and cloud rendering
11.  11Why two headsets disagree
12.  12Honest numbers
13.  13Your call
14.  14Resolution
15.  15Reflection
16.  16Assignment 4 and what comes next
17.  17Three things to carry forward

## A promise made before anything was measured

In Week 9 you gave your captured asset a share of a frame. (Scene 1.)

In Weeks 10 and 11 you captured it, generated a second asset, and reduced both. (Scene 1.)

Today the build goes onto real headsets, and the numbers decide whether your promise holds. (Scene 1.)

Three numbers frame the page.

13.9 ms

One frame at 72 Hz

Your Week 9 promise. At 90 Hz one frame has 11.1 ms, at 120 Hz 8.3 ms. Source: Meta Horizon documentation, Unity performance targets (checked 28 Oct 2026); Scene 2.

750k to 1M

Triangles, Quest 2 target

Meta's published target for Unity apps, with 80 to 200 draw calls. Source: Meta Horizon documentation, Unity performance targets (checked 28 Oct 2026); Scene 3.

1.3M to 1.8M

Triangles, Quest 3 target

With 200 to 300 draw calls. Both headsets aim for at least 72 FPS. Source: Meta Horizon documentation, Unity performance targets (checked 28 Oct 2026); Scene 3.

\[Deskripsi visual: gi, confused\]

\[Grafik/SVG — label: ?\]

Gi

My laptop runs the scene at a lovely frame rate. My Week 9 Budget Line says 13.9 milliseconds. Why do I need a headset to know whether I kept the promise?

\[Deskripsi visual: ga, thinking\]

Ga

“Your laptop has a different chip, a different screen and no headset compositor. Its frame rate tells you the build runs, not that the budget holds.” (Scene 4.) “A budget that is never measured is a guess.” (Scene 2.)

\[Deskripsi visual: gi, thinking\]

Gi

Fine, so I measure on a headset. Which one?

\[Deskripsi visual: ga, aha\]

\[Grafik/SVG — label: !\]

Ga

At least two, and one must be low end. “The same build on a low end headset and a newer headset gives two honest answers, and the report must say where they differ and why.”

## Your promise, on real headsets

A render budget is time per frame at a refresh rate, for one named chipset, and your Budget Line already said it. Take the test in four steps.

\[Grafik/SVG: The frame budget bar from Week 9, amber, 13.9 milliseconds wide, divided into four shares: environment, character, interface and captured asset. A small tag above the bar reads promise. — label: 13.9 ms at 72 Hz · promise · environment · character · interface · captured asset · Schematic. The shares are illustrative.\]

1 · Your promise

\[Grafik/SVG: Two plates side by side. The low end plate holds a Quest 2 and, dotted, a Pico 4, with a short budget bar labelled 750 thousand to 1 million triangles. The newer plate holds a Quest 3 and, dotted, a Pico 4 Ultra, with a taller budget bar labelled 1.3 million to 1.8 million triangles. The dotted outlines show a working assumption. — label: LOW END · NEWER · Quest 2 · Pico 4 · Quest 3 · Pico 4 Ultra · 750k to 1M triangles · 1.3M to 1.8M triangles · Dotted: a working assumption.\]

2 · Two classes

\[Grafik/SVG: Left, a laptop screen with a large frame rate number, crossed out in red. Right, a headset view with a small graph overlay in the corner, circled in blue. — label: FPS · laptop · headset overlay · The laptop says the build runs. · Only the headset says the budget holds.\]

3 · On the headset

\[Grafik/SVG: Four gauges. Average FPS: a dial. App GPU time: a bar against the amber budget line. CPU use: a bar. Stale frames: a strip of frames in which one is repeated. — label: Average FPS · App GPU time · CPU use · Stale frames\]

4 · Four numbers

Step by step

### Your promise

At 72 Hz one frame has 13.9 milliseconds. Your Budget Line divided that time between the parts of your scene and gave your captured asset a share. You wrote it before anything was measured. A render budget _\[Glosarium — Render budget: Time per frame at a refresh rate, for one named chipset. Your Week 9 Budget Line already said it.\]_ that is never measured is a guess. (Scene 2.)

> **\[Interaktif — klik "render budget"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> At 72 Hz one frame has 13.9 milliseconds. Your Budget Line divided that time between the parts of your scene and gave your captured asset a share. You wrote it before anything was measured. A render budget that is never measured is a guess. (Scene 2.)

### Two classes of headset

The lab headsets fall into two classes. Quest 2 and Pico 4 are the low end, on the same chipset class _\[Glosarium — Chipset class: Quest 2 and Pico 4 share the XR2 Gen 1 chipset. Quest 3 and Pico 4 Ultra are the newer class, XR2 Gen 2.\]_ . Quest 3 and Pico 4 Ultra are the newer class. The same scene may fit the Quest 3 and miss on the Quest 2. (Scene 3.)

> **\[Interaktif — klik "chipset class"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The lab headsets fall into two classes. Quest 2 and Pico 4 are the low end, on the same chipset class. Quest 3 and Pico 4 Ultra are the newer class. The same scene may fit the Quest 3 and miss on the Quest 2. (Scene 3.)

### Measure on the headset

On a Quest, the OVR Metrics Tool _\[Glosarium — OVR Metrics Tool: On a Quest, a performance HUD while you look, and a report with a CSV file afterwards.\]_ shows a graph over your running app. On a Pico, the Pico Metrics Tool _\[Glosarium — Pico Metrics Tool: On a Pico, the tool that does the same job as the OVR Metrics Tool.\]_ does the same job. Your laptop tells you the build runs, not that the budget holds. (Scene 4.)

> **\[Interaktif — klik "OVR Metrics Tool"\]**
> 
> shows a graph over your running app. On a Pico, the Pico Metrics Tool does the same job. Your laptop tells you the build runs, not that the budget holds. (Scene 4.)
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> On a Quest, the OVR Metrics Tool shows a graph over your running app. On a Pico, the Pico Metrics Tool does the same job. Your laptop tells you the build runs, not that the budget holds. (Scene 4.)

### Four numbers

Four numbers tell you most of the story: average frame rate, App GPU time, CPU use, and stale frames. (Scene 5.)

Sources: Scenes 2 to 5 of the Week 12 brief. The drawings are schematics made for this page. The brief supplied no images, and none of the reference books has a figure on frame budgets to redraw.

The promise in milliseconds

## Frame time and two classes

At 72 Hz one frame has 13.9 milliseconds. At 90 Hz it has 11.1. At 120 Hz it has 8.3. Everything in your scene must be drawn inside that time, twice per frame, once for each eye. (Scene 2.)

Frame time _\[Glosarium — Frame time: The time one frame has: 13.9 ms at 72 Hz, 11.1 ms at 90 Hz, 8.3 ms at 120 Hz.\]_ falls as the refresh rate _\[Glosarium — Refresh rate: How many times per second the display shows a frame: 72, 90 or 120 Hz.\]_ rises. Your Budget Line divided that time between the parts of your scene and gave your captured asset a share, with a reason. You wrote it before anything was measured. Today it is tested.

> **\[Interaktif — klik "Frame time"\]**
> 
> falls as the refresh rate rises. Your Budget Line divided that time between the parts of your scene and gave your captured asset a share, with a reason. You wrote it before anything was measured. Today it is tested.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Frame time falls as the refresh rate rises. Your Budget Line divided that time between the parts of your scene and gave your captured asset a share, with a reason. You wrote it before anything was measured. Today it is tested.

72 Hz13.9 ms

90 Hz11.1 ms

120 Hz8.3 ms

Frame time by refresh rate. Source: Meta Horizon documentation, Unity performance targets (checked 28 Oct 2026); Week 9, Scenes 14 to 16.

### Two classes of headset

The lab headsets fall into two classes. Quest 2 and Pico 4 are the low end, on the same chipset class. Quest 3 and Pico 4 Ultra are the newer class. (Scene 3.)

Headset

Triangles

Draw calls

Frame rate

Quest 2

750k to 1M

80 to 200

at least 72 FPS

Quest 3

1.3M to 1.8M

200 to 300

at least 72 FPS

Pico 4 working assumption

Treated like Quest 2 until we measure it.

Pico 4 Ultra working assumption

Treated like Quest 3 until we measure it.

Source: Meta Horizon documentation, Unity performance targets (checked 28 Oct 2026). The Pico rows are a working assumption, not a vendor figure: Quest 2 and Pico 4 share the XR2 Gen 1 chipset (UploadVR, report on Red Matter 2 for Pico 4), and the lab will measure the rest in this session.

**The harder promise.** So the same scene may fit the Quest 3 and miss on the Quest 2. The low end headset is the harder promise, and that is why Group Assignment 4 requires one. (Scene 3.)

Measure on the headset

## What the overlay says

A frame rate on your laptop says nothing about a headset. Measure on the headset, with its own overlay. On a Quest, the OVR Metrics Tool _\[Glosarium — OVR Metrics Tool: On a Quest, a performance HUD while you look, and a report with a CSV file afterwards.\]_ shows a graph over your running app, and can save a report with a CSV file for later. On a Pico, the Pico Metrics Tool _\[Glosarium — Pico Metrics Tool: On a Pico, the tool that does the same job as the OVR Metrics Tool.\]_ does the same job. Write down the names of the stats it actually shows. (Scene 4.)

> **\[Interaktif — klik "OVR Metrics Tool"\]**
> 
> shows a graph over your running app, and can save a report with a CSV file for later. On a Pico, the Pico Metrics Tool does the same job. Write down the names of the stats it actually shows. (Scene 4.)
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> A frame rate on your laptop says nothing about a headset. Measure on the headset, with its own overlay. On a Quest, the OVR Metrics Tool shows a graph over your running app, and can save a report with a CSV file for later. On a Pico, the Pico Metrics Tool does the same job. Write down the names of the stats it actually shows. (Scene 4.)

**Install first.** Install the Quest tool before you launch your app. If you install it while the app is running, the system closes the app. (Scene 4.)

### Four numbers

Four numbers tell you most of the story. (Scene 5.)

Stat 1

Average FPS _\[Glosarium — Average FPS: Frames per second. A well performing app targets the refresh rate.\]_

Frames per second. A well performing app targets the refresh rate.

Stat 2

App GPU time _\[Glosarium — App GPU time: How long the GPU needs for one frame, in milliseconds.\]_

How long the GPU needs for one frame, in milliseconds. Compare it with your budget.

Stat 3

CPU use _\[Glosarium — CPU use: How busy the CPU is.\]_

How busy the CPU is.

Stat 4

Stale frames _\[Glosarium — Stale frames: Frames the headset had to show again because the app was late. Several in a row feel like a stutter.\]_

Frames the headset had to show again because the app was late. Several in a row feel like a stutter.

\[Grafik/SVG: Four gauges. Average FPS: a dial. App GPU time: a bar against the amber budget line. CPU use: a bar. Stale frames: a strip of frames in which one is repeated. — label: Average FPS · App GPU time · CPU use · Stale frames\]

Sources: Meta Horizon documentation, _Monitor Performance with OVR Metrics Tool_ and _OVR Metrics Tool Stats Definition Guide_; PICO developer documentation, _Metrics Tool_ (all read 18 Nov 2026). Schematic gauges drawn for this page. None of this has been tested on the lab devices.

Find the bottleneck

## CPU or GPU?

Compare App GPU time with the frame budget to see which chip is the bottleneck, because the fix is different for each. (Scene 6.)

\[Grafik/SVG: Two panels, each with a CPU bar and a GPU bar for one frame and a vertical amber budget line. In the left panel, labelled GPU bound, the GPU bar passes the line in red while the CPU bar fits. In the right panel, labelled CPU bound, the GPU bar fits but the CPU bar passes the line in red. — label: GPU bound · CPU bound · CPU · GPU · 13.9 ms · CPU · GPU · 13.9 ms · App GPU time above 13.9 ms, · FPS below 72 · App GPU time under 13.9 ms, · FPS still below 72 · Schematic. Bar lengths are illustrative.\]

Schematic drawn for this page from the Scene 6 description. Source of the rule: Meta Horizon documentation, _OVR Metrics Tool best practices_ (thresholds of 13888, 11111 and 8333 microseconds for 72, 90 and 120 Hz; read 18 Nov 2026).

GPU bound _\[Glosarium — GPU bound: App GPU time is above the frame budget and FPS is below the refresh rate. The GPU is the bottleneck.\]_

At 72 Hz: App GPU time **above 13.9 ms** and FPS below 72. Reduce pixels and make the asset lighter.

CPU bound _\[Glosarium — CPU bound: App GPU time is under the frame budget but FPS is still below the refresh rate. The CPU is the bottleneck.\]_

App GPU time **under 13.9 ms** but FPS still below 72. Reduce the number of objects and draw calls.

The same rule at 90 Hz uses 11.1 ms, and at 120 Hz uses 8.3 ms. The advice on fixes is the course’s explanation. course explanation

Test fairly

## The worst view

A budget is met only if the worst view holds the refresh rate, so test the worst view on purpose, the same way on every headset. Your players do not live in the calm view. They turn toward the most crowded part of your scene. (Scene 7.)

\[Grafik/SVG: Left, a top down plan of the scene with a dotted path and three numbered stops: 1 the start view, 2 the worst view in red, 3 the asset close up. Right, a frame rate line over 60 seconds, flat at the budget line except for a dip during the second hold, at the worst view. — label: most in sight · 1 · 2 · 3 · 1 start · 2 worst view · 3 asset close up · 72 FPS · 0 s · 60 s · dip at stop 2 · frame rate over the 60 second path · Schematic. Not measured data.\]

Schematic drawn for this page from the Scene 7 description. It is not measured data. The 60 second path and the worst view _\[Glosarium — Worst view: The view with the most triangles or splats in sight.\]_ rule are course rules. course rule, to confirm

> **\[Interaktif — klik "worst view"\]**
> 
> rule are course rules. COURSE RULE, TO CONFIRM
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Schematic drawn for this page from the Scene 7 description. It is not measured data. The 60 second path and the worst view rule are course rules. COURSE RULE, TO CONFIRM

### The test path, 60 seconds

2.  Hold 1
    
    #### The start view
    
    20 seconds. Where the player begins.
    
3.  Hold 2
    
    #### The worst view
    
    20 seconds. The view with the most triangles or splats in sight. Your players do not live in the calm view. They turn toward the most crowded part of your scene.
    
4.  Hold 3
    
    #### The asset close up
    
    20 seconds. Your captured or generated asset, seen close.
    
5.  Run A
    
    #### The build as it is
    
    Walk the same path with the same settings on every headset.
    
6.  Run B
    
    #### After one change
    
    Make one change and walk the path again.
    

**The rule.** In this course a budget is met only if the worst view holds the refresh rate. An average over a calm view does not count. Same path, same settings on every headset.

Buy back time

## Foveated rendering

The eye sees fine detail only at the centre of its view. Foveated rendering uses that fact: it draws the middle sharply and the edges at lower resolution, and the GPU does less work. (Scene 8.)

Eye tracked _\[Glosarium — Eye tracking: Following where you look. No headset in our lab has it, so the sharp zone cannot follow your gaze.\]_

The sharp zone follows your gaze. No headset in our lab has eye tracking.

Fixed _\[Glosarium — Fixed foveation: The sharp centre stays in the middle of each lens and the edges are made coarser.\]_

The sharp zone stays in the middle of each lens and the edges are made coarser. This is what we use today.

\[Grafik/SVG: Two square frames, each split into three concentric zones of decreasing sharpness. Left, eye tracked: a gaze dot that moves and a sharp zone that follows it, crossed out with the label no eye tracking in the lab. Right, fixed foveation: the sharp zone stays in the centre while a gaze dot looks at an edge, where a small text label turns to blur. — label: EYE TRACKED · FIXED, WHAT WE HAVE · LABEL · no eye tracking in the lab · text at the edge turns coarse · Schematic. The centre is sharp, the edges coarser.\]

Schematic drawn for this page. Doerner et al. (2022) describe foveated rendering with eye tracking (PDF p. 179 \[170\] and p. 261 \[252\]); the book has no figure of fixed foveation to redraw. Sources: Course Outline (no eye tracking on any laboratory headset); Meta Horizon documentation, _WebXR Fixed Foveated Rendering_; MDN, `XRProjectionLayer.fixedFoveation`; PICO developer documentation, _Metrics Tool_ (all read 18 Nov 2026).

### Where you set it

Where

What you do

Unity (Meta)

A foveation level setting.

Pico SDK

A foveation level call. The reference we read is for an older SDK version, so no call name is given here.

WebXR on Quest Browser

Ask for a fixed foveation level when the session starts, or set the layer’s `fixedFoveation` from 0 to 1 at runtime. This is experimental and does nothing on devices that do not support it.

**The cost.** A coarse edge. Text and high contrast detail near the edge show it first. Check your asset’s label before you decide. (Scene 8.)

Change one thing

## Four levers, one at a time

You can buy back frame time in four places. Change one at a time so that you know what paid. (Scene 9.)

Lever 1

The asset

Fewer triangles or splats (Week 11), a smaller texture.

Lever 2

The foveation level

Stronger foveation, coarser edges.

Lever 3

The resolution scale _\[Glosarium — Resolution scale: A lever that gives fewer pixels per eye.\]_

Fewer pixels per eye.

Lever 4

The refresh rate

A lower rate gives each frame more time (72 Hz 13.9 ms against 90 Hz 11.1 ms), but it must be a rate the headset supports, and your budget must say which one you chose.

\[Grafik/SVG: Four dials on a console labelled the asset, foveation level, resolution scale and refresh rate. The foveation level dial is highlighted in amber. Beside each dial is a small before and after frame rate line. — label: before, after · the asset · before, after · foveation level · before, after · resolution scale · before, after · refresh rate · One lever at a time, so you know what paid. · Schematic. No values.\]

Schematic drawn for this page from the Scene 9 description. Sources: Week 11 (decimation, texture size, draw calls); Meta Horizon documentation, Unity performance targets (frame times by refresh rate); PICO developer documentation, _Unity XR SDK performance guide_ (read 18 Nov 2026).

**The routine.** Change one lever. Run the path again. Write the number before and the number after. On a Pico, lock the CPU and GPU level before you measure, so that your runs can be compared.

Draw it somewhere else

## Split and cloud rendering

Some work does not have to happen on the headset. Split and cloud rendering draw part or all of the frame somewhere else and stream it, which saves the headset’s chip and spends latency. Select a numbered point to read each part. (Scene 10.)

\[Grafik/SVG: Top, the working loop: a headset sends its pose to a server tile, and an arrow with a small stopwatch returns the streamed frame to the headset. Bottom, the same loop with the arrow broken and a red network down tag, and a fallback frame drawn locally on the headset. — label: THE LOOP · Headset · shows the frame · Server · draws · pose · streamed frame · latency · NETWORK DOWN · Headset · on its own · Server · out of reach · network down · Fallback frame · drawn locally\]

12345

> **\[Interaktif — klik "4"\]**
> 
> 4\. When the network drops (Scene 10)
> 
> Ask three questions about any design. What is sent? What comes back? What does the user see when the network drops?

> **\[Interaktif — klik "3"\]**
> 
> 3\. The frame comes back (Scene 10)
> 
> That round trip costs time, and time is latency. Doerner and colleagues recommend a latency below 50 milliseconds, and Abrash argues for 20 (Week 9).

> **\[Interaktif — klik "2"\]**
> 
> 2\. The server draws (Scene 10)
> 
> In cloud rendering a server draws the whole frame and streams it to the headset. In split rendering the work is shared between a server and the headset.

> **\[Interaktif — klik "1"\]**
> 
> 1\. The headset sends its pose (Scene 10)
> 
> The headset sends its pose. The server draws. The frame comes back and is shown.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Select a numbered point to read its annotation.

**5\. A fallback frame (Scene 10)**

The second panel shows the same loop with the arrow broken, and a frame drawn locally. We only discuss the idea today. There is no lab exercise on it.

Schematic drawn for this page from the Scene 10 description. Sources: Doerner et al. (2022), §7.1.1 latency requirements, PDF pp. 255 to 257 \[246 to 248\]; Jerald (2016), Ch. 15 Latency, PDF pp. 218 to 228 \[183 to 193\]; Course Outline, Week 12. The two short definitions are the course’s own, for teaching. course definition

**Concept only today.** There is no lab exercise on split or cloud rendering. Ask three questions about any design: what is sent, what comes back, and what happens when the network drops.

The report

## Why two headsets disagree

A report earns its marks when it says whether the budget was met on each headset and explains the difference between them with numbers. Here is the shape of a good report. Team X fictional, a fictional team with invented numbers, tests its dosing valve scene at 72 Hz, worst view. (Scene 11.)

1.  **Quest 3:** 72 FPS, App GPU time 9.8 ms. The budget is **met**. fictional
2.  **Quest 2:** 58 FPS, App GPU time 15.6 ms. That is above 13.9 ms, so the GPU is the bottleneck, and the budget is **not met**. fictional
3.  **One change on the Quest 2:** the foveation level is raised. FPS goes from 58 to 70, App GPU time falls to 14.3 ms. Still not met, and the label on the valve is hard to read at the edge. fictional

Quest 39.8 ms

Quest 215.6 ms

Quest 2, after14.3 ms

Budget, 72 Hz13.9 ms

App GPU time, worst view, 72 Hz. Team X is fictional and every number is invented. Source: Scene 11. The 13.9 ms budget is the Week 9 figure.

\[Grafik/SVG: A frame rate chart for Team X, a fictional team with invented numbers, over the worst view hold. An amber budget line at 72 frames per second. The Quest 3 line sits on the budget line. The Quest 2 line runs at 58, below it. A dashed line for the Quest 2 after one change runs at 70, closer but still below. A small blurred valve label sits at the frame edge. — label: 60 · 70 · 80 FPS · budget, 72 FPS · Quest 3, 72 · Quest 2, 58 · Quest 2 after one change, 70 · the worst view hold · VALVE · label at the edge · Team X is fictional. Every number is invented.\]

Schematic drawn for this page from the Scene 11 description. Team X is fictional and every number in this scene is invented for teaching. The Quest 3 line sits on the budget line because the scene gives 72 FPS against a budget of 72. Rule from Meta Horizon documentation, _OVR Metrics Tool best practices_.

### The sentence frame

**Say it in one go.** On     we measured     against a budget of    , so the budget was met / not met. The difference to     is because    .

That is an honest result. The report says met or not met on each headset, with the numbers, and explains the difference.

Evidence

## Honest numbers

A report is evidence, so every number needs a source. Numbers in your report must come from the headset; a build that will not run is a result too, if you diagnose it. (Scene 12.)

\[Grafik/SVG: Left, a report table with three filled rows and a stamp reading from the headset on the first column. Right, a cell crossed out in red, with a speech bubble from a chat window beside it. — label: RUN · FPS · APP GPU TIME · from the headset · every number has a source · chat window · a number from a chat is not data\]

Schematic drawn for this page from the Scene 12 description. The table holds no values. Sources: Course Outline, Week 12 (assessment indicator); GenAI protocol (course); Week 11 (provenance).

Evidence for each run

The overlay report or CSV, or a clear photo of the numbers, and a screenshot at the worst view.

AI and numbers

AI may help you explain a number. It must not supply one. A number that did not come from the headset is not data.

A build that does not run

Write the first error you saw, the first thing you tried, and what was and was not measured.

**End with one limit.** One thing our build still cannot do on the low end headset is    .

Your call

\[Deskripsi visual: gi, thinking\]

Team X fictional tests its dosing valve scene at 72 Hz, worst view. The Quest 3 holds 72 FPS with App GPU time of 9.8 ms. The Quest 2 runs at 58 FPS with App GPU time of 15.6 ms. What do you do first?

Report that the build is fine, because the Quest 3 holds 72 FPS.Cut the number of objects and draw calls, to relieve the CPU.Raise the foveation level, lower the resolution scale and shrink the texture together, then run the path once.Read App GPU time against 13.9 ms, change one lever, walk the same path again, and write the before and after.

> **\[Interaktif — klik "Read App GPU time against 13.9 ms, change one lever, walk the same path again, and write the before and after."\]**
> 
> THIS PATH HOLDS
> 
> App GPU time of 15.6 ms is above 13.9 ms, so the Quest 2 is GPU bound. Team X raises the foveation level. FPS goes from 58 to 70 and App GPU time falls to 14.3 ms. Still not met, and the label on the valve is hard to read at the edge. That is an honest result: met or not met on each headset, with the numbers, and the difference explained. (Scenes 6, 9 and 11.) FICTIONAL

> **\[Interaktif — klik "Raise the foveation level, lower the resolution scale and shrink the texture together, then run the path once."\]**
> 
> If the frame rate improves you will not know which change paid, and you cannot write what each one cost. Change one lever at a time, run the path again, and write the number before and the number after. (Scene 9.) FICTIONAL

> **\[Interaktif — klik "Cut the number of objects and draw calls, to relieve the CPU."\]**
> 
> That fix is for a CPU bound scene. Here App GPU time is 15.6 ms, which is above 13.9 ms, and FPS is below 72, so the GPU is the bottleneck. Fewer objects and draw calls are the wrong lever. (Scene 6.) FICTIONAL

> **\[Interaktif — klik "Report that the build is fine, because the Quest 3 holds 72 FPS."\]**
> 
> WHERE THIS PATH BREAKS
> 
> A budget is a number you promised for one chipset. The Quest 3 answer says nothing about the Quest 2, and the low end headset is the harder promise. That is why Group Assignment 4 requires one. (Scenes 3 and 11.) FICTIONAL
> 
> Try another path

\[Deskripsi visual: gi, aha\]

\[Grafik/SVG — label: !\]

Gi

So the report is not “it ran fine”. It says met or not met on each headset, with numbers from the headset, and why the two differ.

\[Deskripsi visual: ga, cheer\]

Ga

“In this course a budget is met only if the worst view holds the refresh rate. An average over a calm view does not count.” (Scene 7.)

\[Deskripsi visual: gi, thinking\]

Gi

And if I am stuck on a number, can I ask an AI?

\[Deskripsi visual: ga, aha\]

\[Grafik/SVG — label: !\]

Ga

“AI can help you explain a number. It must not give you a number. A number that did not come from the headset is not data.” (Scene 12.)

Write your own statement for Group Assignment 4. Name your target headset, its refresh rate and your time per frame. Then complete the frame: On \_\_\_ we measured \_\_\_ against a budget of \_\_\_, so the budget was met / not met. The difference to \_\_\_ is because \_\_\_.

Nobody marks this. It stays in your browser. Bring it when you write Group Assignment 4.

0 words of 30Saved on this device

Closing

## Assignment 4 and what comes next

Group Assignment 4 turns today’s numbers into a short report, and Quiz 4 checks Weeks 9 to 11. (Scene 16.)

5%

Group Assignment 4

A performance budget and cross device test report on at least two lab headsets, one of them low end.

Indicator: whether the stated budget is met on each tested device, and whether the report explains the differences.

5%

Quiz 4

Weeks 9 to 11, one Kahoot game at the end of the session.

Source: Course Outline, Week 12 row and assessment section. The due date, file layout and marking of Group Assignment 4 are not confirmed and are not on this page. due date and marking not confirmed

### From here the build gets sound, and then real users

2.  Week 13
    
    #### Sound
    
    Sound in immersive environments and conversational interfaces.
    
3.  Week 14
    
    #### Real users
    
    Evaluation of the experience with real users, using instruments for presence, usability and cybersickness. You test your build with the real users you named in your contract.
    
4.  Week 16
    
    #### Demonstration
    
    Demonstration, oral defence and a summary of your user evaluation.
    

**Start now.** Start contacting your participants now, and plan their written consent. (Scene 17.)

Source: Course Outline, Weeks 13, 14 and 16; Week 11 (real users and consent).

## Three things to carry forward

1.  01
    
    A budget is a number you promised, for one chipset, at one refresh rate. Until it is measured on the headset it is a guess.
    
2.  02
    
    A budget is met only if the worst view holds the refresh rate. An average over a calm view does not count.
    
3.  03
    
    Numbers in your report must come from the headset. AI may help you explain a number. It must not supply one.
    

Ringkasnya

Pekan 12 membawa build tim ke dua headset laboratorium, satu kelas bawah dan satu yang lebih baru, lalu mengukur apakah anggaran render yang dijanjikan pada Pekan 9 benar-benar terpenuhi. Anggaran adalah waktu per frame pada satu refresh rate untuk satu chip: 13,9 ms pada 72 Hz, 11,1 ms pada 90 Hz, 8,3 ms pada 120 Hz. Ukur di headset, bukan di laptop, dengan OVR Metrics Tool di Quest atau Pico Metrics Tool di Pico. Anggaran terpenuhi hanya jika tampilan terburuk menahan refresh rate. Bandingkan App GPU time dengan anggaran untuk tahu apakah GPU atau CPU yang menjadi hambatan. Hemat waktu frame dengan satu perubahan sekali jalan: aset, level foveation, resolution scale, atau refresh rate. Headset laboratorium tidak punya eye tracking, jadi hanya foveation tetap yang bisa dipakai. Rendering terbagi dan rendering awan dibahas sebatas konsep. Laporan yang baik menyatakan terpenuhi atau tidak pada tiap headset dengan angka dari headset, dan menjelaskan perbedaannya. Tugas Kelompok 4 mengikuti, dan Kuis 4 mencakup materi Pekan 9 sampai 11.

Sources

-   Week 12 Scrollylecture brief, Scenes 1 to 12, 16 and 17. Prose in quotation marks, the lists, the tables and the Team X numbers are taken from it.
-   Meta Horizon developer documentation, _Unity performance targets_ (read 28 Oct 2026): [developers.meta.com/horizon/documentation/unity/unity-perf](https://developers.meta.com/horizon/documentation/unity/unity-perf/).
-   Meta Horizon, _Monitor Performance with OVR Metrics Tool_ and _OVR Metrics Tool Stats Definition Guide_ (read 18 Nov 2026): [developers.meta.com/horizon/documentation/unity/ts-ovrstats](https://developers.meta.com/horizon/documentation/unity/ts-ovrstats).
-   Meta Horizon, _OVR Metrics Tool best practices_ (read 18 Nov 2026): [developers.meta.com/horizon/documentation/unity/ts-ovr-best-practices](https://developers.meta.com/horizon/documentation/unity/ts-ovr-best-practices/).
-   Meta Horizon, _WebXR Fixed Foveated Rendering_ (read 18 Nov 2026): [developers.meta.com/horizon/documentation/web/webxr-ffr](https://developers.meta.com/horizon/documentation/web/webxr-ffr/). MDN, `XRProjectionLayer.fixedFoveation`, experimental: [developer.mozilla.org](https://developer.mozilla.org/docs/Web/API/XRProjectionLayer/fixedFoveation).
-   PICO developer documentation, _Metrics Tool_: [sdk.picovr.com/docs/MetricsTool](https://sdk.picovr.com/docs/MetricsTool/en/chapter_one.html); _Unity XR SDK performance guide_: [sdk.picovr.com/docs/UnityXRSDK](https://sdk.picovr.com/docs/UnityXRSDK/en/chapter_six.html) (read 18 Nov 2026). The Pico Unity SDK foveation reference is for an older SDK version, so no call name is quoted on this page.
-   UploadVR, _Red Matter 2 Reveals Pico 4’s GPU Performance Advantage Over Quest 2_: [uploadvr.com/red-matter-2-pico-4-performance](https://uploadvr.com/red-matter-2-pico-4-performance/).
-   Doerner, Broll, Grimm and Jung (2022), _Virtual and Augmented Reality_: foveated rendering with eye tracking (PDF p. 179 \[170\] and p. 261 \[252\]); §7.1.1 latency requirements (PDF pp. 255 to 257 \[246 to 248\]). Jerald (2016), _The VR Book_, Ch. 15 Latency (PDF pp. 218 to 228 \[183 to 193\]).
-   All web sources were read on 18 Nov 2026 unless another date is given. None has been tested on the lab devices.

![](https://giga-xr.github.io/course/_ds/assets/logos/giga-mark.svg)Graphics, Interaction, Games & Analytics · Institut Teknologi Sepuluh Nopember

Extended Reality (EF234711 | EA234505), Week 12 of 16: performance and cross device testing on standalone headsets. Prepared for classroom use. Prose in quotation marks, and every list and table row, is the lecturer’s, taken from the Week 12 brief, with the scene cited inline. Gi’s lines, the glossary wording that restates the brief, the branch scenario and the sentences that join the quoted ones are written for this page.

All drawings are original schematics made for this page from the brief’s descriptions. Team X and its valve scene are fictional, and every Team X number is invented. The Pico rows are a working assumption. Tool facts were read on public pages on 18 Nov 2026 and have not been tested on the lab devices. The 12 minutes on the cover is the middle of the brief’s 11 to 13 minute reading target. This page shows no student data.
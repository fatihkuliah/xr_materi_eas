# Two Answers from the Same Photos · Week 10 · EF234711 | EA234505 Extended Reality

Sumber: https://giga-xr.github.io/course/lectures/w10-two-answers/index.html

\[Deskripsi visual: Back to the course index\]

[![GIGA](https://giga-xr.github.io/course/_ds/assets/logos/giga-mark.svg)

\[Gambar: GIGA\]

EF234711 | EA234505  
Extended Reality · GIGA](https://giga-xr.github.io/course/index.html "All lectures · course index")Reflection

Lab theme

\[Deskripsi visual: Sections\]

Extended Reality · EF234711 | EA234505Week 10 of 16 · Mini-lecture A · 12 minutes

# Two Answers from the Same Photos

A set that held lets a tool say where every photo was taken; today that is used to build something. The batik box and the glossy mug are the running examples.

Begin the lectureScroll at your own pace; the page holds your place.

\[Deskripsi visual: Gi\]

\[Grafik/SVG — label: ?\]

Gi

\[Deskripsi visual: Ga\]

Ga

Gi asks the questions you are probably about to ask. Ga answers them.

What we cover

1.  01Two answers from the same photos
2.  02Gi's question
3.  03One set of photos, two ways to build
4.  04Answer one: a surface
5.  05Inside a Gaussian splat
6.  06What each one is good for
7.  07Both are guesses outside your photos
8.  08Your call
9.  09Resolution
10.  10Reflection
11.  11Three things to carry forward

## Two answers from the same photos

Week 9: photos to poses _\[Glosarium — Pose: Where a photo was taken from: where the camera was and which way it pointed. Week 9: a set that held lets a tool say where each photo was taken.\]_ . Week 10: poses to an asset. Two answers.

> **\[Interaktif — klik "poses"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Week 9: photos to poses. Week 10: poses to an asset. Two answers.

Last week you made your photos hold. A set that held means a tool can say where each photo was taken. (Scene 1.)

Today the tool uses those places to build something real from your photos. There are two different ways to do that, and you will get both from the same photos. (Scene 1.)

Three numbers frame the page.

2

Answers from the same photos

A surface and a radiance field. Source: Scene 1, “Two answers.”

4

Places to walk into a scan from

Along your path, off your path, behind or under, and very close. Source: Scene 6.

1

Real length to measure

A scan made from photos has no real size until you measure one length of your object. Source: Scene 6.

\[Deskripsi visual: gi, confused\]

\[Grafik/SVG — label: ?\]

Gi

Last week my photos held. Now the tool offers two different results from them. Is one of them simply better, and why would I ever want the other?

\[Deskripsi visual: ga, thinking\]

Ga

“Today the tool uses those places to build something real from your photos. There are two different ways to do that, and you will get both from the same photos.” (Scene 1.)

\[Deskripsi visual: gi, thinking\]

Gi

Two ways, so what does each one actually store?

\[Deskripsi visual: ga, aha\]

\[Grafik/SVG — label: !\]

Ga

“A radiance field does not store a surface. It stores how much light leaves each place, in each direction.” (Scene 3.) The page takes the surface first, then that.

## One set of photos, two ways to build

One answer is a surface. The other stores how light leaves each place. Take them in turn.

\[Grafik/SVG: Three photos, each with the pose it was taken from, lead to two answers: a mesh with a texture, and a radiance field or Gaussian splat. — label: PHOTOS, EACH WITH ITS POSE · Mesh · with a texture · Radiance field · NeRF or splat · Schematic. Not to scale.\]

1 · Two answers

\[Grafik/SVG: One cube shown three times: as matched and placed points, joined into triangles, and painted from the photos. — label: points · triangles · painted · match, place, join, paint\]

2 · A surface

\[Grafik/SVG: A pixel on the left sends a line of sight to the right. At five places along it, the program asks a small neural network how much light leaves that place in that direction. — label: small neural network · light by place and direction · pixel · many questions along one line of sight\]

3 · A radiance field

\[Grafik/SVG: A cloud of overlapping soft translucent blobs of different sizes, shapes and colours. — label: position, size and shape · opacity, colour by direction\]

4 · A Gaussian splat

Step by step

### The same photos, two answers

A set that held lets a tool say where every photo was taken; today that is used to build something. There are two different ways to do that, and you get both from the same photos. (Scene 1.)

### Answer one: a surface

Photogrammetry _\[Glosarium — Photogrammetry: Matches many points between photos, places each in 3D by parallax, joins them into triangles and paints them from the photos.\]_ matches many points between photos, places each in 3D by parallax _\[Glosarium — Parallax: The shift of near things against far things when you see them from two different places. A point seen from two different places can be placed in 3D. (Week 9.)\]_ , joins them into triangles and paints them from the photos. The result is a mesh _\[Glosarium — Mesh: A surface made of triangles. Every game engine understands it.\]_ with a texture _\[Glosarium — Texture: The colours taken from the photos and painted onto the triangles.\]_ , which every game engine understands. (Scene 2.)

> **\[Interaktif — klik "mesh"\]**
> 
> with a texture, which every game engine understands. (Scene 2.)

> **\[Interaktif — klik "parallax"\]**
> 
> , joins them into triangles and paints them from the photos. The result is a mesh with a texture, which every game engine understands. (Scene 2.)

> **\[Interaktif — klik "Photogrammetry"\]**
> 
> matches many points between photos, places each in 3D by parallax, joins them into triangles and paints them from the photos. The result is a mesh with a texture, which every game engine understands. (Scene 2.)
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Photogrammetry matches many points between photos, places each in 3D by parallax, joins them into triangles and paints them from the photos. The result is a mesh with a texture, which every game engine understands. (Scene 2.)

### Answer two: a radiance field

A radiance field _\[Glosarium — Radiance field: Not a surface. It stores how much light leaves each place, in each direction.\]_ does not store a surface. It stores how much light leaves each place, in each direction. NeRF _\[Glosarium — NeRF: Mildenhall and colleagues, 2020. A radiance field kept in a small neural network.\]_ , from Mildenhall and colleagues in 2020, keeps this in a small neural network. To draw one pixel, the program asks the network many questions along a line of sight. (Scene 3.)

> **\[Interaktif — klik "radiance field"\]**
> 
> does not store a surface. It stores how much light leaves each place, in each direction. NeRF, from Mildenhall and colleagues in 2020, keeps this in a small neural network. To draw one pixel, the program asks the network many questions along a line of sight. (Scene 3.)
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> A radiance field does not store a surface. It stores how much light leaves each place, in each direction. NeRF, from Mildenhall and colleagues in 2020, keeps this in a small neural network. To draw one pixel, the program asks the network many questions along a line of sight. (Scene 3.)

### Answer two, made fast: a splat

A Gaussian splat _\[Glosarium — Gaussian splat: A cloud of millions of small soft blobs. Each blob has a position, a size and shape, a transparency, and a colour that changes with the viewing direction.\]_ is a cloud of millions of small soft blobs. It starts from the sparse points of the pose step, is tuned to match your photos, and is drawn fast by sorting and blending. (Scene 4.)

> **\[Interaktif — klik "Gaussian splat"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> A Gaussian splat is a cloud of millions of small soft blobs. It starts from the sparse points of the pose step, is tuned to match your photos, and is drawn fast by sorting and blending. (Scene 4.)

Sources: Scenes 1 to 4 of the Week 10 Mini-lecture A source. NeRF: Mildenhall and colleagues, 2020, as named in Scene 3. Drawings are schematics made for this page. full reference not supplied

Answer one

## A surface: match, place, join, paint

Photogrammetry matches many points between photos, places each in 3D by parallax, joins them into triangles and paints them from the photos. (Scene 2.)

\[Grafik/SVG: Left: three photos of a patterned box taken from slightly different places. Middle: the generated model in wireframe view. Right: the textured model. — label: photos of the object · wireframe · textured model\]

Schematic redrawn for this page after the structure of Doerner et al. 2022, Fig. 3.1 (PDF p. 82): photos of an object, the generated model in wireframe view, the textured model. It keeps the book’s three stages and is not a copy of the book’s figure.

2.  Step 1
    
    #### Match
    
    With the poses known, the tool matches many more points between pairs of photos than the tracker needed.
    
3.  Step 2
    
    #### Place
    
    A point seen from two different places can be placed in 3D. That is the parallax from Week 9.
    
4.  Step 3
    
    #### Join
    
    The points are joined into triangles.
    
5.  Step 4
    
    #### Paint
    
    The triangles are painted with colours from the photos. The result is a mesh with a texture, which every game engine understands.
    

### Weak on: shiny, see-through, plain, thin

shinysee-throughplainthin

The batik box example

The easier of the two running examples. A glossy mug is harder to scan than a batik box. (Scene 2.)

The glossy mug example

It fails where matching fails: shiny surfaces, see-through ones, plain walls and thin parts. That is why a glossy mug is harder to scan than a batik box. (Scene 2.)

Where the camera never looked you get gaps, and where it guessed you get skins: colour stretched over a place nobody saw (Jerald, §21.6). (Scene 2.)

Answer two, made fast

## Inside a Gaussian splat

A Gaussian splat stores millions of soft blobs, starts from the sparse points of the pose step, is tuned to match your photos, and is drawn fast by sorting and blending. (Scene 4.) Select a numbered point to read each step.

\[Grafik/SVG: How a Gaussian splat is made and drawn. Start from the sparse points of the pose step. They become millions of soft blobs. The blobs are adjusted until pictures drawn from the photo positions match the photos. To draw, the graphics card sorts and blends the blobs, fast enough for real time. Along the bottom: the cost, overdraw, millions of blobs and a large file. — label: TUNED TO YOUR PHOTOS · Sparse points · found with the poses · Soft blobs · millions of them · Adjust until the pictures match · drawn from your photo positions · adjust · DRAWN IN REAL TIME · Sort and blend · on the graphics card · The picture on screen · fast enough for real time · The cost: every blob is a little transparent · overdraw, millions of blobs, a large file\]

12345

> **\[Interaktif — klik "5"\]**
> 
> The cost is that every blob is a little transparent, so splats overdraw heavily, and a scan is easily millions of blobs and tens or hundreds of megabytes.

> **\[Interaktif — klik "4"\]**
> 
> 4\. Sort and blend (Scene 4)
> 
> To draw, the graphics card sorts the blobs and blends them. This is something graphics cards do well, so it is fast enough for real time.

> **\[Interaktif — klik "3"\]**
> 
> 3\. Adjust until the pictures match (Scene 4)
> 
> It then adjusts the blobs until pictures drawn from your photo positions match your photos.

> **\[Interaktif — klik "2"\]**
> 
> 2\. Soft blobs (Scene 4)
> 
> A Gaussian splat is a cloud of millions of small soft blobs. Each blob has a position, a size and shape, a transparency, and a colour that changes with the viewing direction.

> **\[Interaktif — klik "1"\]**
> 
> 1\. Sparse points (Scene 4)
> 
> The tool starts from the sparse points it found when it recovered the poses (Kerbl and colleagues, 2023).
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Select a numbered point to read its annotation.

**5\. The cost (Scene 4)**

The cost is that every blob is a little transparent, so splats overdraw _\[Glosarium — Overdraw: Pixels painted more than once. Every blob in a splat is a little transparent, so splats overdraw heavily.\]_ heavily, and a scan is easily millions of blobs and tens or hundreds of megabytes.

Schematic drawn for this page from the Scene 4 slide; the source did not supply a pipeline diagram. Sources for the process: Scene 4 (Kerbl and colleagues, 2023). The cost figures (“millions”, “tens or hundreds of megabytes”) are the source’s own and are not measured values. no exact number

Why not the NeRF? It gives real shine and soft edges, because the colour can change with the direction you look from. But it is slow to train and slow to draw, so it does not run on a headset. (Scene 3.)

Which one for which question

## What each one is good for

A mesh is a surface with collision, lighting and exact edges; a splat is an appearance with shine and soft detail but no surface. (Scene 5.)

Mesh

Splat

What is stored

Triangles + texture

Soft blobs

Draws well

Matte, solid, hard edges

Shine, fuzz, soft edges

Cannot do

Shiny, thin, see-through

Collision, relighting, exact edges

Costs the budget

Triangles, draw calls, texture

Splat count, overdraw, file size

Where it runs

Any engine

Needs a splat renderer

1.  A mesh is a surface. You can collide with it, light it, and edit it. But photogrammetry struggles with shine, thin parts and plain surfaces.
2.  A splat is an appearance. It keeps shine and fuzz and soft edges. But there is no surface in it, so nothing stops a hand from going through, the light in it is the light on the day you shot it, and it needs a renderer that knows splats.
3.  They can work together: a splat to look at and a rough mesh to collide with.
4.  Neither is better. They answer different questions, and your app decides which question you are asking.

Source: Scene 5, table and narration, verbatim.

The limit of both

## Both are guesses outside your photos

A scan is trustworthy only where a photo looked from; everywhere else the tool guesses. (Scene 6.)

Both methods learn only from your photos. Where no photo looked, the tool guesses: a hole, a floater _\[Glosarium — Floater: One of the guesses Scene 6 names for a place where no photo looked: a hole, a floater, a smear, or a skin. The source gives no further definition.\]_ , a smear, or a skin. floater, smear: no definition in source

> **\[Interaktif — klik "floater"\]**
> 
> , a smear, or a skin. FLOATER, SMEAR: NO DEFINITION IN SOURCE
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Both methods learn only from your photos. Where no photo looked, the tool guesses: a hole, a floater, a smear, or a skin. FLOATER, SMEAR: NO DEFINITION IN SOURCE

\[Grafik/SVG: Top-down view. A square object in the middle, a ring of fourteen photo positions around it, and a shaded band around the ring that marks the viewing region. Four numbered diamonds mark the four looks: along the path, off the path, behind or under, and very close. — label: VIEWING REGION: WHERE YOUR PHOTOS LOOKED FROM · batik box, from above · OUTSIDE THE REGION, THE TOOL GUESSES · 1 · 2 · 3 · 4\]

\[Deskripsi visual: The four looks\]

1Along your path2Off your path3Behind or under4Very close

> **\[Interaktif — klik "3Behind or under"\]**
> 
> Look 3: behind or under. Ask one question: did a photo look from here? Where none did, the tool guesses: a hole, a floater, a smear, or a skin.

> **\[Interaktif — klik "2Off your path"\]**
> 
> Look 2: off your path. Ask one question: did a photo look from here? Where none did, the tool guesses: a hole, a floater, a smear, or a skin.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Look 1: along your path. Ask one question: did a photo look from here? Where none did, the tool guesses: a hole, a floater, a smear, or a skin.

**Look 4: very close.** Ask one question: did a photo look from here? Where none did, the tool guesses: a hole, a floater, a smear, or a skin.

Schematic drawn for this page from the Scene 6 slide: four looks and a viewing region. The positions of the four diamonds are illustrative. The page does not claim a result for any look; on your own scan, walking in is how you find out.

1.  So the region from which your scan can be trusted is the region your photos covered (the viewing region _\[Glosarium — Viewing region: The region from which your scan can be trusted: the region your photos covered.\]_ ). Walk into it from four places: along your path, off your path, behind or under, and very close.

> **\[Interaktif — klik "viewing region"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> So the region from which your scan can be trusted is the region your photos covered (the viewing region). Walk into it from four places: along your path, off your path, behind or under, and very close.

3.  Every defect you find has a cause in your Capture Plan. That is how you fix it: change the slot, not the tool.

**Measure one length.** A scan made from photos has no real size. Measure one real length of your object, so that in Week 11 you can put it in your app at the right size.

A scan is only trustworthy where a photo looked from.

Your call

\[Deskripsi visual: gi, thinking\]

Your app shows a glossy mug example. A visitor should see it shine, and should be able to pick it up. Your photos held, so the tool can say where each one was taken. What do you build from them?

A mesh from photogrammetry, because every game engine understands it.A Gaussian splat only, because it keeps the shine.A NeRF, because it gives real shine and soft edges.A splat to look at, and a rough mesh to collide with.

> **\[Interaktif — klik "A splat to look at, and a rough mesh to collide with."\]**
> 
> THIS PATH HOLDS
> 
> This answers both halves of the request. They can work together: a splat to look at and a rough mesh to collide with. The splat carries the shine; the mesh is the surface a hand can meet. Neither is better. They answer different questions, and your app decides which question you are asking. (Scene 5.) EXAMPLE

> **\[Interaktif — klik "A NeRF, because it gives real shine and soft edges."\]**
> 
> The shine is real, because the colour can change with the direction you look from. But NeRF is slow to train and slow to draw, so it does not run on a headset. (Scene 3.) EXAMPLE

> **\[Interaktif — klik "A Gaussian splat only, because it keeps the shine."\]**
> 
> It does keep shine and fuzz and soft edges. But there is no surface in it, so nothing stops a hand from going through, and the visitor cannot pick the mug up. The light in it is also the light on the day you shot it, and it needs a renderer that knows splats. (Scene 5.) EXAMPLE

> **\[Interaktif — klik "A mesh from photogrammetry, because every game engine understands it."\]**
> 
> WHERE THIS PATH BREAKS
> 
> The engine is not the problem; the mug is. Photogrammetry fails where matching fails: shiny surfaces, see-through ones, plain walls and thin parts. That is why a glossy mug is harder to scan than a batik box. (Scene 2.) A mug that must be shown shining is exactly that case. EXAMPLE
> 
> Try another path

\[Deskripsi visual: gi, aha\]

\[Grafik/SVG — label: !\]

Gi

So the question was never which one is better. A mesh gives me a surface, a splat gives me an appearance, and my app has to say which one it needs.

\[Deskripsi visual: ga, cheer\]

Ga

“Neither is better. They answer different questions, and your app decides which question you are asking.” (Scene 5.)

\[Deskripsi visual: gi, thinking\]

Gi

And how far can I trust whichever one I pick?

\[Deskripsi visual: ga, aha\]

\[Grafik/SVG — label: !\]

Ga

“A scan is trustworthy only where a photo looked from; everywhere else the tool guesses.” (Scene 6.)

Name one defect you expect to find in your own scan: a hole, a floater, a smear or a skin. Which slot of your Capture Plan (SUBJECT, PATH, CONDITIONS or CHECK) is its cause, and what would you change in that slot? Remember: change the slot, not the tool.

Nobody marks this. It stays in your browser. Bring it with your scan.

0 words of 30Saved on this device

## Three things to carry forward

1.  01
    
    A mesh is a surface with collision, lighting and exact edges; a splat is an appearance with shine and soft detail but no surface.
    
2.  02
    
    Neither is better. They answer different questions, and your app decides which question you are asking.
    
3.  03
    
    A scan is trustworthy only where a photo looked from; everywhere else the tool guesses. Every defect you find has a cause in your Capture Plan, so change the slot, not the tool.
    

\[Deskripsi visual: ga, cheer\]

Next week

Measure one real length of your object, so that in Week 11 you can put it in your app at the right size.

Sources

-   Week 10 Mini-lecture A, Scenes 1 to 6 (lecturer’s NotebookLM source). All prose in quotation marks, the comparison table and the numbered lists are taken from it.
-   Doerner, Broll, Grimm & Jung (2022). Virtual and Augmented Reality. Fig. 3.1, Generation of 3D models using photogrammetry software (PDF p. 82). Used as the structure for one schematic.
-   Jerald (2016 file; 2015 edition). The VR Book. §21.6, as cited in Scene 2 for gaps and skins.
-   Kerbl, Kopanas, Leimkühler & Drettakis (2023). 3D Gaussian splatting for real-time radiance field rendering. ACM Transactions on Graphics 42(4): [doi.org/10.1145/3592433](https://doi.org/10.1145/3592433)
-   Mildenhall and colleagues (2020), NeRF, as named in Scene 3. A full reference was not supplied.

![](https://giga-xr.github.io/course/_ds/assets/logos/giga-mark.svg)Graphics, Interaction, Games & Analytics · Institut Teknologi Sepuluh Nopember

Extended Reality (EF234711 | EA234505), Week 10 of 16, Mini-lecture A: two answers from the same photos. Prepared for classroom use. Prose in quotation marks, and every list and table row, is the lecturer’s, taken verbatim from the Week 10 Mini-lecture A source, with the scene number cited inline. Gi’s lines, the glossary wording that restates the source, the branch scenario and the sentences that join the quoted ones are written for this page.

All drawings are original schematics made for this page from the slides’ descriptions; one takes its three stages from a book figure and is not a copy of it. Figures tagged unsourced are not sourced in the Week 10 text. The batik box and the glossy mug are the lecturer’s running examples. This page shows no student data.
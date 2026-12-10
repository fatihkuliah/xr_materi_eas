# Where Is the Camera? · Week 09 · EF234711 | EA234505 Extended Reality

Sumber: https://giga-xr.github.io/course/lectures/w09-where-is-the-camera/index.html

\[Deskripsi visual: Back to the course index\]

[![GIGA](https://giga-xr.github.io/course/_ds/assets/logos/giga-mark.svg)

\[Gambar: GIGA\]

EF234711 | EA234505  
Extended Reality · GIGA](https://giga-xr.github.io/course/index.html "All lectures · course index")What fills the budget

Lab theme

\[Deskripsi visual: Sections\]

Extended Reality · EF234711 | EA234505Week 09 of 16 · Sub-CPMK 3 · 15 minutes

# Where Is the Camera?

Camera tracking and 3D rendering for immersive environments. A headset knows where you are only because it keeps finding the same things in the world, and your phone scan next week depends on exactly the same trick.

Begin the lectureSessions: IF Thu 29 Oct 2026, 09:40 WIB · RKA Fri 30 Oct 2026, 12:30 WIB. Group Assignment 3 starts. Scroll at your own pace; the page holds your place. Tool for Scene 12: [Tracker’s Eye](https://giga-xr.github.io/course/tools/trackers-eye/index.html).

\[Grafik/SVG: Cover drawing: an isometric table with a phone lying on it, a small box with a busy pattern beside it, and a headset on a stand. Thin dotted lines run from the headset's front cameras to a few marked points on the box, and the same kind of dotted lines run from the phone's lens to the same points. — label: phone · headset on a stand · patterned box\]

Schematic drawn for this page from the Scene 1 brief: a table with a phone, a box with a busy pattern, and a headset on a stand. Dotted lines run from the headset cameras and from the phone lens to the same marked points. Not to scale.

What we cover

1.  01A headset knows where you are
2.  02Blind the headset
3.  03Gi's question
4.  04From images to a pose
5.  05Inside the tracker
6.  06The same algorithm, run backwards
7.  07Six capture rules
8.  08Move the phone, do not only turn it
9.  09The Capture Plan
10.  10Checking a set: held, bent, broke
11.  11Turn the camera around
12.  12The frame budget
13.  13What fills the budget
14.  14Your scan against the budget
15.  15Group Assignment 3, and next week
16.  16Your call
17.  17Resolution
18.  18Reflection
19.  19Three things to carry forward

## A headset knows where you are only because it keeps finding the same things in the world

For eight weeks you have used headsets that know where your head is. Today you find out how they know.

The answer matters for the next three weeks, because next week your phone photos go through the same kind of algorithm, run backwards.

So we start by watching a headset forget where it is. Three numbers frame the page.

6

Numbers that place a camera

Three for position, three for orientation: 6 degrees of freedom. Source: Doerner et al. 2022, §4.3, PDF p. 134 (printed p. 125).

13.9 ms

One frame at 72 Hz

Meta: interactive apps must reach at least 72 FPS. 13.9 ms is the brief’s Scene 14 figure (1000 ms divided by 72). Source: Meta Horizon developer documentation, accessed 28 Oct 2026.

below 50 ms

Recommended latency for headsets

Abrash put the limit for “real” near 20 ms. Source: Doerner et al. 2022, §7.1.1, PDF p. 255 to 257 (printed p. 246 to 248).

The main scroll moment

## Blind the headset

When the headset’s cameras are covered, it still knows which way you face but no longer knows where you stand; what it kept and what it lost tells you what a camera tracker needs. (Scene 2.)

In class, one of you wore the headset while I covered its cameras with my hands. Watch what the world did.

\[Deskripsi visual: What the wearer sees\]

1Cameras uncovered2Hands over the cameras3Blank white wall at 30 cm

> **\[Interaktif — klik "2Hands over the cameras"\]**
> 
> hands over the cameras
> 
> Beat 1: both hands cover the cameras. The curved arrow still works. The straight arrow is crossed out.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> step: view follows
> 
> Beat 0: nothing covered. The view follows a turn of the head and a step sideways.

\[Grafik/SVG: The wearer, side view, with the cameras uncovered, facing a blank white wall 30 centimetres away. The view lines end on the wall, which has no marked points. — label: blank wall · 30 cm\]

\[Grafik/SVG: What the wearer sees: the room view. A curved arrow for turning the head is still good. A straight arrow for stepping sideways is red and crossed out, because nothing moves or the view drifts. — label: turn: view follows · step: nothing moves\]

Beat 2: hands removed, the headset faces a blank white wall from 30 cm. The same red arrow appears.

“When the cameras were covered, the headset still knew which way I was facing, but it lost where I was standing, because its cameras had nothing to see.”

Hide the answer

> **\[Interaktif — klik "Finish the sentence for yourself first, then show the answer"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> “When the cameras were covered, the headset still knew \_\_\_, but it lost \_\_\_, because \_\_\_.”
> 
> Finish the sentence for yourself first, then show the answer

Kept

Orientation. Turning the head still turned the view.

Lost

Position. Stepping sideways did nothing, or the world slid away.

1.  Turning the head still worked. The view followed. But stepping sideways did nothing, or the world slid away.
2.  Then we tried a blank white wall, close up, with the cameras uncovered. The same thing happened.
3.  Finish the sentence for yourself: the headset still knew which way I was facing, but it lost where I was standing, because its cameras had nothing to see. Keep those two columns, kept and lost. The rest of this page explains them.

Source: classroom demonstration (Week 9 lesson plan, Phase 1). Behaviour on loss of tracking varies by headset and system version; this page describes what the class saw, not a vendor message.

\[Deskripsi visual: gi, confused\]

\[Grafik/SVG — label: ?\]

Gi

The cameras were covered, so why did turning my head still work? What did the headset keep, and what did it lose?

\[Deskripsi visual: ga, thinking\]

Ga

“Every camera, in a headset, a phone or a game engine, is described by a pose and a lens.” “Tracking goes from the image to the pose: what must my position be, if I see this?” (Scene 3.)

\[Deskripsi visual: gi, thinking\]

Gi

And why did a blank white wall do the same thing as covered cameras?

\[Deskripsi visual: ga, aha\]

\[Grafik/SVG — label: !\]

Ga

“A camera tracker does not see objects; it finds small, distinctive patches of the image called features, and it can only track where such features exist.” (Scene 4.)

## From images to a pose

A camera is a pose plus a lens. Tracking goes from images to the pose; rendering goes from the pose to images. The headset’s inside-out tracker and the reconstruction tool you use next week need the same things from the world, so whatever breaks the tracker will break your scan.

\[Grafik/SVG: A camera drawn as a small pyramid, the view frustum, in a room. Blue axes at its apex mark the pose. Amber lines widen the pyramid to mark the lens. An arrow from the room into the camera is labelled tracking: image to pose. An arrow from the camera back into the room is labelled rendering: pose to image. — label: pose · lens · tracking: image to pose · rendering: pose to image\]

1 · Pose and lens

\[Grafik/SVG: Two isometric objects side by side. A box wrapped in patterned cloth is covered with small blue dots, one for each feature. A white glossy mug has almost none, plus one bright highlight on the mug marked with a red ring and the label moves when you move. — label: many features · almost none · moves when · you move\]

2 · Features

\[Grafik/SVG: Two photos of the patterned box, side by side, drawn twice. On the left every match is drawn and many cross wildly in red. On the right the crossing ones are removed by RANSAC and the remaining lines run in parallel bundles in blue. A counter falls from 214 matches to 189 agree. — label: 214 matches · 189 agree · → · RANSAC\]

3 · Matches that agree

\[Grafik/SVG: A top-down room. A camera walks a circular path and drops blue feature dots. The drawn path drifts outward from the true circle, leaving an amber gap. When the camera returns near its start, a dotted arc snaps the path and the dots back into place, labelled loop closed. In a side inset a person walks through the room and leaves a trail of red dots that are crossed out. — label: loop closed · drift (amber gap) · moving things lie\]

4 · Loop closing

\[Grafik/SVG: Two sensors feed one pose arrow. A gyroscope icon, marked kept, gives a line that keeps the pose arrow turning. A camera icon, marked lost, gives a greyed-out line, so the pose arrow keeps rotating but stops moving. — label: Kept: orientation · Lost: position · one pose\]

5 · Two sensors

Step by step

### A camera is a pose plus a lens

“Every camera, in a headset, a phone or a game engine, is described by a pose _\[Glosarium — Pose: Where the camera is and which way it points: position x, y, z plus orientation yaw, pitch, roll. That is 6 degrees of freedom. Week 2: 3DoF is orientation only; 6DoF is orientation and position.\]_ (where it is and which way it points, six numbers) and a lens _\[Glosarium — Lens: How the camera maps the world onto the image. Its parameters are the focal length and the image centre, and together they set the field of view.\]_ (how it maps the world onto the image); tracking estimates the pose, rendering uses both.” (Scene 3.)

> **\[Interaktif — klik "pose"\]**
> 
> (where it is and which way it points, six numbers) and a lens (how it maps the world onto the image); tracking estimates the pose, rendering uses both.” (Scene 3.)
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> “Every camera, in a headset, a phone or a game engine, is described by a pose (where it is and which way it points, six numbers) and a lens (how it maps the world onto the image); tracking estimates the pose, rendering uses both.” (Scene 3.)

### Features: things a tracker can find again

“A camera tracker does not see objects; it finds small, distinctive patches of the image called features _\[Glosarium — Feature: A small patch of the image that stands out from its neighbours, usually a corner or a spot.\]_ , and it can only track where such features exist.” (Scene 4.)

### Matching, and the matches that agree

“The tracker matches features between two images and keeps only the matches that agree on one camera movement; the number that agree is how confident it can be.” (Scene 5.)

### Mapping while locating, and closing the loop

“Inside-out tracking builds a map of features while it locates itself in that map (SLAM _\[Glosarium — SLAM: Simultaneous localization and mapping. There is no map at the start; the map grows as the camera moves.\]_ ); small errors pile up as it explores, and they are corrected when it recognises a place it has already seen.” (Scene 6.)

> **\[Interaktif — klik "SLAM"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> “Inside-out tracking builds a map of features while it locates itself in that map (SLAM); small errors pile up as it explores, and they are corrected when it recognises a place it has already seen.” (Scene 6.)

### Two sensors, one pose

“Headsets fuse fast inertial sensors, which are good at orientation but drift in position, with slower cameras, which fix position against the map; that is why orientation survived the hook and position did not.” (Scene 7.)

Sources: Doerner et al. 2022, §4.3 (PDF p. 134), §4.3.3 (PDF p. 136 to 137), §4.3.4 (PDF p. 139), §4.2.3 and §4.3.5 (PDF p. 123 to 124 and 140). The counter in step 3 (214 matches, 189 agree) is illustrative, from the synthetic sample set in Tracker’s Eye. illustrative

Inside the tracker

## Where each step sits

The same path, drawn once. Select a numbered point to read what happens there, and why it matters for your capture.

\[Grafik/SVG: The path from camera image to pose and on to the displayed image. Top row, left to right: camera image, features with descriptors, matches, matches that agree (RANSAC), pose. Below the middle: a map built by SLAM, with a loop closing arrow back to the features. Below the right: the inertial sensors feeding the pose. Bottom row: pose becomes two virtual cameras, which draw two eye images, shown on the display within the frame budget. — label: TRACKING: IMAGE TO POSE · Camera image · Features · with descriptors · Matches · Matches that agree · RANSAC · Pose · 6 numbers · Map of features · SLAM · loop closing pulls the map back · Inertial sensors · IMU: fast, orientation · fuse both · RENDERING: POSE TO IMAGE · Two virtual · cameras · Two eye images · inside the frame budget\]

12345678

> **\[Interaktif — klik "7"\]**
> 
> 7\. Two virtual cameras (Scene 13)
> 
> Turn the camera around. In Act II the tracker went from images to a pose. Rendering goes from the pose to images. Every frame, the engine reads the newest head pose, places two virtual cameras where your eyes are, a few centimetres apart, and draws the scene twice, once for each eye. Source: Doerner et al. 2022, §7.3, PDF p. 280 to 281.

> **\[Interaktif — klik "6"\]**
> 
> 6\. Inertial sensors (Scene 7)
> 
> The inertial sensors measure how fast it turns and accelerates. They answer within a millisecond and are very good at orientation. But to get position they must add up acceleration twice, and every small error is added up with it, so position drifts within seconds. The cameras are slower but they can say where you are against the map, as long as they see features. So the headset fuses both and predicts slightly ahead, so the image is ready when the head gets there. Source: Doerner et al. 2022, §4.2.3 (PDF p. 123 to 124) and §4.3.5 (PDF p. 140).

> **\[Interaktif — klik "5"\]**
> 
> 5\. Map and loop closing (Scene 6)
> 
> Your headset does not arrive with a map of the classroom. It builds one while it works out where it is in it. Every new step adds a little error, so a long walk into new territory slowly drifts. When the tracker recognises a place it has already seen, it pulls the whole map back into shape. That is called closing the loop. And anything that moves, a person walking past or a screen playing a video, gives features that lie. The tracker has to ignore them, or the map goes wrong. Keep both ideas. They become two of your capture rules: end where you began, and keep the scene still. Recall the Week 8 remedial card: SLAM’s feature matching is classical computer vision, not machine learning. Source: Doerner et al. 2022, §4.3.4, PDF p. 139.

> **\[Interaktif — klik "4"\]**
> 
> 4\. Pose (Scene 3)
> 
> That movement is the new camera pose. Many agreeing matches: a strong link. Few: a weak link. Almost none: the tracker is lost. Source: Doerner et al. 2022, §4.3, PDF p. 134: the transformation has a rotation and a translation, three degrees of freedom each, so the whole transformation has six.

> **\[Interaktif — klik "3"\]**
> 
> 3\. Matches that agree (Scene 5)
> 
> The tracker tries many possible camera movements at random and keeps the one that the largest number of matches agree with. That method is called RANSAC. The matches that agree tell the tracker how the camera moved. The number that agree tells it how sure it can be. Remember that number: when you check your own photos this week, it is the number on every link. Source: Doerner et al. 2022, §4.3.3 (Fischler and Bolles 1981).

> **\[Interaktif — klik "2"\]**
> 
> 2\. Matches (Scene 5)
> 
> Once each image has its features, the tracker matches them: every feature in the first image looks for the most similar one in the second. Many of those matches are wrong. Two patches of the same fabric can look alike. Source: Doerner et al. 2022, §4.3.3, PDF p. 136 to 137.

> **\[Interaktif — klik "1"\]**
> 
> 1\. Features (Scene 4)
> 
> A tracker does not recognise your table or your chair. It finds small patches of the image that stand out from their neighbours: corners, spots, the edge of a printed letter. These are called features. For each feature it stores a short descriptor, so that it can recognise the same patch in the next image. Detectors you will meet: SIFT, SURF, ORB (fast enough for phones). Good for features: printed fabric, wood grain, text, gravel, a cluttered shelf. Poor for features: a white wall, a glossy mug, glass, a mirror, a black screen. Shiny surfaces are worse than plain ones: a reflection looks like a feature, but it moves when you move, so it tells the tracker the wrong thing. That is the blank wall from the hook. Concept check: batik cloth or a white ceramic mug: which gives the tracker more to hold on to? And why can a shiny surface be worse than a plain one? Source: Doerner et al. 2022, §4.3.3, PDF p. 136 to 137.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Select a numbered point to read its annotation.

**8\. The frame budget (Scene 14)**

The headset gives you a fixed amount of time to draw both images. At 72 frames per second, one frame has 13.9 milliseconds. If a frame is not ready, the headset shows the old one again. Source: Meta Horizon developer documentation, accessed 28 Oct 2026. The two sections near the end of this page take the budget one piece at a time.

Schematic drawn for this page from the spine and Scenes 4 to 7, 13 and 14 of the brief; the brief did not supply a pipeline diagram.

### Two sensors, side by side

Inertial sensors (IMU)

Cameras

Measures

rotation rate and acceleration

features in the world

Good at

orientation, very fast

position against the map

Weakness

position drifts, because errors are added up twice

needs features, light and a still scene

Fuse both, and predict a little ahead so the image is ready when the head gets there.

Back to Scene 2: covered cameras, the inertial sensors still give orientation, position freezes or drifts. Source: Doerner et al. 2022, §4.2.3 (PDF p. 123 to 124) and §4.3.5 (PDF p. 140).

Run it backwards

## The same algorithm, run backwards

Photogrammetry and Gaussian splatting begin with the same step as a tracker: find features in every photo, match them, and recover where each photo was taken; if that step fails, nothing after it can work. (Scene 8.)

\[Deskripsi visual: Scene 8 beats\]

1Poses unknown2Poses recovered3Surface4One bad photo

> **\[Interaktif — klik "3Surface"\]**
> 
> Beat 3: the dots thicken into a surface. Schematic, not to scale; the dot counts are not a rule.

> **\[Interaktif — klik "2Poses recovered"\]**
> 
> Beat 2: they snap into a neat ring and a sparse cloud of points appears on the box. The poses are recovered. Schematic, not to scale; the dot counts are not a rule.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Beat 1: the phones are grey and scattered. Where each photo was taken is unknown. Schematic, not to scale; the dot counts are not a rule.

\[Grafik/SVG: One phone in the ring is red and its view line points at the floor. The surface in front of it opens a hole.\]

Beat 4: one phone in the ring turns red and points at the floor. The surface under it opens a hole. Schematic, not to scale; the dot counts are not a rule.

2.  Week 9
    
    #### Step 1 · Find where every photo was taken
    
    Structure from motion _\[Glosarium — Structure from motion: Features, matching, poses, and a sparse cloud of points. It finds where every photo was taken.\]_ : features, matching, poses, a sparse cloud of points.
    
    > **\[Interaktif — klik "Structure from motion"\]**
    > 
    > _Teks yang tampil sebelum klik ini (tampilan alternatif):_
    > 
    > Structure from motion: features, matching, poses, a sparse cloud of points.
    
3.  Week 10
    
    #### Step 2 · Build the surface
    
    From those poses: a textured mesh (photogrammetry) or millions of small coloured blobs (3D Gaussian splatting, Gaussian splats _\[Glosarium — Gaussian splat: One of millions of small coloured blobs that make up a 3D Gaussian splatting scene.\]_ ).
    
    > **\[Interaktif — klik "Gaussian splats"\]**
    > 
    > _Teks yang tampil sebelum klik ini (tampilan alternatif):_
    > 
    > From those poses: a textured mesh (photogrammetry) or millions of small coloured blobs (3D Gaussian splatting, Gaussian splats).
    
4.  Week 11
    
    #### Step 3 · Fit it to the headset
    
    Cut it down, clean it, record where it came from.
    

Whatever breaks the tracker will break your scan.

1.  Next week you will turn photos of a real object into 3D. Whichever tool you use, a photogrammetry app or a Gaussian splatting tool, the first step is the same as a tracker’s: find features in every photo, match them, and work out where each photo was taken. That step is called structure from motion.
2.  Only after every photo has a pose can the tool build a surface: a textured mesh, or millions of small coloured blobs called Gaussian splats. Then, in Week 11, you fit it to the headset.
3.  So everything from Act II applies to your phone. If the tool cannot find where a photo was taken, that photo is thrown away, and the part of the object only it saw becomes a hole.

Real-world capture still has artefacts: gaps where the camera never looked, “skins” where colour is guessed. Sources: Kerbl et al. 2023 (Gaussian splatting starts “from sparse points produced during camera calibration”); Jerald 2015, §21.6.3, PDF p. 283 (printed p. 248); Schönberger & Frahm 2016 for structure from motion.

Rules from the tracker

## Six capture rules, each from the tracker

Each capture rule is a direct consequence of what a tracker needs, so you can rebuild the rules yourself when a tool fails in a way no slide predicted. Press a tile to flip it between the bad and the good version. (Scene 9.)

1 · Texture · good

a box with a busy pattern

against a glossy mug

2 · Overlap · good

small steps

against one big jump

3 · Parallax · good

walking round

against turning on the spot

4 · Stillness · good

an empty room

against a person walking past

5 · Light · good

even light

against flash

6 · Loop · good

a closed ring

against an open arc

> **\[Interaktif — klik "6 · LOOP · BAD an open arc against a closed ring"\]**
> 
> 6 · LOOP · GOOD
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> 6 · LOOP · BAD
> 
> against a closed ring

> **\[Interaktif — klik "5 · LIGHT · BAD flash against even light"\]**
> 
> 5 · LIGHT · GOOD
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> 5 · LIGHT · BAD
> 
> against even light

> **\[Interaktif — klik "4 · STILLNESS · BAD a person walking past against an empty room"\]**
> 
> 4 · STILLNESS · GOOD
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> 4 · STILLNESS · BAD
> 
> against an empty room

> **\[Interaktif — klik "3 · PARALLAX · BAD turning on the spot against walking round"\]**
> 
> 3 · PARALLAX · GOOD
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> 3 · PARALLAX · BAD
> 
> against walking round

> **\[Interaktif — klik "2 · OVERLAP · BAD one big jump against small steps"\]**
> 
> 2 · OVERLAP · GOOD
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> 2 · OVERLAP · BAD
> 
> against small steps

> **\[Interaktif — klik "1 · TEXTURE · BAD a glossy mug against a box with a busy pattern"\]**
> 
> 1 · TEXTURE · GOOD
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> 1 · TEXTURE · BAD
> 
> against a box with a busy pattern

### The rules as a table

Rule

Why the tracker needs it

What failure looks like

Fix it in

Texture

features to find (Scene 4)

few features, broken links

CONDITIONS

Overlap

the same features in the next photo (Scene 5)

a broken link after a big step

PATH

Parallax

depth needs two different viewpoints (Scene 10)

turned, not moved

PATH

Stillness

moving things lie (Scene 6)

weak links, ghosts in the scan

SUBJECT

Light

features must look the same, and sharp

blurred photos, shadows baked in

CONDITIONS

Loop

loop closing pulls the map back (Scene 6)

the last photo does not link to the first

PATH, CHECK

1.  Texture, because it needs features. Overlap, because it needs the same features in the next photo. Parallax, because depth needs two different viewpoints; the next scene explains that one. Stillness, because moving things give features that lie. Steady light, because a feature has to look the same twice and must not be blurred. And close the loop, because returning to the start lets the tool pull everything back into shape.
2.  The right-hand column tells you which part of your capture plan fixes each one.

**One course rule that is not about tracking.** No people and no screens with personal data in any photo. Your scan will leave your phone, so it must not carry anyone else with it. (Week 5; UU PDP No. 27/2022, specific personal data.)

Depth needs two places

## Parallax: move the phone, do not only turn it

Depth comes from seeing the same point from two different places; photos taken by turning on the spot share one viewpoint, so they contain no depth and a reconstruction cannot start from them. (Scene 10.)

\[Deskripsi visual: Two ways to take two photos\]

1Move: two places2Turn: one place

> **\[Interaktif — klik "2Turn: one place"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> the box shifts more than the wall: parallax

\[Grafik/SVG: Top-down view. A near box and a far wall. Two cameras stand at the same point, rotated. Their two thumbnails are the same scene slid sideways and stitch into a panorama strip with no depth, labelled no baseline. — label: far wall · near box · no baseline: one place · the same scene, slid sideways: a panorama strip\]

1.  Hold a finger in front of your face and close one eye, then the other. The finger jumps, the far wall barely moves. That shift is parallax _\[Glosarium — Parallax: The shift of near things against far things when you see them from two different places. It is where depth comes from.\]_ , and it is where depth comes from: the same point seen from two different places.

> **\[Interaktif — klik "parallax"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Hold a finger in front of your face and close one eye, then the other. The finger jumps, the far wall barely moves. That shift is parallax, and it is where depth comes from: the same point seen from two different places.

3.  Now imagine standing still and turning your phone in a circle. Every photo is taken from the same place. The photos fit together like a panorama (one flat mapping, a homography _\[Glosarium — Homography: One flat mapping that relates photos taken from the same place. Such photos fit together like a panorama and carry no depth.\]_ ), but there is no shift between near and far, so there is no depth in them at all.

> **\[Interaktif — klik "homography"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Now imagine standing still and turning your phone in a circle. Every photo is taken from the same place. The photos fit together like a panorama (one flat mapping, a homography), but there is no shift between near and far, so there is no depth in them at all.

5.  Reconstruction tools check for exactly this, and refuse to start from such a pair. Tracker’s Eye shows it as **turned, not moved**.
6.  So your plan must make the Capturer walk, not turn: around the object, at a stated distance.

**The fix, in PATH.** “Walk around \_\_\_ at about \_\_\_ cm”, not “stand here and turn”.

Source: Schönberger & Frahm 2016, Structure-from-Motion Revisited: geometric verification estimates a homography as well as epipolar geometry, and pure-rotation pairs are detected and not used for triangulation. Tracker’s Eye uses the same idea: a homography explaining more than 80% of the agreeing matches is flagged.

\[Deskripsi visual: gi, confused\]

\[Grafik/SVG — label: ?\]

Gi

Why can I not just stand here and turn the phone round the object? That gives me lots of photos.

\[Deskripsi visual: ga, thinking\]

Ga

“Every photo is taken from the same place. The photos fit together like a panorama, but there is no shift between near and far, so there is no depth in them at all.” (Scene 10.)

\[Deskripsi visual: gi, thinking\]

Gi

So what does the plan say instead?

\[Deskripsi visual: ga, aha\]

\[Grafik/SVG — label: !\]

Ga

“So your plan must make the Capturer walk, not turn: around the object, at a stated distance.” (Scene 10.)

A program a person runs

## The Capture Plan

A capture plan works only if someone else can follow it literally; four slots (SUBJECT, PATH, CONDITIONS, CHECK) each prevent one kind of failure, and leaving one out produces a failure you can see. (Scene 11.)

Last week’s character card was a program that a language model ran. This week’s capture plan is a program that a person runs. “Take photos around the mug” sounds clear to the person who wrote it, because they know the rest in their head. Someone from another team does not.

**The vague plan.** “Take photos around the mug.” How far? How high? How many? When do I stop? What if it is shiny?

1.  Slot 1
    
    SUBJECT
    
    what is in the photos and what stays out
    
    **Missing:** clutter, people, moving things
    
2.  Slot 2
    
    PATH
    
    where to start, how to move, how far, how high, how often, where to stop
    
    **Missing:** gaps, turning on the spot, an open loop
    
3.  Slot 3
    
    CONDITIONS
    
    light, surface, how to hold the phone
    
    **Missing:** blur, glare, few features
    
4.  Slot 4
    
    CHECK
    
    how the Capturer knows the set is complete
    
    **Missing:** a blurred photo nobody noticed
    

Worked example: the dosing valve beside the nutrient tanks at Hijau Keputih fictional

SUBJECTCapture only the blue dosing valve and 30 cm of pipe on each side. It is about 25 cm wide and 20 cm tall. Keep the tank labels out of every frame. No people and no screens in any frame.

PATHStart at the red tape mark on the floor in front of the valve. Walk in a half circle from the left wall to the right wall at about 60 cm from the valve, with the phone at valve height. Take one photo every small step, about 10 cm. Then walk back along the same half circle with the phone 30 cm higher, tilted down. Stop at the red tape mark, after about 40 photos.

CONDITIONSDo not capture when the pump is running or when sunlight falls on the pipe. If the surface is wet, first wipe it dry. Hold the phone with both hands and wait one second before each photo.

CHECKBefore you stop, check that the last photo shows the same view as the first. If any photo is blurred, take that part again.

\[fictional example\] Hijau Keputih and its dosing valve are invented for teaching (Weeks 6 and 7). Every figure in this example is invented too.

1.  Leave a slot out and you can see the result: a hole, a blur, a stranger in the scan, a loop that never closes.
2.  The worked example is a fictional valve that sits against a wall, so a full circle is impossible. Look at how its PATH still closes the loop, by walking back to the starting mark.

Source: course scaffold, W09-Cards.pdf, Capture Plan Card.

Check before you process

## Checking a set: held, bent, broke

Tracker’s Eye links each photo to the next on your own phone, without uploading anything, and gives the same three verdicts as the Week 7 Break-It ring, so you can repair a capture before you spend time processing it. (Scene 12.)

You will not process a full scan in class. Instead you check whether a tracker could follow your photos, which takes under a minute. Choose 24 to 40 photos in the order you took them; the page runs on your phone, **nothing is uploaded**.

Each **link** shows how many matches agree between two neighbouring photos: **strong**, **weak** or **broken**.

1.  few featuresfix it in CONDITIONS
2.  blurredfix it in CONDITIONS
3.  turned, not movedfix it in PATH
4.  loop openfix it in PATH, CHECK

[Open Tracker’s Eye](https://giga-xr.github.io/course/tools/trackers-eye/index.html)

\[Deskripsi visual: Screenshot of Tracker's Eye on a phone, verdict screen for a set of 25 photos. The verdict reads BROKE, with the note that 4 links are weak. The read-aloud frame names the weakest link as between photo 24 and photo 25, with the cause left blank. A possible cause points to PATH. Below are counts: 25 photos, 20 of 24 strong links, 4 weak links, 0 broken links, 2 turned, not moved, 0 flagged photos, and a closed loop.\]

\[Deskripsi visual: Screenshot of Tracker's Eye on a phone, pair view. The link from photo 25 back to photo 1 shows 121 matches agree, marked strong, with an amber flag reading turned, not moved. Below, photo 1 of a small toy robot on a white tile floor is overlaid with many blue lines for agreeing matches and a few faint red lines for rejected ones.\]

Screenshots from Tracker’s Eye on a phone, for a real set of 25 photos of a small toy on a tile floor. Left: the verdict screen, which reads broke because 4 links are weak. Right: the pair view for the loop link from photo 25 back to photo 1, flagged turned, not moved. The blue lines are the matches that agree; the faint red lines are rejected.

### The verdict

1.  held
    
    nothing flagged
    
2.  bent
    
    one or two weak links, or a flagged photo
    
3.  broke
    
    a broken link, three weak links, mostly turning, or an open loop
    

**Read it aloud.** “Your set held / bent / broke. The weakest link is between photo \_\_\_ and \_\_\_. I think the cause is \_\_\_, because \_\_\_.”

**One honest limit.** It checks the first step only. A set that holds here can still fail in a real tool, and a set that bends may still work. But a set that breaks here will almost certainly fail.

Source: Tracker’s Eye, written for this course (28 Oct 2026), runs locally in the browser: FAST corners, ORB-style descriptors, mutual nearest-neighbour matching, RANSAC on the fundamental matrix and on a homography. A link is strong at 60 or more agreeing matches, weak from 25, broken below 25 or below 30% of the set’s median link.

Rendering

## Turn the camera around

Rendering uses the tracked pose as the view of a virtual camera and the lens as its projection, twice per frame, once for each eye. (Scene 13.)

\[Grafik/SVG: Seen from above, the view frustum from Scene 3 returns inside the headset, split into two frusta from two eye points about 6 centimetres apart. Each frustum draws its own image of the patterned box onto a small left panel and right panel. The arrow labelled rendering: pose to image is lit. — label: about 6 cm · left eye image · right eye image · rendering: pose to image\]

Eye separation of “roughly 6 cm” is the brief’s figure; the brief gives it no source line. unsourced Source for the render loop: Doerner et al. 2022, §7.3, PDF p. 280 to 281 (printed p. 271 to 272).

View

The tracked head pose, offset to each eye (eyes are roughly 6 cm apart).

Projection

The lens: the field of view of each eye’s display.

1.  1Read the newest pose
2.  2Place two virtual cameras
3.  3Draw the scene from each
4.  4Show both

1.  Now turn the camera around. In Act II the tracker went from images to a pose. Rendering goes from the pose to images.
2.  Every frame, the engine reads the newest head pose, places two virtual cameras where your eyes are, a few centimetres apart, and draws the scene twice, once for each eye, through a lens that matches the headset’s display.
3.  Those are the same six numbers and the same lens from Scene 3. In Unity or three.js the camera object is exactly this: a pose and a projection, updated by the tracker every frame.

A fixed amount of time

## The frame budget, and why late is wrong

A standalone headset must finish both eye images within a fixed time every frame (about 14 ms at 72 Hz), and the image must follow the head fast enough, or the place illusion from Week 7 breaks. (Scene 14.)

72 Hz13.9 ms

90 Hz11.1 ms

120 Hz8.3 ms

Time per frame at each refresh rate. Source: the brief’s Scene 14 table (1000 ms divided by the refresh rate); Meta: interactive apps must reach at least 72 FPS (Meta Horizon developer documentation, accessed 28 Oct 2026).

Drawing two images takes time, and the headset gives you a fixed amount of it. At 72 frames per second, one frame has 13.9 milliseconds. At 90, it has 11.1. Meta says interactive apps must reach at least 72.

If a frame is not ready, the headset shows the old one again. You feel it as a stutter, and in Week 7 we called that a break-in-presence.

\[Grafik/SVG: A horizontal timeline of frames as equal amber boxes, each 13.9 milliseconds wide and each holding two small eye images. The third box overflows its slot in red. The next frame repeats the previous image in grey, and a small figure in the headset winces. Below, a head-turn arrow and a delayed image arrow, with the gap labelled motion to photon. — label: frame not ready · old image again · 13.9 ms per frame at 72 Hz · head turns · image follows · motion to photon\]

1.  There is a second clock: how long it takes from moving your head to seeing the image move (motion to photon _\[Glosarium — Motion to photon: The time from head movement to light on the eye.\]_ ). Below about 50 milliseconds is recommended for headsets, and Michael Abrash argued that more than about 20 is too much to feel real.

> **\[Interaktif — klik "motion to photon"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> There is a second clock: how long it takes from moving your head to seeing the image move (motion to photon). Below about 50 milliseconds is recommended for headsets, and Michael Abrash argued that more than about 20 is too much to feel real.

3.  Headsets hide part of this by predicting where your head will be and shifting the last image, the reprojection _\[Glosarium — Reprojection: Week 3: the headset predicts where your head will be and shifts the last image.\]_ from Week 3. They cannot hide a scene that is simply too heavy to draw.

> **\[Interaktif — klik "reprojection"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Headsets hide part of this by predicting where your head will be and shifting the last image, the reprojection from Week 3. They cannot hide a scene that is simply too heavy to draw.

Sources: Doerner et al. 2022, §7.1.1, PDF p. 255 to 257 (printed p. 246 to 248): “A latency below 50 ms is recommended for HMDs”; Abrash (2012), quoted there. Jerald 2015, Ch. 15 Latency, PDF p. 218 to 228; §15.2 thresholds PDF p. 219; §15.4 sources of delay PDF p. 222.

What fills the frame

## What fills the budget

Four things decide whether a scene fits the frame: how many triangles or splats it has, how many separate draw calls it needs, how much texture memory it uses, and how much transparent overdraw it causes; Meta publishes target ranges for the first two. (Scene 15.)

1.  01
    
    Triangles (or splats)
    
    how much geometry
    
2.  02
    
    Draw calls
    
    One separate batch the engine sends; each one changes the graphics state. See draw call _\[Glosarium — Draw call: One separate batch that the engine sends to the graphics chip, each with its own material and settings. Each one changes the graphics state.\]_ .
    
    > **\[Interaktif — klik "draw call"\]**
    > 
    > _Teks yang tampil sebelum klik ini (tampilan alternatif):_
    > 
    > One separate batch the engine sends; each one changes the graphics state. See draw call.
    
3.  03
    
    Texture memory
    
    how many and how large the images on surfaces are
    
4.  04
    
    Overdraw
    
    Pixels drawn more than once; every Gaussian splat is semi-transparent, so splats overdraw _\[Glosarium — Overdraw: Pixels painted more than once. Every Gaussian splat is semi-transparent, so splats overdraw heavily.\]_ heavily.
    
    > **\[Interaktif — klik "overdraw"\]**
    > 
    > _Teks yang tampil sebelum klik ini (tampilan alternatif):_
    > 
    > Pixels drawn more than once; every Gaussian splat is semi-transparent, so splats overdraw heavily.
    

### Meta’s target ranges for a busy scene

Headset

Triangles, busy scene

Draw calls, busy scene

Quest 2

750k to 1M

80 to 200

Quest 3

1.3M to 1.8M

200 to 300

Pico 4 · Pico 4 Ultra

our working assumption: as Quest 2 · as Quest 3 (same chip classes), until we measure in Week 12 working assumption

Source: Meta Horizon developer documentation, Unity performance targets (accessed 28 Oct 2026): draw calls “busy simulation”, triangles “internally-recommended ranges”. The Pico rows are not Meta figures. Chip classes (Pico 4 and Quest 2 on Snapdragon XR2 Gen 1; Pico 4 Ultra and Quest 3 on XR2 Gen 2) are still to be checked against vendor pages. to verify

### Fit a raw scan into the frame

\[Deskripsi visual: Fitting a scan into the frame\]

1Scene as built2Raw scan dropped in3Culling4Levels of detail5Compact data

> **\[Interaktif — klik "2Raw scan dropped in"\]**
> 
> over the budget

\[Grafik/SVG: The frame-budget bar, 13.9 milliseconds, filled by four segments: triangles, draw calls, texture memory and overdraw. Stage: Compact data. The bar fits inside the budget. — label: Frame budget: 13.9 ms at 72 Hz · fits again · Triangles · Draw calls · Texture memory · Overdraw\]

Schematic: segment widths are drawn to show the idea, not measured. unsourced The raw scan makes the triangles segment push the bar past its end; culling, levels of detail and compact data each shorten a segment until it fits again.

1.  Meta publishes target ranges. For a busy scene on Quest 2, about 750 thousand to a million triangles and 80 to 200 draw calls. On Quest 3, about 1.3 to 1.8 million triangles and 200 to 300 draw calls. Until we measure in Week 12, we assume the Pico 4 behaves like the Quest 2 and the Pico 4 Ultra like the Quest 3, because they use the same classes of chip.
2.  The books give three ways to fit: do not draw what cannot be seen (culling), use fewer triangles for things far away (levels of detail), and keep the data compact. The best triangle is the one you never send.

Sources: Hale & Stanney 2014, Ch. 11 §11.5 Making It Real Time, PDF p. 306 to 309 (printed p. 275 to 278); Doerner et al. 2022, §7.3.1, PDF p. 281: “the best scene objects are those that do not need to be drawn at all”.

Decide before you capture

## Your scan against the budget

A raw phone reconstruction can be larger than the whole scene budget of a lab headset, so each team decides today how much of the budget its captured asset may use, and Week 11 makes it fit. (Scene 16.)

\[Deskripsi visual: Scene 16 plate\]

1The raw scan, as it comes off the phone2A stated share, after Week 11

> **\[Interaktif — klik "2A stated share, after Week 11"\]**
> 
> 35%
> 
> 21%
> 
> 14%
> 
> Share for the captured asset: 30%
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> 19%
> 
> 11%
> 
> 8%
> 
> too large

\[Grafik/SVG: The same plate. The captured asset slice has shrunk to a stated share, in blue, and sits inside the plate edge.\]

Environment**15%**

Character**9%**

Interface**6%**

Captured asset**70%**

Share for the captured asset: **70%**

> **\[Interaktif — klik "slider = 40"\]**
> 
> 12%
> 
> 40%
> 
> Share for the captured asset: 40%

> **\[Interaktif — klik "slider = 10"\]**
> 
> 45%
> 
> 27%
> 
> 18%
> 
> 10%
> 
> Share for the captured asset: 10%

Placeholder shares, chosen only to show the idea; your team states its own. placeholder

1.  A raw scan can easily run to **millions** of triangles or splats, with large textures. Check your own file’s numbers in Week 10. unsourced
2.  The whole scene shares one budget: your scan, your environment, your character, your interface.
3.  So before you capture, your team writes one line: our target headset and refresh rate, the time per frame, the scene budget, and the share your captured asset may use, with a reason.
4.  If the raw result is bigger, and it probably will be, Week 11 is where you cut it down. The same line starts your asset provenance log.

**The Render Budget Line, one per team.** “Our target is \_\_\_ at \_\_\_ Hz, so one frame has \_\_\_ ms. The whole scene may use about \_\_\_ triangles and \_\_\_ draw calls. We give our captured \_\_\_ at most \_\_\_ of that, because \_\_\_. If the raw result is bigger, we will \_\_\_ (Week 11).”

The same line starts the first row of README Section 11, Asset provenance log. Source: Final-Project README template, Section 11; Week 11 (Course Outline): retopology and budget fitting for standalone hardware.

The assignment

## Group Assignment 3, and next week

Group Assignment 3 asks for one scene captured from the real world and one generated asset, both running on your target headset within budget and each with an honest provenance record; next week you process the full capture. (Scene 19.)

Real and Generated · Weeks 9 to 11

-   One reconstructed scene or object from **your own** phone capture.
-   One **generated** asset (text or image to 3D).
-   Both in your build, on your target lab headset.
-   For each: counts before and after fitting, the measured frame rate, a screenshot from inside the headset, and a **provenance row** (tool, prompt or capture source, who, licence, what was edited by hand).
-   In your final-project repo (`GA3.md` and README Section 11).

**Due date and weights:** details on Moodle.

**Before Week 10.** Do the full capture with your repaired plan (60 to 150 photos, or a slow video if your tool asks for one). Check it in [Tracker’s Eye](https://giga-xr.github.io/course/tools/trackers-eye/index.html). Bring it.

### Exit ticket

1.  One thing our capture still cannot do is \_\_\_.
2.  One sentence I needed in English today but did not know how to say.

1.  Today you learned what a tracker needs, wrote a plan that another person could follow, and decided how much of the frame your captured object may use.
2.  Group Assignment 3 puts it together: one thing your team captured from the real world and one thing you generated, both running on your lab headset within budget, and for each an honest record of how it was made and what you changed by hand.
3.  In Week 10 we turn your capture into a mesh or a Gaussian splat and look at it in a headset. And write down one thing your capture still cannot do. That honest limit is part of the assignment.

Your call

\[Deskripsi visual: gi, thinking\]

The Capturer on the fictional Hijau Keputih dosing valve \[fictional\] runs the first set of photos through Tracker’s Eye. The flag reads “turned, not moved”: the Capturer stood in one place and rotated the phone. What does the team change?

Stand in the same place and turn the phone more slowly.Take many more photos from the same spot, with more overlap.Switch the flash on so every photo is sharp.Rewrite PATH: walk around the valve at a stated distance, one photo every small step, and finish where you started.

> **\[Interaktif — klik "Rewrite PATH: walk around the valve at a stated distance, one photo every small step, and finish where you started."\]**
> 
> THIS PATH HOLDS
> 
> This fixes the cause. Walking gives two different viewpoints, so near things shift more than far things (parallax). Small steps keep the overlap, and returning to the start closes the loop. In the fictional example the valve sits against a wall, so PATH walks a half circle and then back along the same half circle to the starting mark. (Scenes 9 to 11.) \[fictional example\]

> **\[Interaktif — klik "Switch the flash on so every photo is sharp."\]**
> 
> The flash does nothing for the viewpoint. And the Light rule asks for even light, drawn in Scene 9 as even light against flash. Its failure looks like blurred photos and shadows baked in. \[fictional example\]

> **\[Interaktif — klik "Take many more photos from the same spot, with more overlap."\]**
> 
> More photos do not add a second place to look from. Overlap helps the tracker find the same features in the next photo (Scene 5), but depth needs two different viewpoints, so the set still has no baseline. (Scenes 9 and 10.) \[fictional example\]

> **\[Interaktif — klik "Stand in the same place and turn the phone more slowly."\]**
> 
> WHERE THIS PATH BREAKS
> 
> Slower turning does not move the viewpoint. Every photo is still taken from the same place, so the images fit together like a panorama and carry no depth. Reconstruction tools test for this and refuse such a pair as a starting point. (Scene 10.) \[fictional example\]
> 
> Try another path

\[Deskripsi visual: gi, aha\]

\[Grafik/SVG — label: !\]

Gi

So the headset kept which way I faced because the inertial sensors kept it, and lost where I stood because nothing could hold my position.

\[Deskripsi visual: ga, cheer\]

Ga

“With the cameras covered, the inertial sensors still knew which way you faced, but nothing could hold your position.” (Scene 7.) “Whatever breaks the tracker will break your scan.” (Scene 8.)

\[Deskripsi visual: gi, thinking\]

Gi

And the camera does not stop at tracking?

\[Deskripsi visual: ga, aha\]

\[Grafik/SVG — label: !\]

Ga

“Turned around, the same tracked pose becomes the camera that draws the world, twice per frame, inside a budget.” (Scene 13.)

Finish this sentence for your own capture: “One thing our capture still cannot do is \_\_\_.” Then name the slot of your Capture Plan (SUBJECT, PATH, CONDITIONS or CHECK) that you would change first, and say why.

Nobody marks this. It stays in your browser. Bring it to Week 10 with your capture.

0 words of 30Saved on this device

## Three things to carry forward

1.  01
    
    Whatever breaks the tracker will break your scan. A headset and a phone scan need the same things from the world: features, overlap, two viewpoints, a still scene and steady light.
    
2.  02
    
    Each capture rule is a direct consequence of what a tracker needs, so you can rebuild the rules yourself when a tool fails in a way no slide predicted.
    
3.  03
    
    A raw phone reconstruction can be larger than the whole scene budget of a lab headset, so each team decides today how much of the budget its captured asset may use, and Week 11 makes it fit.
    

Next week

Week 10 turns your capture into a mesh or a Gaussian splat. **Before Week 10, do the full capture with your repaired plan** (60 to 150 photos, or a slow video if your tool asks for one), check it in Tracker’s Eye, and bring it.

Ringkasnya

Headset mengetahui posisi kepala karena kameranya terus menemukan titik fitur yang sama di dunia nyata; sensor inersia hanya andal untuk orientasi. Pemindaian dengan kamera HP pada pekan 10 memakai langkah yang sama secara terbalik: alat rekonstruksi harus menemukan posisi setiap foto lebih dulu. Karena itu, apa pun yang membuat pelacak gagal juga akan membuat hasil pindaian gagal. Enam aturan pemotretan (tekstur, tumpang tindih, paralaks, diam, cahaya, kembali ke titik awal) ditulis dalam rencana pemotretan empat slot (SUBJECT, PATH, CONDITIONS, CHECK) yang bisa dijalankan orang lain apa adanya, lalu diperiksa dengan Tracker’s Eye langsung di HP tanpa mengunggah foto. Pose yang sama dipakai untuk menggambar dunia virtual, dua kali per frame dalam batas sekitar 14 ms pada 72 Hz, sehingga setiap tim menetapkan berapa bagian anggaran render yang boleh dipakai aset hasil pindaian. Tugas Kelompok 3 dimulai pekan ini.

Sources

-   Doerner, Broll, Grimm & Jung (2022). Virtual and Augmented Reality. §4.2.3, §4.3, §4.3.3 to §4.3.5, §7.1.1, §7.3. Page numbers on this page are PDF page numbers, with the printed page where given.
-   Jerald (2016 file; 2015 edition). The VR Book. Ch. 15 Latency; §21.6.3 True 3D Capture.
-   Hale & Stanney (2014). Handbook of Virtual Environments. Ch. 11, §11.5 Making It Real Time.
-   Meta Horizon developer documentation, Unity performance targets, accessed 28 Oct 2026: [developers.meta.com/horizon/documentation/unity/unity-perf](https://developers.meta.com/horizon/documentation/unity/unity-perf/)
-   Kerbl, Kopanas, Leimkühler & Drettakis (2023). 3D Gaussian splatting for real-time radiance field rendering. ACM Transactions on Graphics 42(4): [doi.org/10.1145/3592433](https://doi.org/10.1145/3592433)
-   Schönberger & Frahm (2016). Structure-from-Motion Revisited. CVPR 2016: [doi.org/10.1109/CVPR.2016.445](https://doi.org/10.1109/CVPR.2016.445)
-   Rublee, Rabaud, Konolige & Bradski (2011). ORB: An efficient alternative to SIFT or SURF. ICCV 2011: [doi.org/10.1109/ICCV.2011.6126544](https://doi.org/10.1109/ICCV.2011.6126544)
-   Fischler & Bolles (1981). Random sample consensus. Communications of the ACM 24(6): [doi.org/10.1145/358669.358692](https://doi.org/10.1145/358669.358692)

![](https://giga-xr.github.io/course/_ds/assets/logos/giga-mark.svg)Graphics, Interaction, Games & Analytics · Institut Teknologi Sepuluh Nopember

Extended Reality (EF234711 | EA234505), Week 09 of 16: camera tracking and 3D rendering for immersive environments. Prepared for classroom use. Prose in quotation marks, and every list and table row, is the lecturer’s, taken verbatim from the Week 9 build brief of 28 Oct 2026, with the scene number cited inline. Gi’s lines, and the sentences that join the quoted ones in the three dialogues, are written for this page.

All drawings are original schematics made for this page from the brief’s visual descriptions, not scans or redraws of a book figure. Figures tagged unsourced, placeholder, illustrative, working assumption or to verify are not sourced in the brief. Hijau Keputih and its dosing valve are fictional teaching examples from Weeks 6 and 7. This page shows no student data.
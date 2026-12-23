# Workbench change log

## Flat-part project library — November 17, 2026

- Save editable versions of flat-part projects in the current browser, browse
  outline thumbnails, and find snapshots by name, tag or print status.
- Record dated print attempts and notes for each saved version. Reopen a
  snapshot in the workbench or download its editable recipe.
- Preserve print metadata and history in the browser library when downloading
  the portable recipe. See [the Project library workflow](workflows.md#save-snapshots-and-record-prints).

## Image inspection and bounded photo search — November 17, 2026

- Inspect a source image's histogram, tones and edges, compare aligned images,
  and send the original into Flat part or Relief. See [Image inspection](image-inspection.md).
- Bound exact photo matching's score matrix to 2 MiB with default settings.
  Cancelling regrouping preserves the previous groups. See [bounded photo search](bounded-photo-search.md).

## Shape designer and Creative tools — November 17, 2026

- Build connected flat parts from common shapes and through cutouts. Save the
  editable composition, export STEP/STL/DXF, or transfer the outline for print
  planning. See [Shape designer](shape-designer.md).
- Explore directions, refine a concept or plan the making with an installed
  local Ollama chat model. Download the submitted brief and generated notes.
  See [Creative tools](creative-tools.md).

## Studio export recovery and keyboard controls — November 17, 2026

- Clearing temporary exports now invalidates retained Relief results as well as
  the Flat part model. Relief keeps its picture and settings, disables deleted
  downloads and Blender actions, and asks for an explicit rebuild. Late responses
  from before cleanup cannot restore deleted exports; failed cleanup keeps valid
  results available.
- The command search's hidden accessible label is positioned within its control
  on narrow phones. Its complete accessible name remains available, and the
  existing strict screen-overflow check remains in place.
- Science endpoint exploration keeps a stable slider range after a larger shift
  is entered, restored or imported. Keyboard users can move in both directions
  without the upper bound shrinking. The Science and Knowledge import buttons
  remain keyboard accessible without an extra invisible file-input tab stop.

## Precision Studio source integration — November 17, 2026

- A shared command launcher and responsive workspace navigation retain edits while
  switching among Flat part, Relief, Photo library, Knowledge and Science lab.
  Source, CAD and bed inspection controls change the view without changing exports.
- Quick edit adds linked target dimensions, presets and bounded undo/redo. Optional
  outline-based background removal and user-marked common-object references help
  prepare the photograph and establish explicit scale.
- Prepare for slicing records layer height, walls, infill, supports and adhesion.
  Five slicer handoff targets now include OrcaSlicer and Cura; process plans remain
  notes for manual review in the receiving slicer, without native presets or G-code.
- Knowledge adds searchable guides, local notes and validated backups. Science lab
  adds editable scale, layer and measured-fit scenarios with explicit assumptions.
  A read-only local API supplies curated project guides and matching downloads.
- Task-oriented guides and the documentation index accompany the interface.
  Application [PR #161](https://github.com/bartytime4life/Pictures-to-3D-CAD-Models/pull/161)
  and documentation [PR #163](https://github.com/bartytime4life/Pictures-to-3D-CAD-Models/pull/163)
  are merged into main. Source integration does not establish a released package,
  native slicer import, deployment or physical printing.

## Interface, navigation and API bug sweep — November 16, 2026

A review of every studio in the browser and of the frontend and API code
([validation](validation.md#interface-navigation-and-api-bug-sweep--november-16-2026)).

- **Tabs:** each studio now has its own page title (it always read "Photo to
  profile workbench"). Each keeps its own scroll position, so a studio opened for
  the first time starts at its top instead of where the last one was scrolled.
- **Phones:** screen-reader-only text, such as the hidden end of **Search commands
  and help**, no longer reaches past the screen edge at 320 px.
- **Workbench:**
  - A library photo over 32 MiB no longer leaves every control disabled behind
    "Loading sample…".
  - A refused file in the photo dialog shows its error inside the dialog.
  - The drop overlay no longer flickers during a drag, and the photo no longer
    blinks on each keystroke.
- **Design & print:**
  - A typed `0` or a leading zero stays visible.
  - Each group shows its own error beside the field at fault, marked as invalid.
    A nozzle under 0.2 mm is no longer flagged as a layer-height error, since
    choosing it lowers the layer height to match.
  - The panel no longer fails when the printer catalogue is missing.
- **3D preview:** after a failed render or lost graphics context, a new build
  shows its model again.
- **Relief studio:**
  - An invalid setting no longer locks every control on "Loading the sample…".
  - File names over 100 characters no longer fail the build.
  - Calibration uses the thicknesses of the wedge you printed and reports skipped
    steps by their real number.
  - Elevation-map spheres are checked before upload.
- **Photo library:**
  - Counts read "1 photo", "1 picture" and "1 copy or look-alike".
  - A selected photo's details scroll into view and take focus.
  - A crunch shorter than one poll is no longer missed.
  - Out-of-order status replies are ignored.
  - A failed first load is retried.
- **API:**
  - The photo library refuses requests made under unrecognised dotted host names,
    so a web page that re-points its own DNS name at this computer cannot read
    your photos. List other names in `PICAD_ALLOWED_HOSTS`.
  - Library IDs and offsets beyond SQLite's 64-bit range get a 422, not a 500.
  - 3MF names drop characters XML cannot hold.
  - A picture search with a very long file extension no longer fails.
  - Calibration refuses negative thicknesses, equal thicknesses and flat
    readings. Flat readings used to return a half-value of about 10¹⁶ mm with
    r² = 1.

## Documentation and mathematics audit — November 16, 2026

- Every guide and record was checked against the code and saved data, formula by
  formula ([validation](validation.md#documentation-and-mathematics-audit--november-16-2026)).
  No method formula was wrong; stale, imprecise and unreproducible statements were
  corrected:
  - API, security and export docs now include QIDI Studio as the third slicer. The
    PDF's centre marks are on circles of a fitted outline only.
  - The photo library: a JPEG is decoded at reduced scale from 7.6 megapixels, not 8.
    The model table gives the real graphics-card and processor order. _Detail_
    without a subject uses half the frame. The edge-blur table is re-measured with
    stated seeds. With all fourteen parts ViT-B/16 merges two pairs of look-alike
    parts, and it is about twice as fast as ViT-L/16, not three times.
  - The relief guide: the hemisphere sample's volume is 0.22 % below ideal, not
    within 0.2 %. The lamp's mesh-volume difference grows with size. The frame
    adds points beyond the 250,000-point cap. Lithophane targets are relative to
    the 99.5th-percentile white under auto exposure.
  - Reference-sheet tracing: the shadow fit's start radii (3 σ and 2 σ from the
    traced footprint), the profile window behind the wall-bias table, and the
    extra conditions on the lens and focal-length estimates.
  - Research records: the affine audit's source binding, a misattributed seed
    error, fit times, swapped level letters between guides, and stale "not yet
    run" notes in five recovery records.
  - Reference library: the unit-detective calculator ranks by relative error (the
    formula shown said log ratio), overflow checks cover only `uncertainty` and
    `wind`, and `meshcheck` does not test the volume's sign.
- The relief studio reduces a large photo in linear light, so fine detail in a
  lithophane keeps its brightness (a one-pixel checkerboard kept 50 % of the light,
  where resampling saved values left 21 %). Depth maps are resampled as before.
- An elevation map's suggested largest exaggeration is rounded down, so the value it
  names is accepted. A map whose printed relief is under 0.1 mm is now told to raise
  the exaggeration instead of being refused as not fitting the sphere.

## One message in the empty CAD preview — November 16, 2026

- After a photo of your own was traced and before a model was built, the CAD preview
  drew two messages on top of each other: the page's "Your solid starts here." and the
  3D viewer's own placeholder. The viewer's placeholder is now off on the flat-part
  page, so only the page's message shows; the viewer still says when a solid is being
  built. A browser test checks one heading and no overlapping text at desktop and
  phone widths.

## A photo library that crunches whole folders, with optional DINOv3 features — November 16, 2026

- A third studio, **Library**, indexes folders of photos on this computer or photos
  sent through the browser. Reader processes decode each picture with the workbench's
  own decoders, write a 512-pixel preview and measure edge blur; the catalogue is a
  SQLite file under `.local/library`. Originals are only read. Views sort and filter
  by name, date, sharpness, detail and size; the grid draws only the rows on screen.
- Edge blur is the Gaussian width of the strongest edges in the photo's own pixels,
  solved from each edge's rise and step height, along the colour direction of most
  contrast. On renders with 0.5 to 4 px of blur it read 0.65 to 4.12 px (re-measured
  with stated seeds; the 0.8 to 4.1 first quoted did not reproduce).
- With the optional DINOv3 model (`make vision-model WEIGHTS=folder`; weights from Meta
  under its licence, never downloaded here) each photo gets a subject region, found by
  fitting the background as a plane in feature space, and a subject vector. The library
  then groups shots of one subject, marks the most detailed shot of each group, flags
  re-saved and resized look-alikes, and finds the photos most like any picture.
- On rendered parts held out from tuning, ViT-B/16 returned the same part first for all
  56 shots (0.857 with the whole-picture vector), grouped all seven parts correctly
  and found all 42 planted copies. With fourteen parts together, group precision was
  0.76: the L- and T-brackets shared a group, and so did the oval and ring gaskets. The best shot was the truly most
  detailed in 3 of 7 held-out groups and 9 of 13 with all fourteen parts. These are
  drawings, not photographs.
- A crunch read 12-megapixel JPEGs at about 100 a second and described them at about
  175 a second on a 16-core computer with an RTX 5080.
- **Open in Flat part** and **Open in Relief** hand the chosen original to that studio.
  Catalogue exports are CSV and JSON. The header gained a fourth tab and tighter
  spacing between 1251 and 1450 px so the project name stays whole.
- See the [guide](photo-library.md) and the [validation record](validation/photo-library.md),
  which also lists the methods tried and rejected.

## Constrained shadow solver — November 16, 2026

- The nonnegative shadow fit now lets discarded kernel nodes return when they
  improve its constrained objective. It checks scaled optimality conditions and
  retains the existing profile-line method when the numerical solve fails.
- Added an exact counterexample, exhaustive small-problem checks and a paired
  six-scene replay. The [validation record](validation/shadow-kkt.md) retains a
  shadow-free prior-selection trade-off and explains the true-edge test change.
  This is a numerical repair, not a new physical accuracy claim.

## Sheet scale under perspective and visible calibration evidence — November 16, 2026

- Reference-sheet tracing now resolves physical axes from camera geometry before
  assigning millimetres. Perspective can reverse apparent edge lengths; the old
  assignment distorted a rendered 120 × 70 mm plate to about 176.50 × 49.87 mm
  in the controlled historical-function replay. The corrected synthetic result
  is 119.97 × 70.01 mm. These are fixture results,
  not measured real-camera accuracy.
- A corner-perturbation screen with outward-rounded interval arithmetic limits
  noise-sensitive inferred assignments. Ambiguity, conflicting focal evidence
  and unsupported near-square views give retake guidance; detected-sheet
  calibration failures cannot silently fall back to ordinary tracing.
- Corrected-axis and conditional-orientation notes now stay visible in the main
  notice. A sheet-size mismatch retains first priority. See the
  [mathematics and validation](validation/sheet-axis-orientation.md).
- Added the [figure/base case study](validation/figure-base-refinement.md), with
  selected hash-bound results from the separate mesh workflow: better Omega Red
  image agreement, retained Wolverine geometry, reinforced socket regions and
  continuously clear insertion paths. Physical fit and strength remain untested.

## A coloured part in an HEIC or WebP measured from its full-resolution brightness — November 15, 2026

- HEIC photos, iPhones' default, store colour at half resolution as JPEGs do, and a
  coloured part's edges are now rebuilt from their full-resolution brightness too. An
  HEIC's brightness formula depends on its colour matrix, which the tracer now reads
  from the file. On rendered photos saved as HEIC, a green part on a grey card went from
  68-92 to 20-27 micrometres summed, an orange one from 29-43 to 16-23 and a blue one
  from 14-20 to 13-15; every photo improved. With JPEG's formula, a BT.709 HEIC read
  35-45 instead of 21-24 micrometres. Lossy WebP photos, whose colour is always at
  half resolution, are corrected too: on test plates a green part's sides went from
  0.040 to 0.003 px off. AVIF photos are not corrected
  ([reference-sheet tracing](reference-sheet.md), §3 and Limits).

## A coloured part measured from a JPEG's full-resolution brightness — November 15, 2026

- JPEG photos usually store colour at half the resolution of brightness, which moves
  a coloured part's edges into it. On exactly blurred test plates a green part on a
  grey card read 0.044-0.066 px in, and an orange one up to 0.018 px; a grey part, at
  most 0.003 px. The tracer now rebuilds a coloured part's edges from the photo's
  full-resolution brightness, with the paper's light from the fitted shadow, and says
  so. On rendered photos a green part on a grey card went from 88-146 to 20-62
  micrometres summed, and a blue one from 27-36 to 14-31. Orange and red parts improved
  by up to 13 micrometres; two tilted orange photos read 1-2 micrometres worse.
  Beside a shadow under a blur wider than 0.5 mm the edges are not rebuilt, and the
  trace says that too. HEIC, WebP and AVIF photos are not corrected.
- The tests' noise-free photos, saved as quality-100 JPEG, are not lossless: without
  noise, JPEG's colour rounding moved their edges by up to 0.014 px. The renderer can
  now save PNG (`quality=None`), render a part in colour (`colours`) and set the
  JPEG's colour subsampling ([reference-sheet tracing](reference-sheet.md), §3 and
  Limits).

## QIDI Studio joins the slicer handoffs — November 15, 2026

- **QIDI Studio 2.07.02.73** is the third slicer in **Prepare in your slicer**, next to Bambu
  Studio and PrusaSlicer. It gets the same handoff ZIP (`qidi-handoff.zip`, downloaded as
  `<name>.qidi-studio.zip`) and, with the local launcher enabled, **Open in QIDI Studio**.
  `PICAD_QIDI_STUDIO` names its executable or AppImage.
- On Linux, an executable AppImage of any of the three slicers kept in `~/Applications` is now
  found without a setting. Downloads and the desktop are deliberately not searched.
- Program locations moved from an if/else into each program's own record, and the
  "Choose …" message names every supported slicer.
- When QIDI Studio is installed, new tests run the real program (`--info`). They confirm that it
  imports the handoff's single and split models, the STL fallback, each split piece and a
  relief as manifold objects at their built sizes and volumes, with every facet.

## Narrowest phones no longer scroll sideways — November 15, 2026

- At 320 px the Photo/Trace/Scale/Export step bar ran 18 px past the screen, and the
  **Adjust outline** button ran 6 px past its panel. At 400 px and below, each step's label
  now sits under its icon and panel toolbars wrap their actions onto a second line. The
  phone-layout browser scenario checks at 320 and 360 px that no element extends past the
  screen edge. Against the previous stylesheet it fails on the step bar and the toolbar.

## One header for both studios, a sample gallery and automatic relief updates — November 15, 2026

- The flat-part workbench and the relief studio share one header (`frontend/src/AppHeader.tsx`).
  Its tabs (**Flat part**, **Relief & Lithophane**, **OpenSCAD**) mark the current studio, so
  the relief studio no longer has only a back link. Below 1100 px every header icon keeps a
  short label under it (**Guide**, **Save**, **Relief**) instead of becoming a bare icon; on
  phones the tabs get a row of their own.
- The project name is no longer cut off ("Mounti…"). Below 1700 px the tabs use short labels,
  and the spacing tightens just above the 1250 px step. A browser test checks both studios at
  eight widths from 1920 to 375 px for header overflow, a clipped name and unlabelled icons.
- The relief studio's five "Try the…" buttons became a gallery of captioned sample cards that
  show the picture each sample uses. The TIFF elevation sample, which browsers cannot show,
  has a globe icon.
- Relief settings apply on their own about 0.7 s after typing stops; **Update model** remains
  for retries. The model it replaces is deleted from the server's temporary storage, so a
  session of tweaks does not fill the 20-model limit. A setting the server rejects is reported
  once and not retried in a loop, and a build that meets another build in progress waits out
  the server's `Retry-After` instead of failing.

## How JPEG's colour moves a coloured part's edges — November 14, 2026

- JPEG and HEIC photos usually store colour at half the resolution of brightness. On
  exactly blurred test plates with noise, that moved a grey part's edges by at most
  0.003 px, but a coloured part's by much more: up to 0.018 px for an orange part and
  0.044-0.066 px for a green part on a grey card, into the part. With colour at full
  resolution every plate read within 0.004 px. The capture guide now suggests keeping
  colour at full resolution for coloured parts. The tests' noise-free photos, saved as
  quality-100 JPEG, are not lossless: without noise, JPEG's colour rounding moved their
  edges by up to 0.014 px. Two corrections were tried and are recorded, neither
  adopted ([reference-sheet tracing](reference-sheet.md), §3 and Limits).

## The photo's blur followed across a tilted sheet — November 14, 2026

- On a tilted photo the sheet is nearer the camera on one side, and the blur measured
  on the sheet is wider there and differs by direction: on rendered photos the part's
  one measured width was 4-9 % off for some edges. The blur is now taken back to the
  photo's own pixels and carried to each edge through the sheet's perspective, so each
  edge, hole and slot end is placed and corrected with the blur it actually has. Each
  ring's measured width now reads within 1.6 % of the blur carried to it. On lossless
  tilted photos most results read closer: a 2 px blur at 22 degrees 10.6 -> 7.7
  micrometres summed. On JPEG photos under a blur that differs by direction they read
  worse, by up to 9 micrometres on the documented tables, because JPEG's own edge
  shift had been partly offset ([reference-sheet tracing](reference-sheet.md), §3 and
  Limits).

## Optional AI depth for reliefs — November 14, 2026

- **Picture type: Photo → AI depth** in the relief studio estimates relative depth
  from an ordinary photo with Depth Anything V2 Small (Apache-2.0, ONNX, pinned
  revision and SHA-256) and builds a flat relief from it (#143). It runs on the CPU
  through ONNX Runtime, with no account or upload. Setup does not download the model;
  `make depth-model` does, and checks its hash. On the moon sample's sunlit disc AI
  depth ranks the true heights at Spearman ρ = 0.94 with 8.7 % aligned RMS error,
  where photo brightness scores −0.16 and 21.8 % (`make depth-benchmark`;
  [relief guide](relief.md#measured-on-the-moon-sample)). The estimate is relative
  depth only: size still comes from the width and thickness settings.

## The blurred edge's tail measured, not assumed — November 14, 2026

- Before placing an edge, the tracer removes the blurred step's own tail from each
  profile. It took that tail as a Gaussian blur's. A defocus disk's or a motion
  streak's tail ends sooner, and the excess read as light rising towards the edge:
  out-of-focus and motion-blurred photos read their edges outward. The tail is now
  measured from the photo's own edges, on the part's side, where no shadow falls. On
  the rendered plates under two motion streaks and two defocus disks, the summed error
  fell from 26-52 to 9-32 micrometres. On lossless photos every feature read closer.
  On quality-90 JPEG photos the edges now read about 1-2 micrometres into the part:
  the Gaussian tail had been offsetting part of JPEG's own pull
  ([reference-sheet tracing](reference-sheet.md), §3 and Limits).

## Relief studio: elevation maps at true scale — November 14, 2026

- The relief studio builds terrain from measured heights: single-band TIFF or PNG in
  kilometres, metres or NASA's half-metres. A height becomes millimetres at the
  model's own scale (model width over ground width, or sphere radius over the body's
  radius) times a chosen exaggeration, and Thickest follows from the data. A 1 km hill
  on a 10 km map printed 100 mm wide stands 10 mm tall at 1x. A generated moon
  elevation map is the sample; NASA's CGI Moon Kit formats are documented
  ([relief studio](relief.md#elevation-maps-real-terrain-at-true-scale)).

## Relief and lithophane studio — November 14, 2026

- A second tool at `/#relief` turns a picture into a raised relief or a backlit
  lithophane (#128). It uses sRGB and CIE L* tone mapping, Beer-Lambert thickness with
  a printable calibration wedge and a least-squares filament fit, and a watertight
  height field checked by its Euler characteristic and two volume calculations.
  Exports are STL, 3MF, a 16-bit height map and a Blender scene that rebuilds the
  same solid.
- An empty 3D panel shows only the studio's own message (#130). A moon depth-map
  sample builds a true hemisphere: median heights within 0.1 mm at the five rings
  measured, tested to 0.6 mm (#132).
- Shape: Sphere wraps a 2:1 world map around a hollow ball with a flat base ring: a
  moon lamp or a relief globe (#135). A Cycles render of a uniform lamp matches
  Beer-Lambert through the shell within 0.6% ([relief studio](relief.md)).

## Narrow openings placed by a two-edge model — November 14, 2026

- Across a narrow opening an edge's blurred profile is a bump, not a step, and its
  single crossing was biased both ways: into the material where the opening is under
  about 3 blur widths, into the opening where it is a little wider. A thick part's
  edges across such an opening are now placed by fitting both edges and three levels.
  A thin hole in a flat part is not: its tips are a two-dimensional problem the model
  does not describe, and correcting its middle alone left its area 1.8 mm2 small
  ([reference-sheet tracing](reference-sheet.md), Limits).

## Unresolved corners kept as traced between fitted edges — November 14, 2026

- A corner whose blur model cannot be resolved, on a thick part under a blur that
  differs by direction, no longer takes its whole boundary with it: the boundary's
  edges and other corners stay fitted, and only that corner is kept as traced, with
  no radius claimed. On the 22-degree 4 mm plate under a 1 x 3 px blur the outline
  read 0.051-0.088 mm off as a traced outline, and now 0.008-0.031 mm; every feature
  on its seven seeds is inside the test limits ([reference-sheet tracing](reference-sheet.md), Limits).

## The narrow-opening reading kept to thick parts — November 14, 2026

- The narrow-opening reading added for thick parts' holes reached flat parts too. On
  a thin cap hole it uncovered an error that the old reading had hidden: the hole is
  traced too wide, and its area went from right, by cancellation, to 4.1 mm2 large.
  The reading is now used only on a part traced with a thickness, and a thin hole's
  width is recorded as an open problem ([reference-sheet tracing](reference-sheet.md),
  Limits).

## Edges read short of a narrow opening's far edge — November 14, 2026

- Across a narrow opening, an edge's profile read its paper level from samples that
  reached the opening's far edge, whose darker step moved the edge into the
  opening. A thick part's hole, seen as the overlap of its bottom and enlarged top
  outlines, can be under 5 blur widths across: on the 22-degree 4 mm plate under a
  1 x 3 px blur the 6 mm holes read 0.053-0.074 mm small. The paper is now read
  short of the far edge, and they read 0.005-0.018 mm off, inside the test limits
  ([reference-sheet tracing](reference-sheet.md), Limits).

## A thick part's holes fitted clear of their corners — November 14, 2026

- A thick part's hole is seen as the overlap of its bottom outline and its enlarged
  top outline, cornered where they cross, and the blur rounds those corners. On the
  22-degree 4 mm plate under a 1 x 3 px blur that put one 6 mm hole just outside the
  circle test, so it was kept as a traced outline and the photo could not be
  scored. Its circle is now fitted clear of the corners, and all seven seeds score;
  their small holes and outline still read outside the test limits
  ([reference-sheet tracing](reference-sheet.md), Limits).

## Thick parts take the shadow-free blur — November 14, 2026

- A thick part's wall model now takes the fitted shadow's light out of its profiles.
  On a hole floor the shadow is darkest beside the wall, and the flat paper level the
  model assumed read it as wall, moving the far side of each hole outward. On a
  frontal photo that set the camera height found from the holes 3.3 % low under the
  shadow-free blur. With the light taken out it reads 0.5 % low, as without a
  shadow, so thick parts now take the shadow-free blur like other parts
  ([reference-sheet tracing](reference-sheet.md), §5 and Limits).

## Thick parts' wall edges taken out of the corrected outline — November 14, 2026

- A part traced with a thickness no longer fails where its outline switches between
  the top and bottom edges. There the photo shows the wall's vertical edge, which the
  thickness correction turned into an out-and-back run along the ray from the nadir.
  Under a 1 x 3 px blur that run crossed itself, and five of six noise seeds of the
  22-degree 4 mm plate failed to trace. Those points are now dropped, and all seven
  seeds trace ([reference-sheet tracing](reference-sheet.md), Limits).

## Veiling glare taken out — November 14, 2026

- Veiling glare, which #125 measured and reported, is now fitted to the part's own
  light and taken out before the edges are placed: a plane plus the glare of one
  Poisson kernel, whose transform is exact, and the model's exact inverse. With 10 %
  of the light scattered, the summed error over seven seeds under a 3 px blur falls
  from 90 to 42 µm (33 µm without glare). Glare-free photos are left unchanged
  ([reference-sheet tracing](reference-sheet.md), §3).

## Real cameras' optical effects measured — November 14, 2026

- The test renderer can add veiling glare, lateral chromatic aberration and a
  phone's sharpening, each off by default. Sharpening matters most: a mild unsharp
  mask on the saved values read the outline 0.026–0.045 mm small, because in linear
  light it moves a straight edge's half level towards the dark side (0.065 px under a
  1.6 px blur); one photo cannot show it, so the capture guide asks for sharpening
  off. Glare moves edges into the part too (0.005–0.023 mm at 10 %), and the fitted
  shadow took it for a shadow against every edge; the part brightening beside the paper
  tells it apart, and the trace now reports glare. Chromatic aberration is taken up by
  the sheet (at most 0.005 mm) ([reference-sheet tracing](reference-sheet.md), §3).

## The second edge pass starts near each edge — November 13, 2026

- The second edge pass is anchored where it starts, and it started from the
  classified mask, a third of σ into the dark side: exactly blurred plates read
  their sides up to 0.049 px into the part. A provisional search now places each
  point near its edge and the final one starts there, wherever its profile sees that
  edge alone; the plates read within 0.0023 px. The shadow model takes its footprint
  exactly from those rings and fits the paper from 2 σ of them: on exact scenes under
  a 4 px blur its worst errors beside a shadow fell from 0.037–0.113 to
  0.024–0.040 px. Summed over the documented tables the errors fall from 1851 to
  1269 µm. Contact shadows read worse (seeds 107 → 188 µm), as do the motion-streak
  and defocus plates (16–28 %): the start bias had offset both. The trace now says
  when a shadow lies against every edge, and three regression limits were re-set
  ([reference-sheet tracing](reference-sheet.md), §3).

## Snapping's dominant axis — November 13, 2026

- Snapping made lines within 0.6° of a dominant axis exact, and turned the drawing
  to it. That axis was the 4θ mean of every line, which is undefined where their
  directions cancel: an equilateral triangle's or a regular hexagon's sides, or a
  rectangle beside one long oblique edge, whose sides then did not snap. On a
  rendered triangle under a 1 px blur one side was turned 0.60°, and its corners
  read as an arc and a sharp corner bounded at R6.8 mm. The axis is now the direction
  that gathers the most straight edge within 0.6°, and a line snaps only with
  another in its family ([reference-sheet tracing](reference-sheet.md), §7).

## Same-image diagnostic executed — November 14, 2026 UTC

- Record the 144-input freeze, preserved first control failures and separately
  admitted repair: 1,417 selected tests and 33 subtests pass.
- Document 168 actual compatible alternatives, a conditional two-witness
  numerical-model bound, and the unchanged 11/12 full recovery failure.
- Refresh current guides and navigation; preserve dated draft inventories,
  first attempts, scientific source, generated library outputs and release records.
- Add the [complete result](validation/finite-acquisition-codecell-result.md)
  and [documentation review](validation/documentation-codecell-result.md).
  No main runtime, UI or physical-qualification change.

## Unrun same-image diagnostic documented — November 14, 2026 UTC

- Describe the [local code-cell draft](finite-acquisition-codecell-probe.md), its
  proposed API, fixed baseline, resource limits and actual-witness requirements.
- Distinguish six untracked source/test drafts from the executed 131-input
  restoration study. No new witness, passing scientific test or recovery result
  is claimed; the original full study remains 11/12, exit 1.
- Refresh navigation and the [current documentation review](validation/documentation-codecell-draft.md).
  Preserve historical validation, frozen research and generated library outputs.

## Executed live restoration documented — November 14, 2026 UTC

- Replace current unrun-draft labels with the independently frozen 131-input
  research source, first controls and fresh original 24-case study.
- Preserve the failed v1 fixture, admit the equivalent replacement separately,
  and record 1,169 passing selected tests plus 33 subtests. Full recovery
  remains 11/12, exit 1: exact image agreement still misses the fraction target.
- Publish [first report, terminal chain and saved-only audits](validation/finite-acquisition-restoration-result.md),
  including both prior mathematical-auditor schema failures. Explain why
  code-equivalent parameter witnesses do not bound uncertainty or prove the
  target impossible. [Method](finite-acquisition-restoration-result.md).
- Refresh all current guide entry points. Historical records, frozen source,
  main runtime, generated library outputs and physical status retain their scope.

## Unrun restoration candidate documented — November 14, 2026 UTC

- Add a [draft-method guide](finite-acquisition-restoration.md) for the locally
  authored live controller, exact-arithmetic limits, shared budget proposal
  and required first-execution gates.
- Distinguish ten untracked drafts and the prospective 126-path inventory from
  the completed 116-input single-context probe. No new recovery score, tested
  controller, main API, UI or release is claimed.
- Refresh current navigation, source status and research guidance. Clarify the
  limited scope of the 19 library documentation tests. Historical evidence,
  source, generated reader/PDF and release records are preserved.

## Observed-defect correction documented — November 14, 2026

- Record research `d986f1f`, its 116-input freeze, 220 passing selected controls
  and first actual paired training improvement: cost 0.302031169350812 to 0.0
  on 135 supplied synthetic PNG samples, with only source 62 changing code.
- Explain the equality-only minimum-norm proposal, global storage guard,
  one nearest tuple, all-row gates and whole-work prepayment. Keep the prior
  negative pair, prospective 218-count addition mistake and failed full
  recovery unchanged. [Method](finite-acquisition-defect-corrector.md) ·
  [first result](validation/finite-acquisition-defect-corrector.md).
- Refresh current guidance from main after PR #121 merged. No main runtime or
  library release change. [Documentation review](validation/documentation-defect-corrector.md).

## Actual PNG pair rejected on higher cost — November 13, 2026

- Record the separate 112-input research freeze at `98fb1ae`: 162 selected
  controls pass; the first actual paired probe reproduces the baseline
  exactly but increases training cost 0.302031169350812 to
  0.40923713513984694. Candidate rejected, `complete_no_improvement`, exit 1.
- Preserve target cell 62 reaching code 92 and collateral cell 33 changing
  106 to 105. Link the 841-check saved mathematical audit, complete first
  paired JSON, source/artifact bindings and work accounting.
  [Method](finite-acquisition-inward-literal.md) ·
  [Results](validation/finite-acquisition-inward-literal.md).
- Refresh current guides after documentation PR #120 merged. The original
  failed 11/12 full recovery, earlier 0/128 census and 128/128 local result
  remain unchanged. No fitter, user control or runtime behavior changes.
  [Documentation review](validation/documentation-inward-literal.md).

## Exact inward-point representation step documented — November 13, 2026

- Record the separate 108-input research freeze at `66df525`: 103 focused
  controls pass; one exact inward construction yields 128/128 new physical
  corners passing all five original gates, with zero arithmetic unknowns.
- Link the independent saved-data audit's 8,030 passing checks and retain the
  original 11/12 failed recovery protocol and earlier 0/128 corner census.
  No actual PNG cost comparison or recovery improvement is demonstrated.
  [Method and limits](finite-acquisition-inward-margin.md) ·
  [Results and evidence](validation/finite-acquisition-inward-margin.md).
- Refresh source and review navigation after PRs #117, #118 and #119 merged,
  preserving the renderer/channel-noise regressions and contact-shadow guidance.
  [Documentation review](validation/documentation-inward-margin.md).

## Contact shadows beside an edge — November 13, 2026

- Documents why a shadow deepest at the part's edge moves edges outward under a
  wide blur. The paper beyond the fit's start cannot show the shadow within about
  1.5–2.5 blur widths of the edge, and the edge profile's shape tells it apart only
  with the blur's width known to well under 1 %. The capture guide now says to
  focus sharply and to light from well above
  ([reference-sheet tracing](reference-sheet.md), §3).

## Completed active-face study and rounding diagnosis documented — November 13, 2026

- Preserve the first expectation failure and record the separately frozen
  corrected selected result: 821 tests and 33 subtests pass at `c1a9330`.
- Record the complete original 24-case recovery study: 11/12 matched passes,
  exit 1, with the middle-PNG miss, exception and adverse pass retained.
- Explain the independently verified rational optimum and the saved-only
  physical census at `b649ea3`: 49 controls pass; all 128 adjacent candidates
  fail source-membership gates, with no arithmetic unknowns. Inward-point work
  remains prospective. [Results and evidence](validation/finite-acquisition-physical-rounding.md).
- Refresh active guidance and source/CI status after PR #116 merged; complete
  the beginner startup path and clarify report-output behavior. Preserve all
  runtime and dated evidence. [Documentation review](validation/documentation-physical-rounding.md).

## Independent colour noise in the test renderer — November 13, 2026

- The test renderer drew one noise image for all three colour channels, which kept
  them in exact proportion; JPEG's colour conversion then rounded their small
  differences alike at every edge and shifted rendered edges 0.02–0.03 px towards
  the paper under a 3.9 px blur. Each channel now has its own noise, a one-level
  dither and rounding. That had partly hidden the tracer's own start bias: summed
  over the documented tables the errors rise from 1480 to 1851 µm, mostly on
  noise-free wide blurs, while shadowed photos improve (the 47 % shadow 25 → 15 µm).
  Three regression limits were re-set between their new and planted-fault figures
  ([reference-sheet tracing](reference-sheet.md), §3).

## Exact active-face first controls documented — November 13, 2026

- Record the additive local implementation at `1dade8a`: 820 passes, one failed
  test expectation and 33 passing subtests, exit 1; full recovery study unrun.
- Explain exact local-QP certificates, represented feasibility and literal-cost
  acceptance separately. Preserve the test's 15-versus-16-row discrepancy and
  the unadmitted correction, without claiming a passing rerun.
- Add six verbatim first-execution records and update active navigation and
  source/CI status after PR #115 merged. Preserve runtime, historical records,
  prior targets and all 96 frozen inputs. [Review scope](validation/documentation-protected-active.md).

## First protected-source-bin controls documented — November 13, 2026

- Record eight failed first software controls, 752 passes and 33 passing
  subtests at frozen source `79522b5`; the protected full recovery study is unrun.
- Add the local projection design, failure record and six verbatim evidence
  copies, preserving all preceding cases, targets, failures and input hashes.
- Refresh active workbench/library navigation and main/CI status after PRs #113
  and #114 merged; document shadow-free blur eligibility and its thickness limit. [Review scope](validation/documentation-protected-controls.md).

## The blur beside a soft shadow — November 13, 2026

- A soft shadow beside a part no longer reads as edge blur. Its light still rises
  where each profile's width is read, so a 3 px blur measured 4.17 px beside the
  test photos' 25 % shadow. Where the fitted shadow takes at least 3 % of the
  light, its own light is now taken out of every profile before the width is read
  (3.90 px; 3.88 px without the shadow). Over six noise seeds the 1 × 3 px photo's
  summed error fell from 73 to 45 µm and the two-light photo's from 118 to 66 µm;
  shadow-free and thick-plate photos are unchanged. A sharp 120 × 70 rectangle
  under a shadow got worse (to 0.09 mm), a corner arc too short to measure
  standing proud ([reference-sheet tracing](reference-sheet.md), §3).
- Re-centring the second edge pass was measured and not adopted: on exact images
  it removes a start bias of up to 0.05 px, but on rendered photos that bias was
  offsetting JPEG's shift of the edge and the shadow model's remaining push.

## Completed local recovery research documentation — November 13, 2026

- Record coupled 11/12 and source-event 11/12 results, both complete protocols
  failed, with all original cases, thresholds and first outcomes retained.
- Document source-code event scoring, actual-cost acceptance, work accounting
  and the unresolved middle-PNG case.
- Record the historical paired audit's 28 unknowns, the coupled audit's first
  17 framing failures and its separately frozen saved-only correction.
- Refresh main/CI status after PR #112 merged and connect current guidance
  across workbench, developer and companion-library documentation.
  [Review scope](validation/documentation-executed-recovery.md).

## Documentation of unexecuted coupled research — November 13, 2026

- Refresh main/CI status after PR #111 merged; retain its results on their own head.
- Document source-stage encoding, seven simultaneous geometry/brightness
  proposals, strict literal-cost acceptance and shared resource caps.
- Distinguish verified local archive packaging from an unexecuted paired audit,
  including the expected missing-precision records and explicit exclusions.
- Add authoring/admission hashes and navigation across workbench and library
  guides; preserve historical evidence, source, frozen studies and generated products.
  [Review scope](validation/documentation-coupled-state.md).

## Documentation of separate local recovery research — November 13, 2026

- Audit current documentation against main `e0b16e0`, after PR #110 merged.
- Connect the local five-geometry/unknown-brightness research snapshot to the
  index, architecture, engineering, development and roadmap guides while keeping
  its APIs outside the merged runtime and workbench interface.
- Retain the original 4/12 and continuation 9/12 matched results, both failed
  protocols, 459 focused test passes, three remaining PNG failures and the
  first saved-data audit's 14 unreconstructible pre-cast area deltas.
- Include verbatim report/log/plan extracts and source bindings; preserve
  historical records, runtime source, frozen studies and generated library products.

## Documentation audit after the merged refresh — November 13, 2026

- Audit the full documentation inventory against main `a6990c9`, including
  merged PR #109, and update head-specific hosted-check states.
- Put available capabilities and remaining integration work before historical
  source snapshots; keep earlier results, frozen studies and library releases
  tied to their original revisions.
- Correct the handbook's diagonal-fit guidance and regenerate its reader/PDF;
  describe the corner optimizer's actual stopping and cost allowance, and make
  both local-model report overwrite paths explicit. Warn before the historical
  continuation command whose source-equality check fails on current main.
- Link the [current review](validation/documentation-main109-state.md) from the
  README, documentation index and contributor guidance.

## Documentation aligned with current main — November 13, 2026

- Put installation and the first workflow ahead of detailed research in the
  README; update the source snapshot to include merged PRs #105, #107 and #108.
- Explain per-direction edge widths without a fitted covariance throughout
  capture, architecture, corner/frame and troubleshooting guidance.
- Complete the sensitivity API signatures, array shapes and resource contract;
  add a small no-fit example and separate implemented derivatives from planned
  recovery with unknown brightness. Correct a stale prospective-check statement
  while preserving the completed failed study.
- Review workbench and companion-library documentation, fix the library's
  setup prerequisite, and preserve historical reports and generated outputs.
  [Review and verification](validation/documentation-cell-state.md).

## Unrounded source-cell sensitivities — November 13, 2026

- Add five disk/chord area derivatives with exact event predicates, bounded
  high-precision moments and explicit contact/endpoint/work unknowns.
- Add a separate fixed float64 acquisition operator for six signed fields plus
  a charged constant response, preserving raw kernel sums and border semantics.
- Freeze and retain the first 33-row study, 259 focused tests and saved-only
  audits. Preserve the plan's overbroad reference wording and missing complement
  reference-array limitation explicitly. [Method](finite-cell-sensitivity.md)
  · [qualification](validation/finite-cell-sensitivity.md). No inverse recovery
  or automatic adoption is added.

## Source-cell documentation alignment — November 13, 2026

- Align the source snapshot and navigation with draft PR #105 while preserving
  preceding status/CI snapshots and every original scientific outcome.
- Document actual API limits, exceptions, ordered results, hash inputs and
  shape-aware workspace accounting; add a small executable coordinate example.
- Distinguish ideal linear brightness algebra from rounded stages, update the
  remaining inverse requirements and restore the narrow-wall bound's stated
  wall-share condition. [Documentation checks](validation/documentation-mean-state.md)
  remain separate from software, camera and physical qualification.

## Experimental source-cell acquisition mean — November 13, 2026

- Add independent analytic disk/chord cell coverage and explicit finite-kernel,
  grayscale-encoding and signed-Keys stages. Preserve supplied coefficients,
  pixel frames, immutable outputs, work refusals and input hashes. No automatic
  tracing or inverse-fit adoption is added.
- Retain all 128 forward comparisons and their complete arrays. Maximum analytic
  query differences are `7.6294e-5` unquantized and `3.0518e-5` encoded levels.
  Keep the original failed controls, root-precision admission, arithmetic audit
  distinction and separately qualified workspace-accounting repair.
- Record 1,173 full-suite tests at numerical source and 145 focused tests after
  the metadata-only repair, with complete saved-data audits.
  [Method](finite-acquisition-mean.md) · [evidence](validation/finite-acquisition-mean.md)
  · [archive](../studies/fixtures/finite-acquisition-mean-v1/README.md).

## Two-way parts under a directional blur — November 13, 2026

- A part whose edges face two ways, such as a sharp-cornered rectangle, cannot have
  its blur fitted as a covariance; each edge is now searched with its own
  direction's measured width where the directions differ, and the soft-shadow model
  is blurred to match. Under a 3 × 1 px shaken-camera blur such rectangles read
  0.28–0.55 mm off, three of them kept as traced outlines; every rectangle case that
  changed now reads 0.002–0.020 mm. Nothing else changed
  ([reference-sheet tracing](reference-sheet.md), §3).

## Acquisition evidence and documentation refresh — November 13, 2026

- Retain 16 synthetic source scenes, 32 paired output-scale records and all 128
  forward comparisons. Second-moment Gaussian matching leaves 9 unquantized and
  16 PNG cells incompatible, with one PNG inconclusive; no geometry is fitted.
- Preserve the original bootstrap failure and continuation's 320 raw scalar
  markers. Add hash-bound saved normalization, independent audits and the full
  123-artifact package, including the 87-file recorded source snapshot.
- Publish the evidence on main `68a67e7`, preserving its newer soft-shadow
  implementation. Refresh source status, developer instructions, architecture,
  engineering limits, research, roadmap and navigation; check the complete
  documentation inventory. Dated records and generated library outputs retain
  their original scope. [Method](finite-acquisition-operator.md) ·
  [evidence](validation/finite-acquisition-operator.md) ·
  [saved review](../studies/fixtures/finite-acquisition-operator-v1/README.md).

## Experimental finite-chord normal derivative — November 12, 2026

- Add a signed source-angle sensitivity with affine/projective Gaussian first
  moments and guarded original-chord quadrature. Preserve the existing mean
  and four-column shape Jacobian schemas and automatic tracing behavior.
- Freeze and retain all 337 scenes/3,886 queries. The complete protocol exits 1
  with one panel-budget unknown; a compressed-map error-estimation limitation
  also remains. Keep all raw arrays and independent audits losslessly.
- Record 94 focused checks, the build and 1,037 Python tests separately from
  the scientific result. [Contract](finite-normal-derivative.md) ·
  [complete evidence and limits](validation/finite-normal-derivative.md).

## Documentation alignment with published PR #95 — November 12, 2026

- Refresh the source, dependency and hosted-CI snapshot after publication of
  the complete residual-information study. Preserve its failed normal control,
  unknowns, original target flags and independently audited saved results.
- Document the finite-chord normal derivative's affine/projective derivation,
  sign, units and whole-shape chart assumptions. Numerical qualification and
  integration remain pending; no available operator or accuracy result is added.
- Review the complete workbench and companion-library documentation, update
  entry points and retain historical evidence and generated-library outputs.
  [Coverage and verification](validation/documentation-pr95-state.md).

## Residual information and rotation sensitivity — November 12, 2026

- Retain the complete failed normal-angle protocol, all 12 records, unchanged
  old flags and fixed-normal conditional steps. Add guarded raw-rank/status
  handling and a portable independent saved-data auditor.
- Derive a rotation-sensitivity identity and preserve a separately labeled
  post-hoc saved-array analysis, with no new model call or normal qualification.
- Archive every array losslessly, update method/command/evidence navigation,
  and keep production tracing unchanged.
  [Complete results and limits](validation/finite-residual-information.md).

## Documentation alignment with draft PR #93 — November 12, 2026

- Identify the published affine candidate, exact tree, dependency base and
  timestamped hosted-CI state. Keep completed source-bound results separate
  from later documentation checks and unmerged publication.
- Document the proposed residual-information method, its estimated numerical
  guards and acquisition-data requirements. Explicitly distinguish the proposal
  from available commands, archived-data results and physical PSF calibration.
- Update navigation, research, roadmap and contributor guidance; check the full
  documentation inventory, examples and command help. No executable, study,
  saved result or generated-library bytes change.
  [Coverage and verification](validation/documentation-pr93-state.md).

## Affine finite-material evaluation and documentation — November 12, 2026

- Shared transformed curve panels accelerate exactly affine finite-material
  means, with the existing scalar path for perspective and unsupported batches.
  Work includes discarded evaluations; workspace has an explicit bound. The
  existing circular-segment result schema and optical model are preserved.
- The fixed comparison passes 28 numerical/resource controls, preserves all
  36 archived rows and previous target passes, and records 10.13× faster means
  and 3.84× faster complete fits. The three fit medians are 2.75–3.91 seconds;
  interactive latency and physical accuracy remain unqualified.
- The integrated candidate passes 943 local Python tests, production build
  and lint. Updated current guides, source/CI snapshots, runnable study modes,
  evidence navigation and the engineering limits. Dated reports and companion
  library generated outputs retain their original scope.
  [Algorithm](finite-affine-evaluation.md) · [complete evidence](validation/finite-affine-batch.md)
  · [documentation checks](validation/documentation-affine-state.md).

This is a source-change summary, not a list of published releases. The companion
library maintains its own [revision history](../reference-library/CHANGELOG.md).

## The paper's light as a fitted shadow — November 13, 2026

- A soft shadow is fitted once from the paper all round the part, as the footprint
  convolved with a kernel of no fixed shape (`backend/shadow.py`), and each edge's
  level follows its curve, with the per-profile line kept as a residual. Under a
  3 px blur the slot went from 0.024 to 0.006 mm; a contact shadow is corrected in
  part, and a sharp-edged shadow is left to the line. The trace says which.
- The test renderer takes other shapes of shadow (`shadow_kernel`).

## Documentation alignment with published PR #91 — November 12, 2026

- Updated current source, dependency, main and hosted-CI snapshots. The latest
  [documentation review](validation/documentation-pr91-state.md) covers all
  Markdown, with executable coordinate/preparation examples and command help.
- Linked the 899-test software record and complete paired replay without
  replacing older test totals, scientific misses or upstream refusals. Added
  an archived-data preparation example and clarified the remaining latency,
  optical-model and automatic-export requirements.
- Based the final documentation on integrated main `ec41b0c` after PRs #90
  and #91 merged, including PR #85's separate shadow-harmonic change. Every
  non-Markdown byte matches that main revision. Separate unfinished performance
  work is excluded from this documentation change.

## Measured-ring observation preparation — November 12, 2026

- Added a data-only circular-segment preparation operator using the measured
  ring, fixed padding, explicit crop/global mapping, observed-only seed and
  fixed disjoint 40/16 samples. Both supplied covariance hypotheses can use the
  same observations and bounds; no fit or CAD promotion happens in preparation.
- Preserved original crop/selected-value dtype and bytes with immutable stored
  descriptors and fresh read-only views. Added typed input, crop, contrast,
  resource and numerical refusals, with 37 focused regression cases.
- Added a prospectively frozen paired replay of the original captured fields,
  preserving all version 1 results and upstream failures. Strict JSON failures
  keep their stage and safe provenance without leaving stale pass flags.
  [Contract](finite-shape-inverse.md#prepare-a-measured-ring-observation-set)
  · [source-bound evidence](validation/finite-photo-intensity-v2.md).

## Documentation alignment with published PR #88 — November 12, 2026

- Updated current source identity, dependency and hosted-run snapshots, and
  routed the README, documentation index and validation overview to the
  [complete documentation review](validation/documentation-pr88-state.md).
- Reconciled architecture, setup, engineering and research guides with the
  finite-material Python operators while preserving their research scope.
  Documented coordinate mapping, result flags, work limits, study exit codes,
  supplemental audit and provenance-only archives.
- Clarified unknown thickness and missing covariance, and recorded requirements
  before automatic trace/export adoption. Executable code, studies, historical
  evidence and generated library outputs are unchanged.

## Finite-material intensity inverse and moment study — November 12, 2026

- Added a conditional developer inverse for unknown circular-segment centre,
  radius and chord fraction with two bounded brightness levels. A supplied
  homography, chord normal, covariance, observation set and residual metric
  retain explicit numerical and model limits; automatic tracing is unchanged.
- Boundary-shape derivatives and the complete fixed-face variable-projection
  Jacobian keep optimization separate from geometric mean-information rank.
  Direct local curves preserve requested geometry at large coordinates; rank,
  transform snapshots, numerical failures and work limits have regressions.
- The independent 24-case study retains all matched and adverse outcomes,
  including its failed planned aperture-order comparison. The separate portable
  moment study retains background sensitivity, a missed nominal target and
  incompatible covariance proposals. Added small-part reference-sheet guidance.
  [Model](finite-shape-inverse.md) · [inverse evidence](validation/finite-free-centre.md)
  · [moment evidence](validation/finite-moment-photo.md).

## Documentation publication and navigation — November 12, 2026

- Identified published draft PR #86 and its dependency on draft PR #84 in the
  source-scope guide. Linked the latest complete documentation review from the
  README, documentation index and validation overview.
- Kept the unknown-centre finite-material prototype and its unreviewed plan
  separate from available software and the completed conditional study.
  Runtime, generated library files and previous evidence remain unchanged;
  [coverage and checks](validation/documentation-pr86-state.md).

## Circle-consistent final arc joins — November 12, 2026

- Final fitted arcs now preserve their stored center and radius. Line/circle
  roots are selected as an ordered cycle with source-endpoint evidence, rather
  than joining line feet to a radius-dependent midpoint that can define another
  circle. Minor, half and major arc/chord profiles can reach analytic assembly.
- Unavailable or ambiguous joins retain only the affected traced boundary and
  explain the reason; invalid unsupported profiles remain refused. Radius,
  equalization and snapping notes describe accepted final fitted geometry.
  Initial eligibility and bounded line-only source recovery remain separate.
- Local circle reconstruction avoids squared world-coordinate cancellation;
  moved fillet/cap centers carry their angular witnesses. Direct unit-normal
  solving preserves prescribed contacts. Source-derived rigid display alignment
  remains available when a ring is retained as lines, without claiming snapping.
- Covariance-corner optimization now checks its existing unhalved projected-step
  criterion before requiring more descent, retaining the current iterate when
  resolved. A large proposal shortened by backtracking cannot establish
  convergence; non-finite and unresolved arithmetic remain refused.
- Reused the reviewed canonical geometry implementation on this main-based
  source while preserving covariance and thickness-frame behavior. Separate
  prospective directional free-arc comparisons retain conditioning, finite
  material and threshold counterexamples. No disk forward fit or new blur series
  is automatically applied to photographs.
  [Guide](curved-joins.md) · [evidence](validation/directional-free-arcs.md).

## Blur transport through known thickness scales — November 12, 2026

- Uniform top-face maps now transport standard deviations by `k` and supplied
  covariance by `k²` for free-radius corrections, scalar corners and slot caps.
  Line-refit exclusion windows use their point-bound scale context. Free arcs
  use their own inclusive support, including spans that wrap around the ring.
- Mixed free curves and caps retain an explicitly warned approximation. Mixed
  scalar corners keep the legacy geometry with infinite internal radius
  uncertainty and no sharp-corner bound or deletion; unusable zero/nonfinite
  model radii retain a positive initial geometric arc without another correction.
  Mixed supplied-covariance nonparallel corners keep their existing refusal.
- Added a predeclared independent 46-row frame experiment and retained finite
  approximation biases separately. A topology-cleanup probe passed a source
  distance check but failed the original fixture size limit and was rejected.
  No cleanup operator or acceptance-threshold change was added.
  [Mathematics](blur-frames.md) · [evidence](validation/curve-blur-frames.md).

## Covariance-aware nonparallel corners — November 12, 2026

- Supported nonparallel fillets use the empirical rectified Gaussian covariance
  directly, transforming the corner geometry during Gaussian standardization
  instead of replacing directional blur by one scalar width.
- Uniform thickness-map scales transform covariance in squared units. Mixed
  support maps or unresolved covariance fits normally retain the affected traced
  boundary, without accepting a scalar fallback. An invalid corrected ring may
  instead retain a frozen supported initial geometric fit as a line-only polygon,
  with validity, point-cap and bidirectional whole-boundary checks within the
  existing fitting tolerance. Otherwise profile refusal remains. Notices
  distinguish this nearby polygon and its undetermined radius. No generic
  topology-repair operator, component deletion or polyline-detail tolerance
  increase is introduced; intended source topology remains unqualified.
- Numerical convergence and sharp-resolution searches have explicit refusal
  paths. The common 5% blur-scale sensitivity remains a heuristic; general free
  arcs and slot end caps retain their separate approximations. The
  [model guide](anisotropic-corners.md) records the source-bound 16-case
  conditional study, including its unresolved and sharp-classified cases;
  it does not qualify physical camera accuracy.

## Main-line documentation scope — November 12, 2026

- Added a [source-scope guide](project-status.md) separating main's PRs #76/#77,
  the draft #78 rank repair and research draft #79 on another lineage.
- Clarified rectified directional widths, scalar nonparallel fillet fitting and
  conditional radius-model limits. Added the current developer-command inventory
  and output behavior, and aligned current navigation and evidence summaries.
- Reviewed the Markdown set while preserving dated evidence, library-generated
  assets and all executable bytes; [checks and scope](validation/documentation-main77-state.md).

## Directional-blur design rank — November 12, 2026

- Covariance fitting now rejects a numerical rank below three at every weighted
  least-squares solve. Opposite normals at a rounded angular-bin boundary could
  previously count as separate supported directions and produce an unidentified
  positive-definite covariance. Bin support and model-adequacy thresholds remain
  unchanged. Actual sampled Gaussian-step regressions and the bounded scope are
  recorded in [directional-blur rank validation](validation/directional-blur-rank.md).

## A shadow's push on a hole's centre — November 12, 2026

- The shadow correction's first harmonic round each ring is kept where it is
  significant, by a jackknife over eight sectors, and only the rest is smoothed.
  Smoothing had given each 6 mm hole its mean correction alone, so a soft shadow
  moved its centre: under a 3 px blur hole positions went from 0.027 to 0.009 mm,
  and under a 1 × 3 px blur with noise and JPEG from 0.021 to 0.007 mm
  ([reference-sheet tracing](reference-sheet.md), §3). The slot and outline
  under such shadows are not corrected.

## Slot end caps and directional blur — November 12, 2026

- Slot end caps are placed along the slot with their radius fixed at half the
  side spacing. A free circle fit coupled the cap's place with its radius, and
  the 24 × 8 slot read 0.018–0.022 mm long on thick-part photos at 5° and 9°.
- A blur that differs by direction is measured as a 2 × 2 covariance from the
  edges' widths, with orientation-support and per-direction adequacy rules, and
  traced by direction. Curves are corrected with det(S)^¼, from the blur's
  tangential variance given its normal part. On a 1 × 3 px render Ø6 went from
  0.067 to 0.012 mm. This supersedes the qualification record's "no production
  correction", with the evidence in [reference-sheet tracing](reference-sheet.md).
- The blur is measured in a window widened to 5 σ, and a degenerate fitted arc
  no longer stops a trace.

## Radial inverse and model-mismatch research — November 12, 2026

- Radial inversion stays on the central camera branch, refuses radii without an
  inverse and constrains sheet-fit trials to the measured reference domain.
  Near-fold sensitivity remains; [mathematics and validation](validation/radial-inverse.md).
- Synthetic lens inversion is separately implemented and Decimal-checked. An
  optional test-only higher-order radial term exposes model mismatch; it is not
  a new production correction or a physical camera qualification.
- A frozen [30-case directional-spread study](validation/directional-spread-qualification.md)
  found orientation-imbalanced missed cases and unknowns. No product warning or
  anisotropic geometry correction was added.
- Updated current guides and documentation navigation, retaining historical
  source revisions, test counts, failures and qualification limits.

## Reference-sheet weak-edge recovery — November 12, 2026

Initially based on `main` at `d6a657f93f13b818a8e44e2ace219b2d4598b4ef`, then
integrated with PR #44 at `03f71e0e4095ee873051b71264b45fde83f84891`.

- A missing outer boundary after the first sub-pixel edge pass now raises an
  explicit recoverable error with focus and part-to-sheet contrast guidance.
  Previously an internal `StopIteration` reached the generic sheet-error path;
  the API already returned 422.
- Preserved the contrast and retained-point thresholds, the zero-blur median-level
  fallback, and successful-capture measurement behavior. Added rendered-capture,
  retained-hole and same-client API recovery regressions. See the
  [bounded validation record](validation/contrast-recovery.md).

## Documentation review — November 12, 2026

Reviewed the full workbench and companion-library documentation against `main`
at `eec45d0`, then integrated PR #43 at `d6a657f` and the initial-fit support
candidate below. Updated current guides
for narrow-wall refinement, hole-derived camera height, source-support checks
and their remaining assumptions. The [review record](validation/documentation-review-2026-11-12.md)
lists coverage and completed checks. Historical validation and catalog snapshots
retain their original revisions and dates.

## Benchmark correspondence and coverage — November 12, 2026

Merged in PR #43. Matching now maximizes admitted feature count before minimizing
total size error, with deterministic traversal and explicit work bounds. Reports
account for requested, compared, unmatched and unavailable dimensions, including
failed photos. Error percentiles remain conditional on comparisons; optimal size
matching does not identify equal-size physical features. [Guide](photo-benchmark.md)
and [separate validation record](validation/benchmark-correspondence.md).

## Initial-fit support — November 11–12, 2026

- Whole-circle candidates require an enclosed center, and assembled initial
  boundaries must stay within a source-support tube with bounded curve sampling.
- Complete classified contours and retained point indices supply coverage when
  subpixel profiles are rejected. Coarse/fine displacement is measured separately
  from candidate residual; coarse points do not enter the precision fit.
- Unsupported fits retain the traced outline. Gaussian reconstruction and design
  snapping retain their separate assumptions. [Method and evidence](validation/fit-support.md).

## Constrained fillet sweeps — November 12, 2026

Moving a fitted fillet's center/radius now carries its angular witness with it,
preventing accidental quarter-circle to 270° sector changes. Genuine major arcs
remain supported. The scalar Gaussian model and radius warnings retain their
separate limits. [Reproduction and checks](validation/fillet-sweep.md).

## Camera height and narrow-wall refinement — November 11, 2026

Merged in PRs #41 and #42; these changes precede the support candidate above.

- Cubic sampling is used consistently for blur measurement and wall profiles.
  Narrow wall bands can share an estimated tone when the fit is identifiable;
  flat or boundary minima retain the earlier bound and a note.
- Suitable off-center holes assumed round can constrain camera height when a
  frontal sheet alone cannot. Wall refinement is repeated with that estimate;
  without suitable holes the assumed-lens limit remains.
- With an unmeasured blur, wall refinement leaves points as traced instead of
  dividing by zero. [Method](reference-sheet.md) and [revision-bound checks](validation.md).

## Scientific documentation follow-up — November 11, 2026

Reviewed `main` at `5588a523c70e1797341329e54d056c161d0361ad`, after PR #39.
This follow-up changes documentation only.

- Documented the median-level fallback when blur cannot be estimated. A zero
  estimate does not establish a sharp edge.
- Added a [scientific model review](validation/scientific-model-review.md) with
  reproduced whole-circle extrapolation, directional-blur model mismatch and
  benchmark correspondence/coverage limits. Proposed fixes remain future work.
- Corrected benchmark interpretation: percentiles are conditional on matches;
  failed photos omit dimension opportunities; pooled spread, the highlighting
  threshold and fitted scale/edge terms do not establish physical uncertainty.
- Updated capture, troubleshooting, engineering, research, contribution and
  roadmap guidance; retained historical results at their original revisions.

## Documentation refresh — November 11, 2026

Initially based on `main` at `76f03fce60c2a9193501e73f3e4d4ad85bbcf554`, then
integrated with PR #37 at `567b5bdd36cbc2ab6b666b9514c84e7764a07445`.

- Added a [documentation index](README.md) and [contributor guide](contributing.md).
- Aligned current guides with recipe versions, preview/export guidance,
  reference-sheet and polygon behavior, conservative printer placement, explicit
  AI actions and measurement-note persistence.
- Clarified setup, generated-library maintenance, historical validation records
  and the distinction between the two components' storage and input limits.

## Recent workbench improvements — November 11, 2026

These features are present in the documentation baseline above. See the linked
records for their checks and limitations.

- A shared next-step guide, workflow navigation and footer distinguish missing
  measurements, invalid settings, outdated geometry and current CAD. Preview
  updates stay beside the source; export choices separate common geometry from
  drawings and source files. Recipe errors focus their correction fields.
  [Interface audit](validation/guided-workbench.md).
- Feature-reference drafts retain precision across unit changes. A narrow
  numerical guard handles supported-width boundary roundoff. Advice-only AI
  replies become visibly outdated after edits; oversized designs can request
  explicitly reviewed repairs. [Guided-workbench validation](validation/guided-workbench.md).
- Independent height checks support optional entered bounds and allowances with
  within/outside/inconclusive decisions. [Engineering audit](validation/engineering-audit.md).
- Continuous-angle printer placement, bounded split suggestions and conservative
  fitted-curve enclosures keep their placement witnesses separate from exported
  orientation. [Placement](research.md), [split validation](validation/split-plans.md),
  [curved-placement validation](validation/curved-placement.md).
- Reference-sheet tracing estimates camera corrections and fits lines, arcs and
  circles where supported. Synthetic edge and fillet-fit improvements retain
  explicit limitations; a measured-photo benchmark runner is available.
  [Tracing method](reference-sheet.md), [validation history](validation.md),
  [benchmark guide](photo-benchmark.md).
- The second edge pass follows a locally linear paper-side shadow slope and
  smooths its correction around the ring. The latest upstream synthetic tables
  preserve both improvements and the near-frontal cases that got worse.
  [Method and limits](reference-sheet.md), [validation](validation.md).

These records do not establish a released package, native slicer acceptance,
live-model quality or physical fit. Earlier changes remain traceable through Git
history and the dated [validation records](validation.md).

## Scientific assumptions and reproducible derivations — November 16, 2026

- Added a [science audit](science-audit.md) across calibration, optics, shadow
  fitting, CAD, uncertainty and relief depth, with primary scientific sources.
- Independently verified quadratic Gaussian moments; observed plateau curvature
  must not be counted twice. Retained a reproducible two-dimensional lighting
  counterexample as an unresolved model limit, without enabling a correction.
- Clarified that affine-invariant learned inverse depth is not guaranteed metric
  depth or ordering, and that generalized bas-relief ambiguity changes albedo as
  well as illumination under its stated imaging assumptions.

## Analytic-normal residual information — November 12, 2026

- Freeze the plan and final scientific source before one complete execution.
  Qualify all 578 normal comparisons with an independent affine chord reference,
  preserve all archived rows/B/G/S data, and pass ten bounded joint-trial checks.
- Compare fixed- and moving-normal covariance information at a shared cutoff.
  Retain all three directions, conditional energy increases and the cases where
  lower residuals worsen synthetic geometry. No new fit-pass count or automatic
  correction is inferred.
- Preserve the complete lossless report, first routing-fixture failure and
  independent saved-data audits. Add portable review commands and link the
  [mathematics](finite-analytic-normal-information.md) and
  [complete evidence](validation/finite-analytic-normal-information.md).

## Documentation alignment with published PR #100 — November 12, 2026

- Review all workbench, study, fixture and companion-library documentation.
  Put startup and the user workflow before research detail in the README;
  refresh current review links and the exact-head PR/CI dependency snapshot.
- Distinguish the original V1 derivative failures, corrected V2 operator and
  restricted reference-node diagnostic without rewriting their retained results.
  Document the current corner stopping rule, near-parallel cap heuristic and
  narrow-wall example's assumptions.
- Clarify report overwrites and library build prerequisites. Preserve every
  non-Markdown file and historical validation record. The
  [coverage and verification record](validation/documentation-pr100-state.md)
  separates this documentation pass from numerical, browser and physical work.

## Projective reference-node arithmetic — November 12, 2026

- Freeze a separate 26-scene diagnostic, retaining both known controls and 24
  new reflected/compressed cases. Compare original arithmetic, rounded-source
  and exact-source Decimal paths, and exact-endpoint binary64 interpolation.
- Retain the first complete passing execution, every fixed panel, rule array,
  precision comparison and work count. Source-node rounding explains much of
  the first original error; higher precision applied afterward does not remove it.
- Document the improved reference errors and nonuniform comparisons without
  changing the production derivative, original V2 result or app integration.
  [Mathematics](finite-normal-oracle-conditioning.md) ·
  [Complete evidence and limits](validation/finite-normal-oracle-conditioning.md).

## Finite-normal determinant and error control — November 12, 2026

- Compute exact determinants of the actual represented homography and whitening
  inverse once, including numerical solver off-diagonal entries. Reuse the
  normalizer through analytic, tail and quadrature paths.
- Replace fixed per-possible-leaf allowances with a complete adaptive frontier,
  both-rule arithmetic estimates and an exact, upward-rounded final reduction.
  Preserve all caps, signed values, statuses, attempted work and old API schemas.
- Preserve the original failed study; the separate
  [417-scene qualification](validation/finite-normal-error-control.md) passes
  its frozen comparisons and high-precision original controls, with an explicit
  oracle-error limitation. Final software checks pass 1,081 tests, build and lint.

## Documentation alignment with published PR #97 — November 12, 2026

- Reconcile the README, source status, architecture, development, validation
  overview and residual-method guide with the available experimental normal
  derivative and its complete failed qualification. Keep both known numerical
  limits and all original scientific records unchanged.
- Add quick-start navigation, a small supplied-model Python example and
  interpreter-prefixed help commands. Refresh the timestamped draft dependency
  and CI snapshot while retaining the earlier readback as historical evidence.
- Review workbench and companion-library documentation together. The
  [review record](validation/documentation-pr97-state.md) separates current
  documentation checks from inherited software, browser and scientific results.

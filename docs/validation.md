# Validation results

## Workspace and photo search records — November 17, 2026

| Area | Recorded checks |
| --- | --- |
| Flat-part Project library | Snapshot deduplication and persistence, print status/history, recipe download, rebuild and removal. [Browser scenario](../tests/e2e/project-library.spec.ts), [PR verification](https://github.com/bartytime4life/Pictures-to-3D-CAD-Models/pull/172) |
| Image inspection | Region and histogram calculations, representative desktop and phone flows, keyboard controls and unchanged-original handoff. [Verification record](validation/image-inspection.md) |
| Bounded photo search | Top-k comparison, cancellation and rollback, plus scratch allocations on generated vectors. [Method and reproduction](bounded-photo-search.md), [benchmark receipt](validation/bounded-photo-search.json) |
| Shape designer and Creative tools | Constructive geometry and export checks, workspace interactions and a live local Ollama probe. [Verification record](validation/creative-workspaces.md) |

Each record identifies its tested revision and inputs. For the current source baseline and hosted CI, see [source scope](project-status.md).

## Interface, navigation and API bug sweep — November 16, 2026

Starting from `main` at `1c41ac1` (PR #160), each studio was used in Chrome at desktop
width and 375 px:
- the workbench sample, width and scale validation, the guide and export dialogs
- the Relief and Lithophane moon samples
- a library folder crunch and its **Open in** hand-offs
- the OpenSCAD workspace

The frontend and API code was reviewed alongside. The branch was then rebased onto
`36ada09` (PR #161) and later onto `1bdcc3b` (PR #165). PR #161 independently kept
visited studios mounted, so its routing and hand-off code was kept, and this sweep
adds per-studio titles and scroll positions on top. Fixes are listed in the
[change log](changelog.md#interface-navigation-and-api-bug-sweep--november-16-2026).

- **Reproduced before the fix:**
  - In the browser, before PR #161: renaming the sample project, opening Relief and
    returning reset the name and rebuilt the sample.
  - After Library → **Open in Flat part**, the trace error was above a page left
    scrolled down.
  - Typing `0` as the XY scale blanked the field and showed a requested size of
    "0 × 0 × 4 mm".
  - The folder dialog said "1 pictures".
  - Through the API: a library ID of 2⁶³ returned 500, and readings of
    `[200, 200, 200]` fitted a half-value of about 3 × 10¹⁶ mm with r² = 1.
  - With `Host: attacker.example:8000`, `/api/library/export` returned the catalogue.
  - After the rebase, the 320 px layout check in `workbench.spec.ts` failed. The
    hidden " and help" text of PR #161's **Search commands** button sat past the
    screen edge. `.sr-only` text is now pinned to its container's corner.
- **New regression tests:**
  - `tests/e2e/studio-tabs.spec.ts`: the name and model survive a trip to another
    tab with no rebuild, and each tab has its own title. The workbench's scroll
    position is restored, and Back returns to the relief studio as it was left.
  - Host-name, identifier-range, 3MF-name, search-suffix and calibration cases in
    `tests/test_backend.py`, `tests/test_three_mf.py`, `tests/test_library.py` and
    `tests/test_relief.py`.
- **Python, after the rebase:** `pytest` passed 1,596 tests with 3 skipped, in
  9 min 2 s. Ruff passed.
- **Frontend:** `npm run build` (typecheck and production bundle), Prettier and the
  30 unit tests (`npm run test:unit`) passed.
- **Browser:** before the rebase, the tab scenario failed once. It expected the
  workbench back at exactly 420 px and got 408 px, because the panels settle by a
  few pixels as they reappear. It now allows 40 px, and passed three runs in a row.
- **Browser, after the rebase:** the full Chrome suite of 123 scenarios ran against
  a dedicated server with an empty library and the Depth Anything and DINOv3 models
  configured. The first run passed 122; the failure was the 320 px check above.
  After that fix all 123 passed, in 9.7 minutes.
  - Rebased again onto `c3d797b` (PR #164), all 126 scenarios passed in 10.0
    minutes.
  - On `1bdcc3b` (PR #165), which changed only the Knowledge and Science studios,
    the 20 studio, keyboard and Knowledge scenarios plus the 320 px layout check
    passed.
- **Not verified:** dark mode, Windows and macOS, and installed slicers or Blender
  launching from the page.

## Documentation and mathematics audit — November 16, 2026

Every guide, method page and validation record on `main` at `502b2f5` (PR #159) was
read against the code and saved data. Each formula and worked number was derived
again, the implementation was compared with it, and quoted study figures were
recomputed from `studies/` and `docs/benchmarks/`. No formula in the method pages
was wrong. The corrections are listed in the [change log](changelog.md#documentation-and-mathematics-audit--november-16-2026).

- **Re-run and matched:** `make depth-benchmark` with the pinned model (every
  figure in the relief guide's moon table); `scripts/vision_benchmark.py` with
  ViT-B/16, held out and `--all` (every non-timing field of the saved records);
  `scripts/photo_benchmark.py --example`; `scripts/corner_sweep.py --quick`; the
  sheet-scale replay; the acquisition, cell-sensitivity and moment-photo saved-data
  audits; and every relative link and anchor in the 141 Markdown files.
- **Re-run and corrected:** the photo library's edge-blur table did not reproduce
  from the committed renderer and reader (0.65 px measured at 0.5 px of blur, not
  0.76–0.86); it is replaced with a stated command and seeds. A re-run that recorded
  group membership showed that with all fourteen parts ViT-B/16 merges two pairs of
  look-alike parts, not one. ViT-B/16 describes photos about twice as fast as
  ViT-L/16, not three times. The affine study's saved-report audit exits 1 on later
  main (1,017 of 1,018 checks; the failure is its source binding), which is now
  documented with its matching revision.
- **Code fixes:** the relief studio reduced photos above 1,400 px by resampling saved
  sRGB values. A one-pixel black-and-white checkerboard then carried 21 % of the
  light instead of 50 %, darkening fine detail in a lithophane. Photo-mode pictures
  are now reduced in linear light; depth maps and AI-depth inputs keep resampling.
  An elevation map's "use at most" exaggeration could round up to a value that was
  itself refused (8× for 7.996×); it now rounds down. Both have new tests in
  `tests/test_relief.py`. The photo library's *Clipped* label now says "at or near"
  pure black or white, as it counts grey levels 0–5 and 250–255.
- **Checks after the changes:** the complete Python suite, 1,534 passed and 3
  skipped in 8.6 minutes (1,532 and 3 on `502b2f5` before the changes, plus the two
  new tests). The browser scenarios were not run locally. Ruff and Prettier passed, and the production build passed. Reference
  library: 180 Python and 58 Node tests, and browser checks over loopback HTTP (page
  112, Photos 67, transfer 49, OpenSCAD 30, native plate and coupon).
- **Not changed:** dated validation records keep their original figures where those
  describe their own run. Small code observations that change no documented result
  are left as they are: `min_segments` can be one short when the tolerance is below
  about 10⁻⁸ of the radius, `cadkit meshcheck` passes a closed mesh with negative
  volume (now documented), and the library's per-tile blur map assumes tiles span the
  whole frame.

## Photo library with optional DINOv3 features — November 16, 2026

A third studio indexes folders of photos, measures edge blur, finds copies and, with the
optional DINOv3 model, finds each photo's subject, groups shots of one subject and
matches photos. Full method, tables, rejected approaches and limits are in the
[photo library record](validation/photo-library.md).

- **Local Python:** the complete suite, 1,525 passed and 2 skipped, with the vision
  model installed. 49 tests are new, 28 for the library and 21 for the vision layer;
  the last library test was added after that run and the two suites passed again.
  They use a stand-in for the network, so they show integration behaviour, not model
  quality; one runs the real model when it is installed.
- **Browser:** all 92 runnable Chrome scenarios passed against a dedicated server in
  7.1 minutes (1 skipped: it needs the AI depth model). Five are new. An earlier run
  failed the existing 320 px edge check because of the fourth header tab; the header
  was changed and the rerun passed.
- **Build and lint:** production build and TypeScript, Ruff and Prettier passed.
- **Rendered benchmark, parts held out from tuning (ViT-B/16):** subject found in
  56 of 56 shots, mean box overlap 0.87; the nearest other shot was the same part for
  all 56 (0.857 with the whole-picture vector); all seven parts grouped correctly; all
  42 planted copies found. With all fourteen parts together, group precision 0.76
  (two brackets share a group, and so do two gaskets). Best shot truly most detailed in 3 of 7
  held-out groups (9 of 13 with all fourteen parts). These are drawings of parts, not photographs.
- **Edge blur:** 0.5 to 4 px of rendered blur read 0.65 to 4.12 px (re-run at
  `502b2f5` with stated seeds; the first figures, 0.76 to 4.13, did not reproduce).
- **Throughput, one loaded workstation (16 cores, RTX 5080):** 12-megapixel JPEGs read
  at 102 a second and described at 174 a second; 6,784 mixed real files indexed in
  52.5 s with no failure. Only counts and times of the real files were examined.
- **Not measured:** accuracy on photographs of real parts.
## Constrained shadow optimality — November 16, 2026

The [shadow solver repair](validation/shadow-kkt.md) reproduces a one-way
active-set deletion error, checks the replacement against exhaustive small
problems, and retains a paired six-scene replay with numerical optimality
diagnostics. It records the changed true-edge regression criterion and the
shadow-free prior-selection trade-off. Numerical optimality and physical
accuracy remain separate claims.

## Sheet-axis calibration and visible scale evidence — November 16, 2026

The calibration change resolves the sheet's physical axes before assigning
millimetres. Perspective can reverse apparent edge lengths. Conditional camera
constraints and a declared, outward-rounded corner-perturbation scenario replace
that heuristic; ambiguous or unsupported detected-sheet assignments return an
actionable 422 without ordinary-trace fallback. The backend now publishes the
axis notes as warnings, and the interface keeps them visible, with a sheet-size
mismatch first. [Mathematics and historical regressions](validation/sheet-axis-orientation.md).

- **Local Python:** 489 targeted regressions passed on the calibration source
  before the warning bridge; all 71 axis/interval/API cases then passed again
  after that follow-up, including the actual rendered-photo warning assertion.
  These counts overlap and are not a full-repository run.
- **Browser:** six scenarios passed against a dedicated local server serving
  the rebuilt frontend. Two use real tracing and CAD/export; three isolate
  notice priority with real trace geometry and injected notes; one supplies an
  ambiguous-calibration 422 to verify retake guidance and retained current
  model. The mathematical/API refusal itself is covered by Python tests.
- **Build and lint:** production build/TypeScript, Python lint, frontend/browser
  formatting, and the two evidence scripts passed.
- **Controlled replay:** replacing only the historical homography function on
  a clean rendered 120 × 70 mm plate yields 176.4983 × 49.8653 mm before and
  119.9701 × 70.0067 mm after. The rest of the current tracer stays fixed;
  this is a synthetic function comparison, not physical-camera accuracy.
- **Model study:** the [figure/base review](validation/figure-base-refinement.md)
  records a separate character-model pipeline's actual serialized geometry,
  with original review hashes and a reproducible selected-field extract.

The [check receipt](validation/evidence/photo-model-quality-20261116/workbench-checks.json)
binds current runtime source hashes, the replay, commands, scope and local log
hashes. The [final axis/API log](validation/evidence/photo-model-quality-20261116/axis-api.log),
[browser log](validation/evidence/photo-model-quality-20261116/browser.log) and
[lint log](validation/evidence/photo-model-quality-20261116/lint.log) accompany it.
Hosted CI, merge, installed runtime and deployment are separate; none is inferred
from these local checks. Real-camera accuracy and physical fit remain untested.

## QIDI Studio handoff and import — November 15, 2026

QIDI Studio 2.07.02.73 is the third slicer target. The program used for these checks is the official Ubuntu 24 AppImage. Its SHA-256 (`b0f39d5f…a276f8`) and size (127,400,440 bytes) match the asset digest GitHub publishes for the [v2.07.02.73 release](https://github.com/QIDITECH/QIDIStudio/releases/tag/v2.07.02.73).

- **QIDI Studio's own import** (`tests/test_qidi_import.py`, run with `PICAD_QIDI_STUDIO` set to the AppImage). QIDI Studio's `--info` loaded each model:
  - **Single part:** the handoff `model.3mf` and the `model.stl` fallback imported as one manifold object at the built 80 × 48 × 4 mm, with the solid's volume.
  - **Split into two pieces:** the combined `model.3mf` imported as two separate manifold objects of 40 × 48 × 4 mm, with volumes summing to the built total. Each `part-XX.3mf` imported at its piece's size.
  - **Relief:** the moon relief imported manifold at 100.000 × 71.111 × 4.000 mm, with all 361,136 facets the app wrote.
  - The tests skip when QIDI Studio is not installed, as in CI.
- **Python:** **1,389 tests** passed and 2 were skipped in 10.1 minutes. 11 Blender-launching tests were deselected: snap Blender cannot start from this session's shell (see the previous entries). New unit tests cover AppImage discovery in `~/Applications`. They check that downloads are never picked up, that a non-executable file is ignored, that the newest of several releases wins, that another program's AppImage does not count, and that the explicit variable takes priority. The discovery and handoff tests include QIDI Studio. `make lint` passed.
- **Browser:** all **83 Chrome scenarios** passed in 10.1 minutes, 1 skipped (it needs the AI depth model). The slicer scenarios download and hash-check the QIDI handoff ZIP alongside the other two, and check the QIDI release link and download button at phone width. At 1440, 1000 and 390 px the three slicer cards fit without overflow; at 1440 px "Target release 2.7.2.73" wraps to two lines.
- **Not checked:** **Open in QIDI Studio** starting the GUI window. The AppImage needs FUSE, which this session's sandbox refuses, and the launch path is the same mocked code the other two slicers use. The Windows install folder is unverified. No slicing or printing was done.

## AI-depth relief test waits for the lithophane request — November 15, 2026

Test only. After #147 merged, `main`'s CI failed one of 83 browser scenarios, *AI depth follows the model status and stays out of lithophanes*, while 1,388 Python tests passed. The scenario picks **AI depth**, switches to **Lithophane**, and checks the next relief request. Picking AI depth now starts an automatic rebuild of its own about 0.7 s later. On the slower CI runner that rebuild was sent first, so the scenario read `relief`/`ai` instead of `lithophane`/`photo`. The app behaved correctly.

- **Reproduced locally** by pausing 1.5 s before the Lithophane click. The old scenario failed with exactly CI's `["relief", "ai"]`; the fixed one passed with and without the pause.
- **Fix:** the scenario waits for the first request whose settings say `lithophane`, then checks its source is `photo`.
- **Browser:** the 9 runnable relief scenarios passed (1 skipped: it needs the downloaded AI depth model).

## Narrowest phones no longer scroll sideways — November 15, 2026

Frontend CSS only.

- **Measured** with a script on the workbench and the relief studio at 320, 340, 360, 375, 400 and 414 px. Before: at 320 px the step bar's active step reached 338 px and the source panel's **Adjust outline** reached 326 px. After: no element extends past the screen at any of these widths.
- **Browser:** the phone-layout scenario now checks 320 and 360 px for any element past the screen edge. It polls, because the 3D canvas follows a resize a frame later. With the previous stylesheet it fails, naming the step bar and the panel actions; with the fix it passes. All **83 Chrome scenarios** passed against a dedicated server in 8.4 minutes (1 skipped: it needs the downloaded AI depth model), and `make lint` passed.
- **Screenshot:** `docs/images/workbench-mobile.png` (390 px) now shows the step labels under their icons.

## One header, a sample gallery and automatic relief updates — November 15, 2026

Frontend only; no backend code changed.

- **Browser:** all **83 Chrome scenarios** passed against a dedicated server in 7.1 minutes (1 skipped: it needs the downloaded AI depth model). Two scenarios are new. One checks both studios' header at 1920, 1366, 1280, 1251, 1100, 1001, 800 and 375 px: no header overflow, the project name not clipped, every header link and button showing a visible text label, the current studio marked, the sample gallery's four cards and captions, the thumbnails loaded, and axe WCAG 2.1 AA. The other answers the first relief request with a 429 and `Retry-After: 1`, and checks that the page waits, retries once and builds without an error.
- **Changed scenarios:** the moon-sample scenario now edits Thickest and waits for the automatic rebuild instead of pressing **Update model**. It also checks that the superseded model's `DELETE` returns 204. The elevation scenario checks that a rejected exaggeration is requested exactly once in a 2 s wait, and that **Update model** stays available.
- **Header measurement** before the fix: at 800 px the workbench name read "Mounti…", and with the first version of the tabs it was clipped at 1100–1440 px and again at 1251 px. A measuring script found no clipping or overflow at 18 widths from 2560 to 375 px after the fix. The workflow stepper below the header still overflowed by 18 px at 320 px; the next entry fixes it.
- **Python:** **1,382 tests** passed and 2 were skipped, in 7.0 minutes. The 13 tests that launch Blender could not run in this session: snap Blender refused to start (`snap-confine … cap_dac_override not found`), and `blender --version` and `main` fail the same way. CI has no Blender and skips them. No backend or Blender code changed. `make lint` passed Ruff and Prettier.
- **Screenshots:** the browser suite regenerated `docs/images/workbench.png`, `workbench-mobile.png`, `relief.png` and `relief-sphere.png`, which now show the new header. The other hand-captured workbench images still show the old header.

## Optional AI depth for reliefs — November 14, 2026

**Picture type: Photo → AI depth** estimates relative depth from an ordinary photo with Depth Anything V2 Small (Apache-2.0, ONNX, revision `4472b736`, SHA-256 checked) on the CPU, and makes a flat relief from it. Setup does not download the model; `make depth-model` does.

- **Python:** **1,390 tests** passed after merging `main` at `80220db` (elevation maps), in 7.9 minutes, with the model installed. 25 are in the new `tests/test_depth.py`: preprocessing sizes and normalization, the scoring metrics, missing, wrong-size and wrong-hash model files, the install script's pins, builds with a stand-in network, API errors, and two that run the real model. Without the model those two are skipped. `make lint` passed Ruff and Prettier.
- **Browser:** all **82 Chrome scenarios** passed against a dedicated server, in 7.0 minutes. They include two new relief scenarios. One checks the controls with the model reported missing and present, and that a lithophane sends the photo instead of AI depth. The other, when the model is installed, builds the AI moon and checks its facts, the 16-bit depth download and accessibility.
- **Moon sample** (`make depth-benchmark`; the true heights are known). On the sunlit disc, AI depth ranks the heights at Spearman ρ = 0.94, with 8.7% aligned RMS error. Photo-mode brightness scores ρ = −0.16 and 21.8%. The full table and its limits are in the [relief guide](relief.md#measured-on-the-moon-sample).
- **Runtime:** OpenCV's DNN module could not load the model, because it has dynamic input shapes, so ONNX Runtime 1.32.0 was added. Inference took 0.4–0.7 s at 728 × 518, and a full 100 mm build took about 2.3 s.

Nothing was printed, and no real photographs were scored; the benchmark is one synthetic scene.

## Elevation maps at true scale — November 14, 2026

**Picture type: Elevation map** builds reliefs from single-band TIFF or PNG heights, such as NASA's [CGI Moon Kit](https://svs.gsfc.nasa.gov/4720) maps. Heights are converted to millimetres at the model's true scale, then multiplied by a chosen exaggeration. A generated float-kilometre moon elevation map, from the same features as the moon albedo map, is the sample.

- **Python:** **1,365 tests** passed (50 in `tests/test_relief.py`, 8 of them for elevation maps). `make lint` passed.
- **Browser:** all **80 Chrome scenarios** passed against a dedicated server, in 6.9 minutes. A new elevation-globe scenario checks the true-scale arithmetic shown to the user (0.339 mm × 12 = 4.07 mm), the hidden tone controls, and the server's "Use at most …×" refusal.
- **Flat true scale:** a 1 km hill on a 10 km wide map printed 100 mm wide is 10 mm tall at 1× and 25 mm at 2.5×, within 0.1%. Thickest becomes Thinnest plus that height.
- **Units:** metre, kilometre and NASA-style unsigned half-metre (+20,000 offset) encodings of the same terrain give the same relief within 0.1%.
- **Bad data:** NaN and −3.4×10³⁸ fill values are replaced by the median height and counted, and signed 16-bit heights keep their sign. Colour, JPEG, out-of-range exaggeration, negligible relief and lithophane mode are refused with explanations.
- **Sphere true scale:** a 5 km cap on a 100 mm Moon (1,737.4 km radius) at 10× stands 1.439 mm proud of the far side's surface in the exported STL, as predicted (within 2%).
- **Sample:** the generator reproduces all four committed samples pixel for pixel. The elevation sample builds a closed globe (Euler characteristic 2) with 11.79 km of relief.

The NASA facts in the guide (formats, units, sizes and credit line) come from NASA's page, read on November 14, 2026. No NASA file was downloaded or tested. Nothing was printed.

## Spheres and moon lamps — November 14, 2026

**Shape: Sphere** wraps a 2:1 equirectangular picture around a hollow ball, as a lithophane lamp or a relief globe. It has a flat base ring around a light opening, and a Blender scene built with Geometry Nodes. A generated, seamless moon map is the sample.

- **Python:** **1,356 tests** passed, 43 of them in `tests/test_relief.py`. `make lint` passed Ruff and Prettier.
- **Browser:** all **79 Chrome scenarios** passed against a dedicated server, in 6.7 minutes. They include a new moon-lamp scenario that checks the sphere's facts, downloads and impossible-size messages.
- **Geometry:**
  - The inner sphere's opening has the requested diameter, and both cuts lie in one plane.
  - Every sphere is closed, with Euler characteristic 2. Its divergence volume agrees about the sphere's centre and the bed origin to 1e-9.
  - The flat ring rests at Z zero between the opening radius and the outer cut radius, and no vertex lies outside the outer radius.
  - A constant-thickness shell matches the closed-form cap-and-cone volume to 0.5%, and its triangle mesh is within 0.5% of the smooth solid.
- **Sampling and filtering:**
  - Equirectangular sampling reproduces a cosine field to within 0.01 across the 0/360° seam.
  - The pole collapses to one value.
  - The spherical nozzle filter leaves constants unchanged and spreads a seam ridge symmetrically.
- **Blender 5.3.0 (headless):**
  - The Geometry Nodes scene exports the same 496,080 triangles as the workbench STL, in the same order. Each triangle matches within 7.6 µm, the limit of float32 precision.
  - Diagonal ties are now broken on the integer 16-bit levels in both programs, for flat reliefs too. Before that fix, float rounding had split a few collar cells along different diagonals.
- **Lamp render:** a Cycles render of a uniform 60 mm lamp lit from inside matched Beer–Lambert through a shell, exp(−μ(√(R_out² − ρ²) − √(R_in² − ρ²))):

  | ρ (mm) | Rendered | Predicted |
  | --- | --- | --- |
  | 0 | 0.1188 | 0.1188 |
  | 10.8 | 0.0988 | 0.0994 |
  | 18.9 | 0.0558 | 0.0559 |

  The test tolerance is 4%.

Nothing was printed. Overhang figures are geometric; support needs depend on the printer and slicer.

## Moon depth-map sample — November 14, 2026

The relief studio has a second sample: the true 16-bit height of the generated moon. A new script, `scripts/generate_relief_samples.py`, produces both samples from one seeded crater list.

- `tests/test_relief.py` (33 tests) passed. One new test regenerates both samples and checks them pixel for pixel against the committed files; the existing photo is reproduced unchanged.
- The other new test builds the depth sample at 100 mm wide with Thickest 34.6 mm. Median heights over thin rings match a 30 mm sphere, z = √(R² − r²), within 0.6 mm (the measured error is under 0.1 mm at r = 0, 10, 20, 25 and 28 mm). The surrounding base stays flat.
- The four relief browser scenarios passed, including one that loads the depth sample and checks the 31.6 mm overall thickness and the settings it applies. `make lint` passed.
- The built dome's volume, 67,779 mm³, is 0.22 % below an ideal hemisphere plus base (67,926 mm³); the craters remove about 146 mm³.

Nothing was printed.

## Relief and lithophane studio with Blender handoff — November 14, 2026

A second tool at `/#relief` turns a picture into a relief or a backlit lithophane. It exports STL, 3MF, a 16-bit height map, a settings recipe, a Blender ZIP and, for lithophanes, a calibration wedge. It can also open the scene in an installed Blender. See the [relief guide](relief.md).

- **Python:** **1,342 tests** passed on the branch rebased onto `main` at `903f76e` (the 1,311 existing plus 31 in `tests/test_relief.py`), with no failures or skips. The run took 7.4 minutes. `make lint` passed Ruff and Prettier.
- **Browser:** the production typecheck/build and all **77 Chrome browser scenarios** passed against a dedicated server (74 existing plus 3 relief scenarios), in 6.9 minutes.
  - Earlier full runs, before the rebase, failed intermittently. The cause was the last relief scenario ending while the workbench's own sample trace still held the server's single trace slot. That scenario now waits for the workbench to finish and clears its exports.
  - The unchanged pre-rebase base commit passed its 39 scenarios under the same machine load.
- **Uploads:** relief uploads use the workbench's decoders, formats (PNG, JPEG, WebP, HEIC, AVIF) and 32 MiB limit. 16-bit grayscale PNGs keep full depth.
- **Colour science and optics:**
  - The sRGB transfer function, luminance and CIE L* match published reference values.
  - The Beer–Lambert inversion round-trips to 1e-12 relative.
  - A least-squares fit recovers a synthetic 0.62 mm half-value thickness exactly from linear readings, and within 3% from rounded 8-bit camera values.
- **Geometry:**
  - Every generated surface and the step wedge is closed and consistently oriented.
  - Every one has Euler characteristic 2 (genus 0) and nondegenerate triangles.
  - The divergence-theorem volume agrees to 1e-12 relative with an independent projected-area × mean-height sum, and a flat field reproduces its box volume.
  - 16-bit depth-map input is sampled to better than a quarter of an 8-bit step.
- **Blender 5.3.0 (installed through Snap):**
  - Headless Blender ran the exported script with no project values in it.
  - The Displace-modifier result had the same vertex and triangle counts as the workbench STL, volume within 1e-6 relative, and bounds within 0.1 µm. Its unique vertex positions matched to the STL's float precision.
  - A Cycles render of the lithophane scene correlated above 0.98 with the Beer–Lambert transmission map, with a median ratio within 3% of 1. During development the measured values were r = 0.993 and ratio 0.997.
- **Launcher:**
  - Mocked-process tests covered the fixed argument list without a shell, the static script bytes, rejection of unexpected ZIP members, same-origin loopback and opt-in requirements, and refusal of a command-line value for `PICAD_BLENDER`.
  - In one manual check, **Open in Blender** started the installed Blender with the retained scene. The scene was not inspected in that window.

These runs used Python 3.12.3, Node.js 22.13.1, Google Chrome 157.0.8103.78 and Blender 5.3.0, on a workstation under heavy unrelated load (load average 9–17). The sample is generated imagery. No relief, lithophane or wedge was printed, and the default half-value thickness is a placeholder rather than a measured filament property. Blender versions older than 5.3 were not tested.

## Same-image alternatives, unchanged recovery miss — November 14, 2026 UTC

Research `44ad56c` freezes 144 inputs. Repaired selected controls pass
**1,417 tests and 33 subtests**, with three malformed predecessor nodes
independently replaced. Its first actual diagnostic retains all 24 cases and
17 saved fits, qualifies four, and finds **168 new compatible tuples**, exit 0.
A minor-case pair gives a conditional image-only fraction error lower bound
of about 0.003991449 for the fixed numerical operator/domain. This does not
enclose all compatible geometry, resolve middle PNG or bound physical error.
Original full recovery remains **11/12 matched passes, exit 1**.
[Method](finite-acquisition-codecell-probe.md) ·
[first controls, complete result and saved audits](validation/finite-acquisition-codecell-result.md) ·
[current documentation review](validation/documentation-codecell-result.md).
This documentation update runs no new scientific model or recovery study.

Use the [documentation index](README.md) to find a guide and the revision-bound
record below to assess its evidence. This page separates local checks, hosted
CI, library releases and physical qualification. Older sections retain their
original counts and environment; they are not later retests.

## Live restoration: exact image, remaining geometry miss — November 14, 2026 UTC

The [restoration documentation review](validation/documentation-restoration-result.md)
records research `e677039`, its 131-input freeze and the first fresh full
24-case result: **11/12 matched passes, exit 1**. V1's first suite failed on
a malformed optical-anchor fixture (1,138 passes, one failure, 33 subtests).
All v1 inputs stay frozen. The separately admitted equivalent replacement
passes with the selected suite: **1,169 tests, one deselected predecessor
node and 33 passing subtests**. Only then was the first full study run.

Middle PNG reaches zero cost on 135 training samples, zero residual on 34
conditional reserved samples, and exact 169-pixel output equality. Its
fraction error **0.00320694906346225 > 0.002** remains the failed target.
All 24 original identities, adverse cases, limits, search completion and
ties are retained. [Current method](finite-acquisition-restoration-result.md) ·
[complete result, first attempts and audit limits](validation/finite-acquisition-restoration-result.md).
This documentation update makes no new scientific or application run.

## One observed-defect correction: zero training cost — November 14, 2026

The [preceding documentation review](validation/documentation-defect-corrector.md)
starts from main `9d15a1e`, after PR #121 merged. Separate research `d986f1f`
freezes 116 governing inputs before the first **220 selected tests pass**.
The first actual pair reproduces the accepted incumbent exactly, then reduces
cost **0.302031169350812 to 0.0** on all 135 supplied synthetic PNG training
samples. Only source 62 changes code (93 to 92); no other code changes.
One Gram solve and one nearest tuple are retained, with all five local gates
passing. Status `literal_training_improvement`, terminal exit 0, no protocol
failure. [Method](finite-acquisition-defect-corrector.md) ·
[complete result and evidence](validation/finite-acquisition-defect-corrector.md).

The prospective total 218 was an addition mistake: 58 new + 162 unchanged
predecessor cases = 220. Its original note is preserved. Full recovery and
reserved scoring were not rerun. Original failed protocols, prior negative
literal result, main runtime, camera and physical qualification remain distinct.

## Actual paired PNG cost: candidate rejected — November 13, 2026

The [preceding documentation review](validation/documentation-inward-literal.md)
starts from main `5aaf701`, after PR #120 merged. Separate research `98fb1ae`
freezes 112 governing inputs before 162 selected controls pass. The first
actual pair reproduces the saved incumbent on all nine qualification checks
but increases training cost **0.302031169350812 to 0.40923713513984694**.
The predetermined candidate is rejected: `complete_no_improvement`, exit 1,
with no protocol failure. Source 62 reaches target code 92; collateral 33
changes protected code 106 to 105. A saved-only mathematical audit passes
841 checks. See [the method](finite-acquisition-inward-literal.md) and
[complete first result and evidence](validation/finite-acquisition-inward-literal.md).

This is two actual forwards under the original training-only inputs and caps,
not a new full recovery study. The earlier local representation result,
negative census, first failures and failed 11/12 recovery remain unchanged.
No main runtime, UI, independent forward model or physical result is added.

## Inward-margin representation result — November 13, 2026

The [preceding documentation review](validation/documentation-inward-margin.md)
starts from main `47b02ad`, after PRs #117, #118 and #119 merged. Separately frozen
research `66df525`, with 108 governing inputs, passes **103 selected controls**.
Its first saved-only construction and new census pass **all five gates at
all 128 corners**, with zero arithmetic unknowns and zero model, QP or literal
PNG calls. An independent saved-only audit passes **8,030 checks**, retaining
two earlier auditor schema failures.

The original 0/128 census and failed 11/12 full recovery remain unchanged.
This proves represented feasibility for the supplied local surrogate, with
no actual-cost, nonlinear-code, fitter-integration or physical qualification.
See [the method](finite-acquisition-inward-margin.md) and
[complete outcome and evidence inventory](validation/finite-acquisition-inward-margin.md).

## Active-face recovery and physical-rounding diagnosis — November 13, 2026

The [preceding documentation review](validation/documentation-physical-rounding.md)
starts from main `e56c478`, after PR #116 merged. The separate research source
`c1a9330` passes its corrected selection of **821 tests and 33 subtests**, then
completes the unchanged original 24-case recovery protocol at **11/12 matched
passes, exit 1**. The first expectation failure remains preserved below.

The saved-only diagnostic at `b649ea3` passes **49 controls**, independently
verifies one rational local optimum and checks **128 adjacent physical
candidates: zero accepted, zero arithmetic unknowns**, exit 1. Every corner
passes physical bounds and the arithmetic floor but fails source membership.
See the [method and future obligations](finite-acquisition-physical-rounding.md)
and [complete results, all 24 rows and evidence bindings](validation/finite-acquisition-physical-rounding.md).
No new model or literal PNG evaluation follows from that census, and it does
not establish global floating-point infeasibility or physical acceptance.

## First exact active-face software controls — November 13, 2026

The [then-current documentation review](validation/documentation-protected-active.md)
starts from main `bb21f95`, after PR #115 merged. Separate local source
`1dade8a` records **820 passes, one failure and 33 passing subtests**, exit 1.
The [method](finite-acquisition-protected-active.md) and
[unaltered first outcome](validation/finite-acquisition-protected-active.md)
distinguish a test's 15-versus-16-row accounting error from a recovery result.
Its proposed expectation-only correction is unadmitted and unrun. No full
active-method recovery study has run, and all earlier failures remain retained.

## First protected-source-bin software controls — November 13, 2026

The [preceding documentation review](validation/documentation-protected-controls.md)
starts from main `b259774`, after PRs #113 and #114 merged. The separate local
[protected-source-bin proposal](finite-acquisition-protected.md) fails eight
first software checks, with 752 passes and 33 passing subtests, exit 1.
Seven known-feasible projections reach the fixed limit and one overflow warning
escapes numerical-error handling. Its full recovery study has not run.
The [unaltered first records](validation/finite-acquisition-protected.md)
preserve that result without changing earlier targets or outcomes.

## Completed coupled and source-event research — November 13, 2026

The [preceding documentation review](validation/documentation-executed-recovery.md)
starts from main `20cc57c`, after PR #112 merged. The local
[coupled and source-event studies](validation/finite-acquisition-continuations.md)
each finish at 11/12 matched passes; both full 24-case protocols exit 1.
Their software suites pass 548 tests/nine subtests and 653 tests/21 subtests.
The [saved-only audits](finite-acquisition-saved-audit.md) retain 28 historical
precision unknowns and the first failed coupled audit. Its separately frozen
correction passes 54 tests/12 subtests and all 1,191,323 implemented checks.
That consistency result covers coupled-v1 records, not the event-phase ledger,
forward-model accuracy, the workbench UI or physical CAD acceptance.

## Coupled-research authoring documentation — November 13, 2026

The [current review](validation/documentation-coupled-state.md) starts from main
`6bb959c`, after PR #111 merged. The [coupled proposal](finite-acquisition-coupled.md)
and [paired saved-audit plan](finite-acquisition-saved-audit.md) are authored but
unexecuted. No prospective test count or expected audit status is an observed
result. Local archive member hashes/sizes have been read back successfully;
these packaging checks do not extend the earlier 4/12 or 9/12 recovery results.
The main runtime, complete historical studies and first failures remain unchanged.

## Local acquisition recovery and documentation snapshot — November 13, 2026

The [preceding documentation review](validation/documentation-recovery-state.md)
uses merged main `e0b16e0`, including documentation PR #110. It distinguishes
that runtime from a separately frozen local research candidate. The
[complete reported recovery outcome](validation/finite-acquisition-recovery.md)
retains both 24-case protocols: 4/12 matched passes originally, then 9/12
with a budget-shared smooth proposal before literal rounded fitting. Both exit 1;
the three remaining failures are PNG cases. All 459 focused candidate tests pass.

The saved-data audit of the original run also exits 1, with 14 reference
area-order checks not recoverable from rounded saved coverage. The linked record
includes unmodified report/log extracts and the static source explanation,
without claiming an independently reproduced forward result or including the
candidate's runtime/full raw-data archive. No new numerical study or application,
browser, installed-tool or physical qualification is performed for this docs pass.

## Documentation audit after PR #109 merged — November 13, 2026

The [current review](validation/documentation-main109-state.md) audits all
workbench and companion-library Markdown against main `a6990c9`, which includes
PR #109. It refreshes the source and hosted-check snapshot and brings current
capabilities and remaining work ahead of historical snapshots. The preceding
98-document review below remains a dated result on its original base.

Documentation checks validate navigation, commands and recorded claims. They do
not rerun historical numerical studies or establish a later application/browser,
installed-tool or physical result.

## Documentation alignment with merged PRs #105, #107 and #108 — November 13, 2026

The [preceding documentation review](validation/documentation-cell-state.md)
uses main `aa15903c0c3e2415fa5751446c7b871d4d1110cb`. It updates branch
inclusion, two-direction edge-width guidance, developer API shapes/resources,
and the remaining recovery requirements. The README now puts startup ahead of
detailed research. Frozen plans, archived outcomes and generated library
products retain their original bytes and evidence scope.

These documentation checks do not extend earlier numerical or application
results to this revision. The new small sensitivity example demonstrates
calling the supplied-model APIs, without inverse fitting or physical validation.

## Unrounded cell sensitivities — November 13, 2026

The [first frozen qualification](validation/finite-cell-sensitivity.md) passes
259 focused tests and 33 prescribed study rows. It checks five unrounded area
columns and separate signed linear propagation. Across 58 calls, 7,823 cell
Jacobians resolve; two nondifferentiable, two endpoint and four budget-unknown
cells remain explicit. This is derivative evidence, without geometry recovery.
The full report, source ZIP and saved-only audits remain in the
[portable archive](../studies/fixtures/finite-cell-sensitivity-v1/README.md),
with the original plan wording and incomplete complement-reference retention
documented as limitations.

## Independent source-cell acquisition mean — November 13, 2026

The subsequent [documentation review](validation/documentation-mean-state.md)
checks navigation, the executable example and API/source consistency without
rerunning or relabeling the numerical qualification below.

The [complete comparison](validation/finite-acquisition-mean.md) retains all 128
new forward means across 16 saved synthetic scenes/32 output records. Analytic-D
query discrepancies are at most `7.6294e-5` unquantized and `3.0518e-5` encoded
intensity levels, with zero changed encoding codes. All 56,448 residuals and
768 stage arrays are archived. This is supplied-model agreement, without fitting
or recovering geometry.

The original focused run's 12 failures, first mathematical audit's 32 scalar
mismatches and a general workspace undercount remain explicit. The full suite
passes 1,173 tests at numerical source `521c318`; the later workspace-only
correction passes 145 focused tests and a 22-check source-equivalence audit.
Independent saved-data checks and portable review remain separate from software,
hosted, camera and physical acceptance. See the
[182-artifact workflow](../studies/fixtures/finite-acquisition-mean-v1/README.md).

## Acquisition evidence and documentation refresh — November 13, 2026

The publication base is main `68a67e766956ac41a3b73ae73d4ac553ef47db26`,
including PR #103's soft-shadow model. The new
[acquisition-operator record](validation/finite-acquisition-operator.md)
preserves a separate earlier source-bound experiment: 16 scenes, 32 output-scale
records and 128 Gaussian/stage comparisons. Moment matching leaves 9/32
unquantized and 16/32 PNG cells incompatible, with one PNG inconclusive.
The complete 123-artifact archive includes all 87 recorded source/input files.

The original bootstrap exit 1 and continuation's 320 raw serialization failures
remain explicit. Independent math checks pass 148,471 comparisons; the UX audit
retains 320 raw-contract failures among 33,100 checks. The portable artifact audit
passes 1,294 binding checks and deliberately exits 1 for the raw scalar contract.
Saved-only normalization changes none of the 128 categories. Neither this study
nor its saved review retests the newer shadow-lighting pipeline or establishes
geometry recovery, camera accuracy or physical print acceptance.

See [source scope](project-status.md) and the
[portable archive workflow](../studies/fixtures/finite-acquisition-operator-v1/README.md).
The [documentation review](validation/documentation-acquisition-state.md)
records coverage and saved-only verification.
The documentation refresh preserves earlier dated software/browser/CI results
as historical records; those are not new runs on this candidate.

## Earlier candidate evidence — November 12, 2026

The [experimental normal-angle derivative](validation/finite-normal-derivative.md)
passes the application build and 1,037 Python tests. Its complete 337-scene
qualification retains **exit 1**: 3,885 resolved comparisons, one panel-budget
unknown, 3,886 converged independent oracles and 36 passing positive-area checks.
One resolved compressed-map discrepancy also exceeds the candidate error estimate;
the frozen relative comparison pass does not prove the requested absolute accuracy.
These limits remain explicit, with no automatic trace or fitter adoption.


The [affine finite-material candidate](validation/finite-affine-batch.md)
passes **943 local Python tests**, production build and lint on the combined
main-based source. Its fixed experiment passes all 28 numerical/resource
controls and preserves all 36 archived rows, prior target passes and completion
flags. Across three predeclared 40-training-pixel datasets, complete-fit paired
medians improve by a geometric mean of **3.84×**; mean evaluation improves
10.13×. All warmups, timings, full fit outputs and adverse cases remain in a
lossless archive. These developer API results do not change automatic tracing
or qualify physical accuracy, interactive latency or installed behavior.

The [measured-ring observation bridge](validation/finite-photo-intensity-v2.md)
at PR #91 source `6539905` passes **899 local Python tests**, with build and lint
checks. It adds an
immutable Python preparation operator and a paired saved-field experiment;
automatic tracing remains unchanged. Its evidence is separate from the
preceding finite-material result below.

The new [finite-material centre inverse](validation/finite-free-centre.md)
passes 862 Python tests and all 12 matched conditional recovery targets. Its
24-row experiment retains a failed planned aperture-order check, supplemented
by a separately bound higher-order audit. The [moment-field study](validation/finite-moment-photo.md)
retains a missed nominal target and background-sensitive or incompatible
covariance proposals. These developer models do not change automatic tracing
or establish physical-camera accuracy.

The [PR #95 documentation review](validation/documentation-pr95-state.md)
covers published draft PR #95, source/CI status, user guides, API contracts,
saved-review commands and the companion library. It includes the derived
finite-chord proposal with numerical qualification still pending. The
[preceding review](validation/documentation-pr93-state.md) covers PR #93 and
its then-proposed next diagnostic. The later
[residual-study record](validation/finite-residual-information.md) adds the
completed failed replay and its own documentation checks.
The [preceding affine review](validation/documentation-affine-state.md)
retains its original checks. The preceding
[PR #91 review](validation/documentation-pr91-state.md) covers integrated main
`ec41b0c`, including PR #85's shadow-harmonic change. The 899-test result above
predates that combined source; the new 943-test candidate interval includes it.
Documentation checks cover executable examples, command help and navigation.
The
[PR #88 review](validation/documentation-pr88-state.md) retains its earlier
scope. Neither documentation review reruns or replaces the geometry/browser
results below; [current main and dependency states](project-status.md) have a
separate timestamped snapshot.

The [residual-information replay](validation/finite-residual-information.md)
retains its **failed protocol**: 12 rows, ten unknown normal columns, two upstream
refusals and unchanged old flags. Ten fixed-normal bounded steps satisfy local
linearity; the independent saved-data audit passes 9,683 checks. Separate
post-hoc rotation arithmetic motivates the next independent derivative test.
No original target miss is relabeled, and no inverse fit or performance benchmark
is repeated.

The preceding [circle-consistent join candidate](validation/directional-free-arcs.md)
builds on PR #84. It tests the circle represented by actual emitted geometry,
retains the six failed analytic baseline cases and replays independent geometric,
search and finite-source controls. Its separate prospective directional free-arc
comparison keeps matched-model recovery, weak-support alternatives and adverse
material/threshold/point perturbations distinct. The new conditional disk fit
and higher-order series remain study-only.

### Preceding blur-frame evidence

The preceding [blur-frame transport candidate](validation/curve-blur-frames.md)
builds on PR #83. Its predeclared experiment separates known uniform coordinate
transport from finite-shape approximation error and mixed support. It retains
the failed integration and cleanup probes; no proximity result is treated as a
physical size guarantee. The canonical study passes **46 rows and 200 checks**;
the full local regression passes **725 Python tests** with runtime warnings
treated as errors. Source bindings and the separately checked CI-only main
integration are recorded in that candidate's own evidence record. Both focused
sheet-reference browser scenarios pass after that integration; this is a new
two-scenario result, separate from earlier 74-scenario suites.

### Preceding covariance-corner evidence

The preceding [covariance-corner implementation](validation/anisotropic-corners.md)
uses the full rectified covariance for supported nonparallel fillets, transports
known uniform thickness scales and retains an outline when inference remains
unresolved, with a separately checked geometric approximation for an invalid
corrected source ring. Its 16-case fixed study and 54 new tests retain
separate mathematical and integration scopes. The final run passes **687 Python
tests** and **two focused sheet-reference browser scenarios** with frozen source
and built bytes unchanged; the source-bound record also retains the first failed
integration run. None is a physical-camera qualification.

### Preceding rank and documentation evidence

The preceding documentation review covers source `185d682`, the open draft
[rank repair PR #78](https://github.com/bartytime4life/Pictures-to-3D-CAD-Models/pull/78)
based exactly on `main` at `f1679bb` after PRs #76/#77. Its
[separate record](validation/directional-blur-rank.md) reports **633 local Python
tests**, zero failures/errors/skips, a successful build, 76 focused checks and
unchanged frozen source/bundle bytes. It adds no new browser or physical-camera
result. The [source-scope guide](project-status.md) distinguishes that candidate
from the separate research lineage and its larger suite.

The [preceding documentation review](validation/documentation-main77-state.md)
checks commands, navigation and model-stage wording without changing executable
source or rerunning those geometry/browser studies.

### Earlier revision-bound summaries

The [radial inverse and independent-renderer candidate](validation/radial-inverse.md)
after integration of `main` at `5c07d0f` passed **623 Python tests**, including 30
new lens checks, and **74 browser scenarios** against its local CAD service.
It restricts inversion to the central camera branch and
adds separately implemented synthetic lens calculations. Higher-order lens
stress cases retain nonzero reserved-dimension errors. The separate
[30-case directional-spread study](validation/directional-spread-qualification.md)
found missed directional cases and unknown outcomes; no production warning or
anisotropic correction was added in that earlier phase. Main later gained the
PR #77 path, and the reviewed draft adds its rank guard. The [documentation follow-up](validation/documentation-review-2026-11-12.md#model-checks-follow-up)
records its browser and documentation checks separately.

The [initial-fit support repair](validation/fit-support.md) adds enclosed-center
and complete assembled-boundary checks while retaining separate coarse coverage
and subpixel measurements. Integration with the merged wall/height changes passed
**529 Python tests and 74 browser scenarios**; the later complete run including
PR #43 passed **579 Python tests**. Its record separates these completed
runs from earlier development and source-substitution controls. This
does not establish final forward-model adequacy or physical accuracy.

The [November 12 documentation review](validation/documentation-review-2026-11-12.md)
covers the complete documentation set against `main` at `eec45d0`, then the
merged PR #43 at `d6a657f` and the initial-fit support candidate. It includes
the merged wall/height behavior, current benchmark schema and
retains separate records for documentation checks, code/browser tests and
research that has not entered the production pipeline.

The earlier scientific documentation follow-up reviewed `main` at
`5588a523c70e1797341329e54d056c161d0361ad`, after PR #39. Its
[scientific model review](validation/scientific-model-review.md) records new
counterexamples and documentation checks, without changing runtime behavior or
claiming the proposed fixes are implemented.

The earlier documentation refresh initially reviewed `main` at
`76f03fce60c2a9193501e73f3e4d4ad85bbcf554` after PR #36, then incorporated
PR #37's shadow correction at `567b5bdd36cbc2ab6b666b9514c84e7764a07445`.
It changes guides relative to that integrated baseline, not runtime behavior.

| Evidence | Revision and result | Scope |
| --- | --- | --- |
| Affine finite-material evaluation | [943 local Python tests and complete comparison](validation/finite-affine-batch.md); frozen plan/runner and software hashes | 28 numerical/resource controls; all 36 archived rows retained; 10.13× mean and 3.84× actual-fit speedups on fixed workloads; no automatic tracing, new browser or physical qualification |
| Finite-material centre/radius inverse and observed-field diagnostics | PR #88 (`ed39d2c`); [complete record](validation/finite-free-centre.md), [moment record](validation/finite-moment-photo.md) | 862 local Python tests; 12 matched recovery targets pass, planned aperture-order and captured-field failures retained; no automatic tracing, new browser run or physical qualification |
| Circle-consistent fitted joins and partial-arc research | Candidate based on PR #84 (`123160e`); [current complete record](validation/directional-free-arcs.md) | Actual fit/assembly/native-export representation; independent cycle controls and separately declared conditional forward-model comparison; physical accuracy remains unqualified |
| Blur-frame transport | Candidate based on PR #83 (`48e4bb5`), integrating main `cad695f`; [725 Python tests, two focused browser scenarios and complete fixed experiment](validation/curve-blur-frames.md) | Stored radius/center and point-map equivariance; retained finite-source biases and negative controls; no calibrated uncertainty or physical-camera qualification |
| Covariance-aware nonparallel corners | Candidate based on PR #81 (`60732a7`); [687 Python tests, two focused browser scenarios and complete study](validation/anisotropic-corners.md) | Fixed 16-case conditional experiment, thickness-frame controls and bounded line-only recovery; first failed integration retained; no physical-camera qualification |
| Directional covariance rank guard | Draft PR #78, source `185d682`: [633 local Python tests](validation/directional-blur-rank.md), build and 76 focused checks | Actual sampled Gaussian-step rank counterexample; no new whole-photo, browser or physical-accuracy claim |
| Recorded directional-blur checks | Branch `claude/directional-blur`, on the slot end-cap commit and `main` at `485da7e` (after #47): **627 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#a-blur-that-differs-by-direction--november-12-2026) | Local result; synthetic photos including the directional-spread qualification's kinds of case, and exact blurred holes; supersedes that record's "no production correction" |
| Contact-shadow observability study | Branch `claude/contact-shadow-limits` on `main` at `70055dc`, documentation only, as recorded [below](#contact-shadows-beside-an-edge--november-13-2026) | Exactly rendered scenes; an unobservable kernel radius, a closer-fit study and a profile-shape fit, none adopted; capture guidance |
| Recorded luma-rebuild checks | Branch `claude/jpeg-luma`, on `main` at `10ce436` (after #150): **1392 Python tests**, **83 browser scenarios**, Ruff passed, as recorded [below](#a-coloured-parts-edges-rebuilt-from-a-jpegs-luma--november-15-2026) | Local result; exactly blurred plates and rendered photos in four colours, with and without a shadow, at three blurs; grey and tinted parts unchanged; HEIC, WebP, AVIF and thick parts not rebuilt in that change (HEIC and WebP followed in #152 and #153) |
| JPEG colour study | Branch `claude/jpeg-edge` on `main` at `5a222b0` (after #145), documentation only, as recorded [below](#jpegs-colour-at-half-resolution--november-14-2026) | Exactly blurred plates saved as PNG and JPEG, six colour pairs, two blurs, with and without noise and shadow; rendered photos JPEG against PNG; two corrections tried, neither adopted |
| Recorded carried-blur checks | Branch `claude/perspective-blur`, on `main` at `ab2f74b` (after #144): **1393 Python tests**, **81 browser scenarios**, Ruff passed, as recorded [below](#the-photos-blur-carried-across-the-sheet--november-14-2026) | Local result; rendered photos saved as JPEG and as PNG, ring and direction widths, the documented tables, rectangles and seeds; JPEG photos under a directional blur read worse; carrying the blur into the shadow model not adopted |
| Recorded measured-tail checks | Branch `claude/blur-shape`, on `main` at `7e0a1dd` (after #140): **1359 Python tests**, **79 browser scenarios**, Ruff passed, as recorded [below](#the-blurs-shape-in-the-steps-tail--november-14-2026) | Local result; exactly blurred plates under disks and a streak, rendered plates under four kernels, the documented tables, rectangles and noise seeds; JPEG photos read about 1–2 µm into the part |
| Recorded glare-removal checks | Branch `claude/glare-correction`, on `main` at `51c1816` (after #125): **1311 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#veiling-glare-taken-out--november-14-2026) | Local result; rendered photos with veiling glare of two shapes, exact discs; glare-free photos unchanged |
| Recorded optical-effects checks | Branch `claude/optical-effects`, on the second-pass start commit (`main` at `e29b560`, after #122): **1309 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#real-cameras-optical-effects--november-14-2026) | Local result; rendered photos with veiling glare, lateral chromatic aberration and sharpening, exact 1-D edges; sharpening and glare not corrected |
| Recorded second-pass start checks | Branch `claude/second-pass-start`, on `main` at `e29b560` (after #122) and the snapping-axis commit: **1304 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#where-the-second-pass-starts--november-13-2026) | Local result; exactly blurred plates and exactly rendered scenes, the documented tables, rectangles, plates and noise seeds; contact shadows and non-Gaussian blurs read worse, three limits re-set from new and planted-fault figures |
| Recorded snapping-axis checks | Branch `claude/snap-dominant-axis`, on `main` at `e29b560` (after #122): **1304 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#snappings-dominant-axis--november-13-2026) | Local result; synthetic line sets and rendered triangles; shapes whose lines share one family snap as before |
| Recorded renderer channel-noise checks | Branch `claude/renderer-channel-noise`, on `main` at `e56c478` (after #116): **1302 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#independent-colour-noise-in-the-test-renderer--november-13-2026) | Test renderer only; the documented tables, rectangles, plates and noise seeds re-measured; three regression limits re-set from new and planted-fault figures |
| Recorded shadow-free blur checks | Branch `claude/shadow-free-blur`, on `main` at `81248a7` (after #113): **1302 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#the-blur-beside-a-shadow--november-13-2026) | Local result; synthetic photos with five shapes of shadow, exactly rendered scenes, the documented tables and noise seeds; parts traced with a thickness keep the shadowed width; second-pass re-centring not adopted |
| Recorded two-way blur checks | Branch `claude/rect-regression`, on `main` at `f2e0fd6` (after #104): **1041 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#two-way-parts-under-a-directional-blur--november-13-2026) | Local result; synthetic sharp-cornered rectangles, the documented tables and noise seeds; corners and curves of two-way parts keep one width |
| Recorded shadow-harmonic checks | Branch `claude/shadow-blur`, on `main` at `f1679bb` (after #77): **629 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#a-shadows-push-on-a-holes-centre--november-12-2026) | Local result; synthetic photos with a soft shadow and wide or directional blur, with noise seeds; slot and outline under those photos not corrected |
| Recorded paper-light checks | Branch `claude/shadow-light`, on `main` at `1d32c43` (after #92): **903 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#the-papers-light-as-a-fitted-shadow--november-13-2026) | Local result; synthetic photos and exactly rendered scenes with five shapes of shadow, six noise seeds; contact shadows corrected in part, sharp-edged shadows left to the line |
| Recorded slot end-cap checks | Branch `claude/slot-caps`, on `main` at `5c07d0f` (after #46): **594 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#slot-end-caps-placed-with-their-radius-fixed--november-11-2026) | Local result; synthetic photos and outlines; one tone-curve finding not adopted |
| Weak-edge error recovery | PR #45, merged in `4e607d9`; [record](validation/contrast-recovery.md): **583 Python tests** at its PR #44 integration | Four original failures now recover or give actionable 422 guidance; thresholds and fallback policy retained |
| Constrained fillet sectors | PR #46, merged in `5c07d0f`; [record](validation/fillet-sweep.md): **589 Python tests** at its PR #44 integration | Six failing original controls, genuine major arcs and exact STEP/DXF checks; scalar blur-model mismatch remains |
| Radial inverse and independent simulation | [Domain and checks](validation/radial-inverse.md), candidate integrated with main `5c07d0f`: **623 Python tests**, **74 browser scenarios**; the separate earlier phase passed 609/74 | Decimal numerical oracles, independent lens code and source-bound higher-order mismatch examples; no physical camera qualification |
| Directional-spread qualification | [Frozen 30-case record](validation/directional-spread-qualification.md), pinned `2d76aea`: 27 traces, 6 flags, 16 eligible-unflagged, 5 ineligible, 3 trace failures | Synthetic research, orientation counterexamples and unknown states; no production warning/correction or population-rate claim |
| Global benchmark correspondence | PR #43 merged at `d6a657f`; [candidate integration record](validation/benchmark-correspondence.md): **91 focused tests** and a fresh three-photo CLI example | Exact-cost matching oracles and coverage conservation; errors remain conditional, synthetic and separate from physical feature identity |
| Integrated initial-fit support | [Method and checks](validation/fit-support.md), `d6a657f` plus the support candidate: **579 Python tests**, build and lint passed; **74 browser scenarios** before the benchmark-only merge | Synthetic geometry, generated photos and explicit transport fixtures; API/frontend sources unchanged by that merge; no physical-accuracy claim |
| Earlier PR #44 documentation review | [Coverage and checks](validation/documentation-review-2026-11-12.md), integrated `d6a657f` plus the support candidate | Source consistency, local navigation and companion-library documentation at that revision; later model-check follow-ups retain separate evidence |
| Recorded camera-height checks | Branch `claude/camera-height`, on the narrow-wall commit: **508 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#camera-height-from-the-holes-roundness--november-11-2026) | Local result; synthetic photos and exact silhouettes |
| Recorded narrow-wall and blur-sampling checks | Branch `claude/narrow-walls` on `5588a52`: **505 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#near-frontal-wall-tone-and-cubic-blur-measurement--november-11-2026) | Local result; synthetic photos and exact profiles, including what got worse |
| Scientific documentation follow-up | [Findings and checks](validation/scientific-model-review.md), baseline `5588a52` | Circle fitting-stage and full-tracer directional-blur counterexamples, benchmark aggregation fixture, current guide corrections; not real-photo or physical qualification |
| Zero-blur fallback | PR #39, code `d02a593`; the existing targeted regression passed in this follow-up | One test of median-level fallback; not a new full Python/browser suite or measured low-contrast-photo validation |
| Recorded shadow-correction checks | `bbd665bec6c0d32b8ed950c69d2c102e5f7b00ce`: **501 Python tests**, **74 browser scenarios**, Ruff passed, as recorded [below](#edge-levels-follow-a-shadows-slope--november-11-2026) | Upstream local result, not rerun for this documentation change; synthetic photos, including the reported near-frontal regression |
| Earlier guided-workbench checks | Guided code `900999b119eb3688ed75ed4212902c185023454b`: **498 Python tests**, **74 frontend/browser tests**, build and lint passed | Real local CAD backend; synthetic inputs and explicit AI response fixtures; before PR #37 |
| Hosted guided-workbench CI | PR head `aa556cfc75c3fe23a3b68e12be8973bf88705d7a`: [Validate workbench run 88](https://github.com/bartytime4life/Pictures-to-3D-CAD-Models/actions/runs/43120297057) completed successfully | That exact revision, separate from later tracing and documentation CI |
| Interface review | [Guided-workbench audit](validation/guided-workbench.md) | Fresh desktop captures, phone reflow, input/settings/save recovery, reference-unit and AI-staleness regressions |
| Companion library release | [Revision 7 record](../reference-library/VERIFICATION.md), dated November 9 | Independent library checks and generated synthetic examples; not a new workbench run |
| Documentation refresh | [Coverage and checks](validation/documentation-refresh.md) | Guide/source consistency, local links and anchors, existing documentation tests and generated-output reproduction |

The local checks do not establish live-model quality, native slicer acceptance,
physical fit, manufacturing accuracy or complete accessibility conformance.
See the [engineering model](engineering-model.md) for qualification inputs.

Additional November 11 records below cover continuous-angle bed placement and
exact-corner fillet fitting on the local Linux workstation, plus the FreeCAD
import check, linear-light edge measurement, phone-photo decoding, photo
benchmark runner, SVG/PDF drawings, fillet-radius correction, arc-chord fit and
stub fix in managed cloud sessions. The [reference-sensitivity record](validation/reference-sensitivity.md)
covers the endpoint explorer. The original CAD release and optional Ollama
integration retain separate historical evidence. These records do not establish
that a newly created or published cloud task has been validated.

## A coloured part's edges rebuilt from an HEIC's or WebP's luma — November 15, 2026

Branch `claude/heic-luma`, on `main` at `1298bf2` (after #151). See [reference-sheet tracing](reference-sheet.md), §3 (**Rebuilt from the luma**) and Limits.

- **The change.** `heic.py`'s child process reports the chroma (420, 422, 444) and the nclx matrix_coefficients. `heic.decode` marks the image, with `chroma.luma_weights` of the matrix, and the luma rebuild of #151 uses that luma. The child must not load OpenCV: its 4 GB address-space limit then fails pi-heif's import. libheif reads matrix 2 (unspecified) as BT.601: a test image encoded with 2 decodes identically to one with 6, and 2 levels away from one with 1.
- **HEIC photos.** The rendered coloured photos were saved as PNG and encoded by pillow-heif 1.8.1 (x265) at quality 90, 4:2:0, matrix 6. Seeds 201–206, summed error, decoded → rebuilt (PNG):

  | Part | Overhead | Overhead, shadow | Tilted | Tilted, shadow |
  | --- | --- | --- | --- | --- |
  | Green on a grey card | 67.9 → 20.8 µm (27.4) | 83.5 → 26.6 µm (59.3) | 70.3 → 19.5 µm (23.2) | 92.4 → 22.9 µm (27.5) |
  | Orange on white | 32.0 → 21.8 µm (19.2) | 42.9 → 22.9 µm (25.6) | 29.0 → 16.0 µm (16.3) | 38.9 → 16.1 µm (19.6) |
  | Blue on white | 16.6 → 13.7 µm (13.4) | 19.6 → 15.3 µm (15.8) | 14.3 → 12.5 µm (13.0) | 16.8 → 14.4 µm (14.1) |

- **The matrix.** The green tilted photos encoded with matrix 1 (BT.709) read 20.8 and 23.5 µm rebuilt, 35.2 and 45.4 µm with JPEG's BT.601 luma, and 38.5 and 72.9 µm decoded.
- **Lossy WebP.** `tracing._lossy_webp` reads the RIFF chunks: VP8 is lossy, always 4:2:0 with BT.601's luma; VP8L is lossless. On the exact plates at quality 90, three draws, decoded → rebuilt against PNG: green on a grey card −0.040 → −0.003 px (1.6 px) and −0.014 → +0.003 px (3.9 px); orange −0.017 → −0.003 px and −0.007 → +0.005 px; blue −0.006 → −0.001 px and −0.001 → −0.001 px.
- **AVIF, tried and not marked** (2026-11-16). Its chroma and matrix can be read from its item properties: av1C's subsampling flags and the nclx colr box. But on the exact plates, saved by Pillow's AVIF encoder at quality 90, 4:2:0, three draws, the rebuild overcorrected. Green on a grey card went −0.034 → +0.008 px at 1.6 px and −0.003 → +0.022 px at 3.9 px; orange −0.012 → +0.001 px and +0.002 → +0.007 px; blue −0.001 → +0.002 px and +0.007 → +0.006 px. AV1's decoded colour is not the full-resolution luma plus blurred colour the rebuild assumes. The cause was not traced, and AVIF stays unmarked.
- **What is not covered.** One encoder: phones' HEIC encoders may filter colour differently.
- **Tests.** `test_the_luma_follows_the_photos_colour_matrix`: the mapping, and an exact plate through a simulated BT.709 4:2:0 codec, within 0.004 px with BT.709's luma and over 0.01 px off with BT.601's. `test_the_heic_decoder_reports_how_its_colour_is_stored`: the fixtures read 4:2:0 and BT.601. `test_the_decoder_notes_a_jpeg_whose_colour_is_at_half_resolution`: lossy WebP, with and without alpha, against lossless.
- **Checks run.** `pytest` with runtime warnings as errors: **1398 passed**, five skipped. Five Blender tests failed here as they do on `main`: the Blender snap could not start ("snap-confine is packaged without necessary permissions"). Ruff and Prettier passed. **83 browser scenarios** passed with the system Chrome, one skipped without the optional depth model.

## A coloured part's edges rebuilt from a JPEG's luma — November 15, 2026

Branch `claude/jpeg-luma`, on `main` at `10ce436` (after #150), after the study below (#146). The full checks ran on `7dbb30d` (#149); #150 changes only the slicer handoffs. See [reference-sheet tracing](reference-sheet.md), §3 (**JPEG's colour**, **Rebuilt from the luma**) and Limits.

- **The change.**
  - **`backend.chroma`.** Within 5.5 σ + 2 px of the classified part, the measured light is rebuilt as (1 − α)A + αB, with α solved from the rectified full-resolution luma. A and B take their hues from the rectified photo beyond the band; the part's brightness is read beyond the band, and the paper's is the shadow model's light. The edges are then traced again.
  - **The gates.** It applies to a JPEG or MPO with 4:2:0 or 4:2:2 colour, recorded by `tracing.decode_with_pillow`. The hues must differ by at least 0.1. The shadow model must be used, and the blur must be at most 0.5 mm beside a fitted shadow at least 3 % deep. It is not used for thick parts or photos reduced from above 16 megapixels.
  - **The renderer** (`synthetic.render`) gains `colours`, `quality=None` for PNG, and `subsampling`. Default renders are byte-identical.
- **Exactly blurred plates,** 4:2:0 → rebuilt, against PNG, four draws:
  - **At 1.6 px,** with and without a shadow taking 10 % of the light, every colour reads within 0.003 px. Green on a grey card goes −0.044 → −0.000 px.
  - **At 3.9 px without a shadow:** green −0.019 → +0.002 px, blue +0.005 → +0.000 px, red −0.006 → −0.005 px, orange −0.019 → −0.013 px.
  - **The rebuilt PNG** stays within 0.002 px at 1.6 px.
  - **The luma itself** is the same at 4:2:0 and 4:4:4. Its quantization, about 0.2 levels at each edge, is what remains: at quality 95, orange under 3.9 px reads −0.006 px decoded and −0.005 px rebuilt, red −0.004 and −0.006 px.
- **Rendered photos,** seeds 201–206, quality 90, 4:2:0, summed error of the five features, decoded → rebuilt (PNG):
  - **Green on a grey card:** 110.0 → 19.5 µm (27.4) overhead and 124.6 → 23.1 µm (23.2) tilted, under 1 px. Tilted under 2 px, 118.8 → 35.2 µm (41.6), and under 3 px, 87.9 → 59.8 µm (59.8). Beside the renderer's shadow: 136.0 → 26.6 µm (53.5), 144.3 → 24.4 µm (27.5), and 146.2 → 62.0 µm (58.3) under 2 px.
  - **Blue on white:** 27.4 → 13.9 µm (13.4) and 28.0 → 15.8 µm (13.0); under 2 px 29.0 → 24.0 µm (21.1), under 3 px 33.0 → 30.1 µm (30.7). Beside the shadow: 32.8 → 16.8 µm, 28.7 → 18.4 µm, and 35.5 → 31.2 µm under 2 px.
  - **Orange on white:** 26.6 → 18.7 µm and 16.8 → 17.8 µm; under 2 px 35.3 → 22.9 µm. Beside the shadow: 36.8 → 23.6 µm, 21.5 → 23.7 µm, and 47.4 → 44.6 µm under 2 px.
  - **Red on white:** 17.8 → 16.9 µm and 16.0 → 16.1 µm; under 2 px 28.2 → 20.5 µm. Beside the shadow: 21.1 → 17.8 µm, 20.2 → 17.3 µm, and 36.4 → 34.2 µm under 2 px.
- **The gate's blur,** set from those photos. Beside the shadow under 3 px (0.70 mm) a rebuild took green from 110.6 to 124.0 µm (PNG 109.5) and blue from 64.9 to 61.0 µm. Under 0.29 mm seven of the eight shadowed photos improved, all but orange tilted (21.5 → 23.7 µm), and under 0.48 mm all four tried did. The shadow model's light within about two blur widths of a shadowed edge is a guess, and the rebuild relies on it there.
- **Unchanged:** grey parts and the renderer's tinted part (hue difference 0.022), to the last digit; the documented tables' traces checked on four photo kinds. The hue check adds 0.06–0.13 s.
- **What got worse.**
  - Orange, tilted, 1 px: 16.8 → 17.8 µm without the shadow and 21.5 → 23.7 µm beside it.
  - The rebuilt 6 mm holes read 2–4 µm smaller than the PNG's.
  - A rebuilt trace takes a second edge pass: 5.0 s against 2.0 s for the 2400 × 1800 photo.
- **Tests.**
  - `test_the_blend_is_solved_from_its_luma`: within 10⁻⁷.
  - `test_a_coloured_parts_edges_are_rebuilt_from_the_full_resolution_luma`: the exact green plate reads over 0.03 px in as decoded and within 0.004 px rebuilt; the rebuilt PNG is within 0.002 px.
  - `test_a_coloured_part_in_a_phone_jpeg_is_measured_from_its_full_resolution_luma`: 0.002 and 0.001 mm rebuilt against 0.041 and 0.030 mm decoded, the note beside a wide blur, and grey parts left alone.
  - `test_the_decoder_notes_a_jpeg_whose_colour_is_at_half_resolution`.
- **Checks run.** `pytest` with runtime warnings as errors: **1392 passed**, two skipped without the optional depth model. Five Blender tests failed here as they do on `main` (`66bbc7d`): the Blender snap could not start ("snap-confine is packaged without necessary permissions"). Ruff and Prettier passed. **83 browser scenarios** passed with the system Chrome, one skipped without the depth model.

## JPEG's colour at half resolution — November 14, 2026

Branch `claude/jpeg-edge` on `main` at `5a222b0` (after #145), documentation only. See [reference-sheet tracing](reference-sheet.md), §3 (**JPEG's colour**) and Limits, and the [capture guide](capture-guide.md).

- **The question.** A noise-free rendered photo, saved as quality-100 JPEG, read its outline 8.9 and 7.2 µm large, and 3.2 and 1.9 µm small saved as PNG. That raised the question of how much of the renderer's evidence, and of a phone photo, JPEG moves.
- **The set-up.** Exactly blurred plates (a 240 px square turned 7° or 45°, with a hole of radius 30 px, exact coverage) were saved through the sRGB curve with dither, with and without Gaussian noise of 2.5 levels. Each was saved as PNG and as JPEG through Pillow, then traced by `edges.subpixel_rings` on the decoded photo, with no sheet or perspective. Each figure is JPEG − PNG over the same four or six draws.
- **Near-grey parts with noise:** sides within 0.003 px and the hole within 0.006 px at quality 90 and 100, 4:2:0 and 4:4:4, under 1.6, 2.5 and 3.9 px, at 7° and 30°.
- **Coloured parts with noise, quality 90, 4:2:0 → 4:4:4,** straight sides:

  | Part | 1.6 px | 3.9 px |
  | --- | --- | --- |
  | Red on white | −0.005 → +0.001 px | −0.006 → −0.001 px |
  | Orange on white | −0.007 → +0.001 px | −0.018 → −0.003 px |
  | Blue on white | −0.007 → +0.001 px | +0.005 → +0.001 px |
  | Green on a grey card | −0.044 → −0.004 px | −0.018 → −0.002 px |
  | Green, turned 45° | −0.066 → −0.003 px | |

  The hole moved in alike, up to 0.058 px larger. At quality 95, 4:2:0, green read −0.038 px.
- **Noise-free renders.** The renderer's tinted plate (1, 0.97, 0.92) under 3.9 px read −0.014 ± 0.002 px at quality 100, 4:4:4, and −0.013 px at quality 90, 4:2:0; pure grey, within 0.005 px. JPEG's rounding through Y′CbCr acts as a tone curve when no noise dithers it.
- **Rendered photos with noise,** seeds 201–206, quality-90 JPEG against PNG, per edge, outward positive. The outline moved +0.004 and +0.004 px overhead under 1 px, and +0.011 and +0.006 px under 3 px; tilted, +0.003 and +0.002 px under 1 px, and +0.014 and +0.008 px under 3 px. The holes moved within 0.007 px. At 4:4:4 the outline was within 0.005 px of PNG.
- **libjpeg's 4:2:0 colour blur:** an added variance of 0.83, 0.67 and 0.53 px² at 0°, 7° and 45° (0.22–1.08 px² by sub-pixel phase). On edges along the pixel axes it also shifted the colour by −0.017 to +0.076 px with phase.
- **Not adopted then: the light rebuilt from the luma with smooth colour fields** (adopted with the shadow model's light; record above).
  - **The method.** α from Y′ for a blend of the part's and the paper's colours, read as Gaussian-weighted fields beyond a band of 3 σ + 3 px.
  - **Without a shadow,** at 1.6 px: green −0.044 → −0.001 px, red −0.005 → −0.000 px, orange −0.007 → −0.001 px. At 3.9 px: green −0.019 → +0.003 px, orange −0.019 → −0.010 px.
  - **With a soft shadow taking 30 % of the light,** at 3.9 px: orange −0.020 → −0.131 px, red −0.016 → −0.055 px. Applied to the PNG, orange read −0.108 px. The paper within the band is darker than the fields read beyond it.
  - **With one pair of colours for the whole part,** paper in a shadow taking 10–40 % of the light read 1.5–7 % of the contrast wrong for a green part, and 0.7–2.2 % for red and orange.
- **Not adopted: the colour sharpened by the subsampling's blur.**
  - **The method.** C − (v/2)∇²C + (v²/8)∇⁴C with v = 0.67 px², by fourth-order differences, the luma kept.
  - **The result.** Green at 1.6 px went from −0.044 to −0.018 px; at 3.9 px from −0.019 to −0.010 px. The red and orange holes moved further off, red −0.005 → −0.011 px and orange −0.004 → −0.018 px at 1.6 px. Halving the colour's resolution aliases its edge, which sharpening cannot restore.
- **Checks run.** Local links and anchors. No code changed; the study's scripts are not in the repository.

## The photo's blur carried across the sheet — November 14, 2026

Branch `claude/perspective-blur`, on `main` at `ab2f74b` (after #144; #143–#144 change only the relief studio). Comparisons are against `claude/blur-shape` at `e197c4c`, the same tracer as #142. See [reference-sheet tracing](reference-sheet.md), §3 (**The blur across the sheet**) and Limits.

- **The change.**
  - **The Jacobian** (`sheet.photo_to_plane_jacobian`): photo to plane pixels at each point, by central differences of `plane_to_photo`. It matches the homography's analytic derivative within 10⁻⁹, and a fine difference of the full map with lens distortion within 10⁻⁶ (`test_the_sheet_jacobian_inverts_the_plane_to_photo_map`).
  - **The blur in the photo** (`edges._camera_blur`). One measured width is taken as round in the photo, c = (σ² − s0²) / median |Jᵀn|², with s0 = 0.7 px, the trace's smoothing. A covariance is taken back at the centroid of its profiles. Per-direction widths are scaled by the sheet's carriage of each direction.
  - **Where it is used.** Each point's second pass and the measured tail take s0² + nᵀ J S Jᵀ n. Circles and arcs are corrected with det(S)^(1/4) at their centre (`reference._local_curvature_sigma`). Slot caps take the carried covariance for their directional shrink, and fillets without a measured covariance its isotropic equivalent (`fitting.fit_fillets`' `covariance_at`). Parts traced with a thickness keep one blur.
- **Rendered photos, the blur itself.**
  - **Rings:** each ring's own median width over carried is 0.997–1.016 under 3 px at 22°, 0.982–1.003 under 1 px with lens distortion, and 0.988–1.015 under 3 px at 35°. Over the part's one width it was 0.964–1.084, 0.962–1.046 and 0.915–1.087.
  - **By direction:** the outline's tilt-facing over cross-facing widths were 1.035, 1.061 and 1.174 (3 px and 2 px at 22°, 2 px at 35°), against 1.029, 1.072 and 1.172 carried.
  - **Tails:** the rings' measured tails at 22° differ by at most 0.002 of the step, against 0.016 before.
- **Lossless renders** (PNG), summed error, one blur → carried:
  - **Noise-free:** 2 px at 22° 10.6 → 7.7 µm; 3 px at 22° 15.0 → 12.8 µm; 3 px at 35° 38.8 → 34.1 µm; 3 px at 22° with the shadow 31.5 → 28.0 µm; 1 × 3 px 31.2 → 31.5 µm; 3 × 1 px turned 30° 44.0 → 41.0 µm.
  - **Seeds 201–206:** 1 px 15.4 → 13.9 µm; 2 px 27.1 → 26.5 µm; 3 px 48.1 → 46.8 µm; 2 px at 35° without the shadow 28.8 → 27.9 µm; 1 × 3 px 41.2 → 41.0 µm, and without the shadow 38.9 → 37.0 µm.
  - **Single noisy photos (seed 7) under a directional blur with the shadow:** 1 × 3 px 33.9 → 41.5 µm, 3 × 1 px at 0° 32.3 → 28.9 µm, at 30° 25.4 → 28.0 µm, at 120° 25.7 → 29.3 µm.
- **JPEG renders, the documented case set.**
  - **Tables:** 1257 → 1289 µm, 9 rows better and 19 worse; overhead, thick and kernel rows unchanged. Worst: 1 × 3 px at 22° with the shadow 56.5 → 65.9 µm, 3 × 1 px at 0° at 22° 34.3 → 41.2 µm, at 30° 30.2 → 35.1 µm. Best: 2 px at 22°, clean 25.3 → 23.7 µm; 3 × 1 px at 60° at 22° 47.2 → 44.6 µm.
  - **Rectangles and capsules:** mean outline error clean 6.0 → 6.0 µm, full 2.1 → 2.0 µm, shadow 5.3 → 5.3 µm.
  - **Seeds 201–206:** tilted 1 px 15.8 → 15.3 µm, 2 px 30.3 → 27.7 µm, 3 px without the shadow 33.4 → 30.6 µm, 3 px 56.9 → 59.9 µm, 2 px at 35° 42.6 → 42.7 µm, 1 × 3 px 47.4 → 49.0 µm, two lights 58.1 → 60.6 µm, contact shadow 184.4 → 186.1 µm, overhead 17.1 → 17.0 µm, thick 26.8 µm unchanged.
- **JPEG's own bias.** The noise-free overhead 3 px photo reads its outline as below, in µm, with its holes the other way:

  | Saved as | Outline length, width | Ø6, Ø22 |
  | --- | --- | --- |
  | Quality-100 JPEG, 4:2:0 | +8.9, +7.2 | −2.8, −4.2 |
  | 4:4:4 | +7.3, +5.8 | −4.2, −3.1 |
  | PNG | −3.2, −1.9 | +1.9, +0.6 |

  With the shadow model switched off the JPEG read +8.2 and +6.5 µm. The bias is about 0.02 px outward under a 3.9 px blur.
- **Not adopted: the shadow model's step carried.** `shadow._carried_tail` gave the model's step the carried blur, G_S ∗ X + L B/2 + L L B/8 with L = Σ Dᵢⱼ ∂ᵢ∂ⱼ by fourth-order differences. Against exact blurs on a plate with a hole it was within 0.5 % of the change for 4 → 4.2 and 4 → 3.8 px, 1.7 % for 4 → 4.4 and 4 → 3.6 px, and 1.3–1.6 % for 1.6 → 1.7 and 1.6 → 1.52 px. An anisotropic change was within 0.9 %. First order alone, by three-point differences, was 2–11 % off, and by repeated `np.gradient` 16 % at 1.6 → 1.7 px. Traced, the lossless noise-free 3 px photo with the shadow read 40.6 µm against 28.0 µm without it. The noisy seeds read 48.9 against 46.8 µm.
- **Tests.**
  - `test_the_sheet_jacobian_inverts_the_plane_to_photo_map` and `test_a_constant_sheet_jacobian_leaves_the_edges_where_they_were`: unchanged to 10⁻⁹ px.
  - `test_the_photo_s_blur_is_carried_to_each_edge_by_the_sheet`: rings within 2.5 %, one width over 5 % off.
  - `test_a_slot_cap_takes_the_blur_carried_to_it`: within 0.001 px, against 0.024 px short.
- **Checks run.** `pytest` with runtime warnings as errors: **1393 passed**, two skipped without the optional depth model. Ruff and Prettier passed. **81 browser scenarios** passed with the system Chrome, one skipped for the same reason.

## Thick parts under a directional blur — November 14, 2026

PRs #127, #129, #131, #133, #134, #136, #137 and #138 (branch `claude/brave-sagan-kqi4cf`) changed only parts traced with an entered thickness. The method and every figure are in [reference-sheet tracing](reference-sheet.md), Limits; this entry is an index to them. No test or browser-run counts were recorded for these PRs in this file.

- **Before:** on `main` at `903f76e`, five of the six noise seeds 201–206 of the rendered 4 mm plate tilted 22° failed to trace under a 1 × 3 px blur: the corrected outline went out and back along the wall's vertical edge and crossed itself.
- **After #127:** those points are dropped and seeds 7 and 201–206 trace, with and without the shadow. #131 fits each hole's circle clear of the points within 3 σ of a support switch, so all seven seeds score.
- **After #133–#138:** paper read short of a narrow opening's far edge (#133, #134; kept to thick parts by #136), unresolved corners kept as traced between fitted edges (#137), and a two-edge profile model across narrow openings (#138). Across the seven seeds Ø6 reads 0.0021–0.013 mm off, Ø22 0.0010–0.019 mm, the slot 0.0033–0.020 mm, hole positions 0.019–0.026 mm and the outline 0.007–0.031 mm, all inside the test limits. Seed 202's Ø6 reads worse (0.0051 → 0.0106 mm).
- **Shadow-free blur (#129):** thick parts now take the shadow-free blur; on the frontal photo whose camera height comes from the holes, the height reads 0.5 % low instead of 3.3 %.
- **Not shown:** these are rendered photos from this repository's renderer; such parts remain partly fragile where support switches between the top and bottom edges.

## The blur's shape in the step's tail — November 14, 2026

Branch `claude/blur-shape`, on `main` at `7e0a1dd` (after #140). The comparisons below were run against `main` at `e347998` (after #137); #138–#140 change only a thick part's narrow openings and CI. See [reference-sheet tracing](reference-sheet.md), §3 (**The blur's shape**) and Limits. Since #124 the motion-streak and defocus plates read 16–28 % worse, because the second pass took the step's tail as the Gaussian's. This measures the tail.

- **The change** (`edges._edge_tail`, and `tail_shape` in `sheet.half_level_search`). Each lone edge point's profile is read on its material side to 6 σₙ. At each z = distance / σₙ its rise above the material's level, read beyond 4 σₙ, is divided by the step, which is twice the rise at the point. The median over the points at each z, made non-increasing, is the tail. It is measured again in each light round, from the rings that round starts at. Parts traced with a thickness keep Q.
- **Exact plates.** A 240 px square turned 7°, with a hole of radius 30 px and exact coverage, blurred by a supersampled kernel. Straight sides, + out of the part, Q → measured:
  - 4 px disk: +0.0151 → +0.0000 px;
  - 2.5 px disk: +0.0100 → +0.0001 px;
  - 10 px streak at 83°: +0.0109 → −0.0014 px;
  - 2.4 px Gaussian: −0.0021 → −0.0022 px. Its measured tail is Q within 0.0005 of the step for z from 2 to 3.5.
- **Rendered plates under kernels that are not Gaussian,** summed over the five features: 6 px streak 31 → 19 µm, 10 px streak 52 → 32 µm, 2.5 px disk 26 → 9 µm, 4 px disk 51 → 22 µm.
- **The documented tables:** 1269 → 1257 µm summed, 25 rows better, 14 worse, the four thick-plate rows unchanged.
  - **Better:** 3 × 1 px at 0°, 22°, full 42.7 → 34.3 µm; at 120° 43.0 → 37.1 µm; at 30° 34.1 → 30.2 µm; 3 × 1 px overhead, clean 22.3 → 20.2 µm.
  - **Worse:** overhead, ideal light 11.0 → 15.6 µm; 3 px isotropic, 22°, clean 29.9 → 33.3 µm and with the shadow 66.8 → 69.7 µm; 3 × 1 px at 30°, overhead, full 39.6 → 42.5 µm; 2 × 1 px at 37°, overhead, full 14.8 → 17.8 µm; 2 px isotropic, 22°, clean 23.3 → 25.3 µm.
- **Rectangles and capsules** (84 cases), mean outline error: clean 6.4 → 6.0 µm, full 1.8 → 2.1 µm (worst 5.4 → 6.2 µm), with the shadow 5.5 → 5.3 µm.
- **Noise seeds 201–206,** summed error: tilted 1 px 15.0 → 15.8 µm, 1 × 3 px 45.9 → 47.4 µm, contact shadow under 3 px 187.5 → 184.4 µm, two lights 57.3 → 58.1 µm, overhead 15.1 → 17.1 µm. The thick plate was unchanged, at 26.8 µm.
- **Signed errors, overhead seeds 201–206,** Q → measured, µm, + large, for Ø6, Ø22, slot length and width, and outline length and width:

  | Photo | Ø6 | Ø22 | Slot length | Slot width | Outline length | Outline width |
  | --- | --- | --- | --- | --- | --- | --- |
  | Lossless, noise-free | −2.3 → −1.1 | −1.2 → −0.0 | −1.9 → −0.8 | −0.9 → +0.2 | +1.7 → +0.5 | +2.2 → +1.0 |
  | JPEG, noise | −1.9 → −0.8 | +0.5 → +1.6 | −1.2 → −0.1 | +0.3 → +1.5 | −0.3 → −1.4 | +0.6 → −0.5 |
  | JPEG, noise, shadow | −1.1 → +0.9 | +1.4 → +3.4 | +0.9 → +2.9 | +1.7 → +3.7 | −1.7 → −3.7 | +0.2 → −1.8 |

  Under the 1 px blur the measured tail lies 0.0009–0.0021 of the step below Q at 1.5–2.5 σ, with or without the shadow, and the edges move 0.003 px into the part. On lossless photos that is right. Quality-90 JPEG pulls an edge about 0.014 px towards the part, and Q's surplus had offset part of that. With the shadow fitted the edges move about twice as far. That was not traced to its cause; the shadow model's own step is still the footprint blurred by a Gaussian.
- **The tilted 3 px photo.** The rings' own tails, measured one ring at a time, differ by up to 0.016 of the step at one blur width at 22°, and agree within 0.002 overhead. The blur's width in the rectified sheet follows the sheet's scale in the photo, which perspective changes across the part. The pooled tail lies within 0.0006 of Q beyond 1.5 σ on the noise-free 3 px photo at 22°, and every feature moved about 0.9 µm outward (Ø6 −3.5 → −4.3 µm, outline length +11.4 → +12.3 µm).
- **Veiling glare,** 10 % over a = 20 px, seeds 7 and 201–206, summed error with Q → measured. Without glare: 12.5 → 12.4 µm under 1 px, 33.3 → 33.1 µm under 3 px. Glare left in: 17.1 → 16.0 µm and 89.9 → 53.5 µm. Glare taken out: 13.5 → 12.2 µm and 41.6 → 41.9 µm. Glare is part of the lens's blur, and the measured tail takes up its near part. Left in under 3 px, the outline reads 0.0004 and 0.0034 mm small, and Ø6 0.011 mm small. `test_veiling_glare_is_taken_out_before_the_edges_are_placed` therefore no longer asserts that the outline reads over 0.015 mm off with the removal switched off; its Ø6 check, over 0.006 mm, stays.
- **Not changed.** The blur's width, the curvature corrections, the shadow model's step and the fillet model still take the blur as Gaussian.
- **Tests.** `test_the_steps_tail_is_measured_not_assumed_gaussian` holds the exact plate's sides within 0.003 px under the 4 px disk, and over 0.01 px with Q. Under a 2.4 px Gaussian they are within 0.004 px, and its tail is Q within 0.0005.
- **Checks run.** `pytest` with runtime warnings as errors: **1359 passed**. Ruff and Prettier passed. **79 browser scenarios** passed with the system Chrome.

## Veiling glare taken out — November 14, 2026

Branch `claude/glare-correction`, on `main` at `51c1816` (after #125). See [reference-sheet tracing](reference-sheet.md), §3 (**Optical effects of real cameras**, **Glare taken out**) and Limits. #125 measured veiling glare and reported it; this fits it from the part's own light and removes it before the edges are placed.

- **The model** (`edges._glare_fit`, `edges._deglare`). O = (1 − g) I + g K ∗ I, with O the photo, I the image before the glare and K the two-dimensional Poisson kernel a / 2π (r² + a²)^1.5, whose Fourier transform is exactly exp(−2π a |ξ|). Inside the part beyond 4 σ + 1 px of its outline, I is a plane and O the plane plus g K ∗ O to first order. Each a gives a linear fit in g: from 2 σ, in octaves to 40 mm, then in quarter octaves round the best and by a parabola in log a. The glare is removed where it explains at least a quarter of the part's light variation beyond the plane and 1 % ≤ g ≤ 30 %. K ∗ I has the exact transform K Ô / (1 − g + g K). The fit works on cells about σ wide, at most 400 000, and takes 0.04–0.16 s. The blur is then measured again. Parts traced with a thickness are left out.
- **An exact disc** (`test_veiling_glare_is_fitted_from_the_part_and_taken_out`) with 10 % of its light scattered by the renderer's spatial kernel of a = 20 px: g 0.106 and a 18 px, 91 % of the glare beside the edge removed. The renderer's kernel, cut off at its grid and renormalised, has a near field heavier by about a/480: g read 0.104 on a disc twice the size.
- **Fits on rendered photos:** g 0.102–0.106 and a 21–23 px with 10 % at a = 20 photo px, 0.030–0.031 with 3 %. Every glare-free photo tried fitted g −0.002 to −0.001 and was left unchanged: shadows, contact shadows, directional blurs, sharpening, 4000 × 3000. The 44 documented table rows and the four motion-streak and defocus plates read the same to the last digit.
- **Residual veil**, against the same photo rendered without glare, whose noise is drawn after the glare from the same sequence: at most 0.22 % of the contrast beside the outline and the holes, against 2–5.5 %, overhead and tilted 22°.
- **Seven seeds**, summed error, without glare → 10 % glare → glare taken out:

  | Photo | Without glare | 10 % glare | Glare taken out |
  | --- | --- | --- | --- |
  | 1 px | 12.5 µm | 17.1 µm | 13.5 µm |
  | 3 px, tilted | 33.3 µm | 89.9 µm | 41.6 µm |
  | 3 px, overhead | 32.9 µm | 85.8 µm | 43.5 µm |

  Hole positions under 3 px keep their rise (0.0117 → 0.0180 → 0.0182 mm tilted), because the division by 1 − g and the brighter part add noise.
- **Glare of other shapes.** With 60 % in a Gaussian of a and 40 % in one of 6 a, the outline under 3 px went from 0.021 mm small to 0.001 mm large. Glare of a = 5 px, within twice the blur, went from 0.0142 mm small to 0.0024 mm large under 1 px.
- **Tests.** `test_veiling_glare_is_fitted_from_the_part_and_taken_out`. `test_veiling_glare_is_taken_out_before_the_edges_are_placed`: outline 0.003 mm and Ø6 0.000 mm under 3 px, and 0.022 and 0.008 mm with the removal switched off. `test_veiling_glare_is_told_from_a_contact_shadow`, unchanged.
- **Checks run.** `pytest` with runtime warnings as errors: **1311 passed**. Ruff and Prettier passed. **74 browser scenarios** passed with the system Chrome.

## Real cameras' optical effects — November 14, 2026

Branch `claude/optical-effects`, on the second-pass start commit below it (`main` at `e29b560`, after #122). See [reference-sheet tracing](reference-sheet.md), §3 (**Optical effects of real cameras**) and Limits, and the [capture guide](capture-guide.md#photograph-the-part-on-a-reference-sheet).

- **The renderer** (`synthetic.render`), each effect off by default and the default photos unchanged bit for bit:
  - `glare` and `glare_px`: a fraction of the light scattered by the kernel a / 2π (r² + a²)^1.5, in linear light after the optical blur, by FFT on a zero-padded grid (`synthetic._veil`).
  - `chromatic_px`: red magnified and blue shrunk about the image centre by that shift at the corners, resampled in float64 with the Keys cubic (`synthetic._magnify`). `cv2.remap`'s cubic put a point 0.6 % of the way out 4 % short of its place.
  - `sharpen` and `sharpen_px`: an unsharp mask on each channel's saved values before the noise.
- **The magnitudes** come from published measurements: ISO 9358 veiling glare of commercial lenses about 1–10 %; phones' sharpening overshoot, measured by edge profiles (Imatest); lateral chromatic aberration growing towards the corners and corrected by phones in processing.
- **Results**, mean signed errors over seeds 201–203 in the reference-sheet table (§3). Sharpening with amount 0.6 and a 1 px radius read the outline 0.026–0.045 mm small and Ø6 0.023–0.027 mm large on the three photo sets, and the blur 2–10 % narrow; with 1.2 and 1.5 px, up to 0.094 mm small and 29 % narrow. Glare at 10 % moved the outline 0.005–0.023 mm in and Ø22 up to 0.021 mm large; at 3 %, the outline up to 0.006 mm. Chromatic aberration up to 1.5 px moved every dimension by at most 0.005 mm. Noise-free, high-quality overhead photos read within 0.003 mm of the noisy ones, so the effects are the filters', not noise or JPEG.
- **Sharpening's mechanism**, on exact 1-D edges: the half-level crossing moves towards the dark side by 0.065 px (amount 0.6, 1 px) and 0.207 px (1.2, 1.5 px) under a 1.6 px blur, and 0.032 and 0.134 px under 3.9 px. Masking linear light instead moves it by under 0.001 px. The mild mask overshoots by 0.1 % of the step, so overshoot cannot detect it; a tone curve also makes the profile asymmetric, so asymmetry cannot tell them apart. Not corrected; the capture guide asks for sharpening off.
- **Glare told from a contact shadow.** The fitted shadow took glare's dip of the paper, all round the part, as a contact shadow: at 10 % the "against every edge" note fired. The part's light 2 σ + 1.5 px in from the outline against 2 mm further in, less the step's own tail, rose by the following share of the contrast (three seeds, 1 and 3 px blurs):

  | Photo | Rise |
  | --- | --- |
  | No glare: none, the renderer's shadow, a contact shadow, a 4 mm part, sharpened | −0.33 to +0.07 % |
  | Glare 3 % | +0.24 to +0.33 % |
  | Glare 10 %, a of 5 or 20 px, with or without a contact shadow | +0.70 to +1.73 % |

  From 0.5 %, the trace reports glare and no contact shadow (`edges._part_rise`, `edges.GLARE_RISE`); parts traced with a thickness, whose wall is brighter than their top, are left out.
- **Tests.** `test_veiling_glare_spreads_light_by_its_long_tailed_kernel`, `test_lateral_chromatic_aberration_moves_red_out_and_blue_in_at_the_corners`, `test_sharpening_saved_values_moves_the_half_level_into_the_dark_side`, `test_veiling_glare_is_told_from_a_contact_shadow` and `test_lateral_chromatic_aberration_is_absorbed_by_the_sheet`.
- **Also corrected:** the capture guide's contact-shadow figures, which the second-pass start commit changed in the reference sheet.
- **Checks run.** `pytest` with runtime warnings as errors: **1309 passed**. Ruff and Prettier passed. **74 browser scenarios** passed with the system Chrome.

## Where the second pass starts — November 13, 2026

Branch `claude/second-pass-start`, on `main` at `e29b560` (after #122) and the snapping-axis commit below it. See [reference-sheet tracing](reference-sheet.md), §3 (**Where the second pass starts**, **The shadow model beside an edge it shades**), **Results on rendered photographs** and Limits.

- **What was found.** The second edge pass is anchored where it starts, and it started from the classified mask, a third of σ into the dark side. On exactly blurred plates (a 240 px square turned 7° with a Ø60 px hole), into the material:

  | Blur | Sides before | Hole before | Sides now | Hole now |
  | --- | --- | --- | --- | --- |
  | 1.6 px | 0.0062 px | 0.0032 px | 0.0023 px | −0.0001 px |
  | 2.7 px | 0.0227 px | 0.0184 px | 0.0020 px | −0.0008 px |
  | 3.85 px | 0.0487 px | 0.0440 px | 0.0017 px | −0.0001 px |

- **The change** (`edges.subpixel_rings`).
  - A provisional second pass with the paper's line alone; the final pass starts from its crossing.
  - Only where the classified mask changes once along each point's normal within 5 σ + 2.5 σ (`edges._alone`). A circular-segment hole 10 px across, which reaches another edge there, moved 0.3 px into itself on one restart and 0.4 px on the next, and its area fell 1.9 mm² short (35.23 mm²); it now starts from pass 1 and reads 35.11 mm², against 35.05 mm² before.
  - The shadow model's footprint is each pixel's exact coverage by the provisional rings (`edges._footprint`). A footprint filled on a 4 × grid with `cv2.fillPoly` put the edges 0.15 px outward, which the fitted kernel read as a 1.4–1.9 % shadow.
  - The light is fitted twice, the second time from the rings the first placed (`edges.LIGHT_ROUNDS`).
  - With that footprint the paper is fitted from 2 σ of the edges, the first fit from 3 σ, with a ridge of 10⁻⁴ (`shadow.TRACED_FIT`); without one, from 2.5 and 3.5 σ with 10⁻³ as before (`shadow.MASK_FIT`).
  - The trace says when the shadow lies against every edge (`edges._edge_rise`, `shadow.CONTACT_BALANCE`). Per eighth of the outline's direction, the median rise of the fitted light over 2 mm beyond the fit's start: the smallest is at least half the largest, and the largest at least 1 %. Over two seeds at 1 and 3 px, contact shadows read 0.69–0.85, the renderer's 25 % and 47 % shadows, two lights and a disc lamp 0.00–0.14.
- **Exactly rendered scenes** with the footprint exact, worst edge error against the true light, mask fit → traced fit: under 4 px, none 0.0016 → 0.0000, renderer-like 30 % 0.037 → 0.027, 25 % the other way 0.094 → 0.040, two lights 0.113 → 0.024, contact 1.5 mm 0.158 → 0.086 and 0.8 mm 0.258 → 0.218 px; under 2 px, 0.0007 → 0.0000, 0.0035 → 0.0032, 0.0062 → 0.0031, 0.0135 → 0.0091, 0.021 → 0.014 and 0.093 → 0.086 px.
- **Studied, not adopted.**
  - **The fit from 1.5 σ.** Errors 0.022, 0.022, 0.023 and 0.066 px for the first four shadows under 4 px, but with the blur taken 2 % narrow the shadow-free scene's edges moved 0.0107 px into the material, against 0.0042 px from 2 σ. The disc test image (`test_half_level_edges_and_blur_correction_are_unbiased`) holds two blurs 2 % apart: its outer square's edges lie on pixel boundaries, where coverage sampled before a discrete blur gives √(σ² − 1/12), and its hole's √(σ² + 1/12). The pipeline measured 1.9291 px, the square's; the hole's radius read 0.0101 px large from 1.5 σ and 0.0072 px from 2 σ (limit 0.01). The blur estimator itself reads within 0.16–0.25 % at the hole.
  - **The tail's width as a free column** (its derivative with respect to the blur's scale). It cleared the shadow-free scene under the 2 % error, but beside every shadow, with the blur exact, it took a 1.5–14 % wider blur: a shadow deepest at the edge looks like a wider tail. The 1.5 mm contact shadow's error went from 0.066 to 0.121 px. A Gaussian prior of 2 % on the scale, weighed against the first fit's cell noise, did not hold it.
- **The documented case set** (`main` at `70055dc`, whose tracer is `e29b560`'s → now):

  | Case | Before | Now |
  | --- | --- | --- |
  | 44 table rows, summed | 1851 µm | 1269 µm (37 rows better, 7 worse) |
  | Noise-free 3 px, 22° | 100.8 µm | 29.9 µm |
  | Noise-free 1 × 3 px, 22° | 63.3 µm | 29.6 µm |
  | 1 × 3 px with all effects, no shadow | 86.7 µm | 39.8 µm |
  | Noise-free 3 px, 22°, 25 % shadow | 45.0 µm | 66.8 µm |
  | 47 % shadow photo | 14.8 µm | 16.4 µm |

  - **The other rows that rose:** the tilted lens photo 13.3 → 14.0, 2 px with the shadow 25.1 → 27.0, 3 × 1 px along 0° at 22° with all effects 26.3 → 42.7, and 2 × 1 px turned 37° at 22°, noise-free 15.3 → 16.4 and with all effects 22.0 → 25.7 µm.
  - **Rectangles and capsules,** mean outline error: noise-free 9.1 → 6.4 µm, with all effects but the shadow 15.1 → 1.8 µm, with the shadow 8.4 → 5.5 µm (largest 19.9 → 13.4 µm).
  - **Noise seeds 201–206,** summed: the tilted photo 15.7 → 15.0 µm, overhead 16.5 → 15.1, 1 × 3 px 61.5 → 45.9, the 4 mm plate 27.0 → 26.9, two lights 55.2 → 57.3, contact 3 px 106.7 → 187.5. Hole positions rose under 1 × 3 px, 10.0 → 12.9 µm, with two lights 12.5 → 16.8 µm, and with the contact shadow 10.9 → 15.6 µm.
  - **Motion-streak and defocus plates:** 24.5 → 31.4, 44.2 → 52.0, 22.0 → 25.6 and 40.8 → 50.6 µm.
  - **Why some rose.** The start bias put every edge into the material, and it had offset three outward errors. On the noise-free 3 px photo without a shadow the Ø6 holes read 0.025 mm large before and 0.0035 mm small now; with the 25 % shadow, 0.0034 mm large before and 0.0145 mm small now. The shadow's own push, the difference, is 0.022 mm before and 0.011 mm now. The contact shadow lies within the radius no fit can see (§3). Under a disk blur of 4 px the edges already read outward before (Ø6 0.0062 mm small, outline 0.0121 mm large), and 0.0073 and 0.0147 mm now.
- **Test limits re-set.** Each limit sits between the new figure and the figure with the test's own fault planted, except the 1 × 3 px regression guard's, whose fault reads better:

  | Test, quantity | Now | With the fault | Limit |
  | --- | --- | --- | --- |
  | `test_a_soft_shadow_under_a_wide_blur_keeps_the_holes_in_place`, noise-free 3 px with the shadow, position | 0.0071 mm | 0.0253 mm (harmonic dropped) | 0.014 (unchanged) |
  | The same test, its 1 × 3 px photo, a regression guard only | 0.0222 mm | 0.0173 mm | 0.02 → 0.03 |
  | `test_a_shadow_fitted_round_the_part_keeps_its_sizes_under_a_wide_blur`, Ø6 / Ø22 / slot | 0.0145 / 0.0131 / 0.0148 mm | 0.0317 / 0.0302 / 0.0494 mm (model off) | 0.006 → 0.02, 0.009 → 0.02, 0.016 → 0.03 |
  | The same test, contact shadow, Ø22 / slot | 0.0401 / 0.0461 mm | | 0.055 (unchanged) |

  The fitted-shadow test now also requires the contact note on the contact photo and not on the one-sided shadow's. `test_complete_support_indices_survive_the_subpixel_rejection_passes` follows the provisional and final passes.
- **Time.** The tilted test photo takes 1.75 s, against 1.38 s; without a shadow 1.35 s, against 0.99 s; at 4000 × 3000, 4.20 s against 3.70 s.
- **Checks run.** `pytest` with runtime warnings as errors: **1304 passed**. Ruff and Prettier passed. **74 browser scenarios** passed with the system Chrome.

## Snapping's dominant axis — November 13, 2026

Branch `claude/snap-dominant-axis`, on `main` at `e29b560` (after #122). See [reference-sheet tracing](reference-sheet.md), §7 (**Design intent**).

- **What was found.** `fitting.snap_axes` made lines within 0.6° of a dominant axis exact, and the drawing turns to that axis. The axis was the 4θ circular mean of every line, which is undefined where their directions cancel in it:

  | Lines | 4θ mean of all lines | Gathered edge |
  | --- | --- | --- |
  | Equilateral triangle, sides 60° apart | −42.3°, and −31.8° with one side turned 0.02° | The first longest side; nothing snapped |
  | Regular hexagon | −27.2° | One pair of parallel sides |
  | Rectangle at 2°, beside one oblique edge longer than either of its sides | −1.3°: no side within 0.6°, none snapped | 2.0°: the rectangle's four sides snapped |

- **On rendered triangles** (`test_sharp_corners_are_traced_sharp`, 60° corners, 5 px/mm). Under a 1 px blur the mean fell 0.60° from one side, which was turned onto it. Its points then lay 1.14 px rms from the line, against 0.01–0.02 px on the other sides; one corner was fitted as an arc and another bounded at R6.8 mm. With the gathered axis nothing is snapped, and the three corners read sharp under R0.124, 0.128 and 0.118 mm. Under the test's 1.6 px blur the bounds are 0.184, 0.149 and 0.155 mm, as before; there the mean had happened to fall clear of every side. The tracer change in preparation (the second pass started near each edge) moved its points by under 0.06 px, enough to put the mean 0.47° from one side and that triangle's corner bound at R10.4 mm.
- **The change.** Each line's own direction is tried as the axis; the axis is the extent-weighted 4θ mean of the lines within 0.6° of it, modulo a quarter turn, and the one that gathers the most straight edge is kept. A line is snapped only with another in its family. Lines from `fitting.fit_ring` carry their extent; lines without one weigh the same.
- **Tests.** `test_the_dominant_axis_is_the_direction_that_gathers_the_most_edge` (triangles and a rectangle beside an oblique edge, 20 noise draws each) and `test_sharp_corners_are_traced_sharp` with the triangle under a 1 px blur both fail on `main` and pass with the change. Shapes whose lines share one family, rectangles and slots among them, snap as before.
- **Checks run.** `pytest` with runtime warnings as errors: **1304 passed**. Ruff and Prettier passed. **74 browser scenarios** passed with the system Chrome.

## Contact shadows beside an edge — November 13, 2026

Branch `claude/contact-shadow-limits`, on `main` at `70055dc` (after #118). A research record, with documentation only; the tracer is unchanged. See [reference-sheet tracing](reference-sheet.md), §3 (**The shadow model beside an edge it shades**).

- **The question.** Why the fitted shadow (`shadow.fit_paper_light`) puts shaded edges outward, and whether a contact shadow, deepest at the part's edge, can be measured from one photo.
- **The unobservable radius.** A point of paper at a distance u from the part receives the kernel K only at offsets at least u long, since x − o lies in the part only if |o| ≥ u. The fit uses paper from 2.5 σ (plus 1.5 px) out, so K within that radius of its origin never meets the data. Only the smoothness prior and the ridge (10⁻³, which pulls it towards no shadow) set it. This holds for every edge, outline or hole, because each one hides the same strip of offsets.
- **What that does.** On exactly rendered scenes under a 4 px blur, the fitted light read too bright beside a shaded edge: 2.6 grey levels against a 42-level shadow rise for a renderer-like shadow, and about 11 levels for a contact shadow. With the fitted light the second pass put the shaded side 0.040 px out; with the true light it read within 0.003 px.
- **Reducing it** (a study on exactly rendered scenes; not adopted, §3). With the footprint from the traced edges, the paper fitted from 1.5 σ with the step's tail computed at full resolution, and a ridge of 10⁻⁴, worst errors under a 4 px blur fell:

  | Shadow | Before (px) | After (px) |
  | --- | --- | --- |
  | Renderer-like | 0.047 | 0.020 |
  | Two lights | 0.114 | 0.017 |
  | Contact, 1.5 mm | 0.160 | 0.061 |
  | Contact, 0.8 mm | 0.261 | 0.171 |
  | None | 0.000 | 0.000 |

  From a mask half a pixel off the edges, the closer fit read the step's own tail as shadow: 0.028–0.045 px on the shadow-free scene. The photos' classified mask lies further off, about a third of σ. In the full tracer on the corrected renderer this went with the re-centred second pass. The contact-shadow seeds went from 107 to 192 µm, as recorded [below](#independent-colour-noise-in-the-test-renderer--november-13-2026).
- **From the profile's shape** (not adopted). Each straight side's mean profile was fitted with its own edge and part level and one shared, non-negative shadow inside the unobservable radius. The blur's shape decides it:

  | Contact shadow (half level) | Exact blur | Width 0.5 % too wide | Width 1 % too wide | Defocus disk inside the blur |
  | --- | --- | --- | --- | --- |
  | 1.5 mm (+0.058 to +0.068 px) | +0.010 to +0.026 px | +0.04 to +0.05 px | +0.06 to +0.07 px | +0.08 to +0.09 px (half level +0.075 to +0.085) |
  | 0.8 mm (+0.19 px) | +0.10 to +0.11 px | +0.13 px | +0.15 to +0.16 px | +0.17 to +0.18 px (half level +0.20) |

  The shadow-free scene read −0.011 px with the exact blur. A blur measured from one photo is good to 0.5–2 %, so under a wide blur a contact shadow within about 1.5–2.5 blur widths of an edge cannot be told from the edge in one photo. An earlier per-side version on rendered photos had found shadows of strength about 0.2 on shadow-free edges.
- **Guidance added** (capture guide, **Soften the light**). Focus sharply, since the unmeasurable zone grows with the blur. A shadow reaches from the edge about the part's thickness times the cotangent of the light's elevation, so light from well above shortens it.
- **Checks run.** Documentation only: local links and anchors checked, and `pytest` with runtime warnings as errors, **1302 passed**.

## Independent colour noise in the test renderer — November 13, 2026

Branch `claude/renderer-channel-noise`, on `main` at `e56c478` (after #116). It changes the test renderer, not the tracer. See [reference-sheet tracing](reference-sheet.md), §3 (**The renderer's colour channels**) and **Results on rendered photographs**.

- **What was found.** The renderer saved its colour channels as one grey image times (1, 0.97, 0.92), with one noise draw added before that tint and the saved values truncated. The channels kept exact proportions, noise included, and JPEG's colour conversion rounded their small differences alike at every edge. Against geometry mapped exactly through the renderer's camera and the tracer's own rectification, under a 3.9 px blur, each edge's own half-level crossing lay toward the paper:

  | Photo | Half-level crossing offset |
  | --- | --- |
  | Noise-free, as rendered | 0.020–0.031 px |
  | Noise-free, saved as pure grey (JPEG or PNG) | within 0.006 px |
  | Noisy, as rendered (three seeds) | 0.022 px on average |

- **The change** (`synthetic.render`). Noise is drawn for each colour channel independently, as a sensor's is. A uniform dither one saved level wide is added (`dither`, default 1), and the saved values are rounded.
  - **Noisy photos:** the offset is now 0.014 px toward the part (−0.007 to −0.025 px over two seeds, quality-90 JPEG).
  - **Noise-free photos:** +0.003 to +0.012 px. Without the dither it was still 0.018–0.030 px, because the channels' proportions are exact when there is no noise.
  - The luminance mix now carries less noise than before (about 0.75 of a channel's, against nearly all of it).
- **What it shows.** The second edge pass depends on where it starts, and the old renderer had partly hidden that. On the noisy shadow-free 3 px photo it reads straight sides 0.070 px into the material (two seeds), against 0.041 px with the old renderer.
- **The documented case set** (the tracer of `e56c478`, old renderer → new):

  | Case | Old renderer | New renderer |
  | --- | --- | --- |
  | 44 table rows, summed | 1480 µm | 1851 µm (31 rows worse, 11 better) |
  | Noise-free, shadow-free rows (20) | 680 µm | 982 µm |
  | Noise-free 3 px, 22° | 68.8 µm | 100.8 µm |
  | 47 % shadow photo | 25.3 µm | 14.8 µm |
  | Tilted lens photo | 23.0 µm | 13.3 µm |

  - **Rectangles and capsules,** mean outline error: noise-free 5.0 → 9.1 µm, with all effects but the shadow 7.0 → 15.1 µm, with the shadow 10.2 → 8.4 µm.
  - **Noise seeds 201–206,** summed: the tilted photo 18.2 → 15.7 µm, overhead 17.7 → 16.5, 1 × 3 px 44.7 → 61.5, contact 3 px 159 → 107, two lights 66 → 55, the 4 mm plate 28.2 → 27.0.
  - **Motion-streak and defocus plates:** 34 → 25, 62 → 44, 37 → 22 and 47 → 41 µm.
- **Test limits re-set.** Three regression guards had been set from the old renderer. Each was re-set between the new figure and the figure with its own fault planted:
  - **The harmonic test,** noise-free 3 px photo with the shadow: 0.0081 mm, and 0.0197 mm with the harmonic dropped; its limit stays at 0.014. Its 1 × 3 px photo reads 0.0162 mm with or without the harmonic (0.0155), so it stays as a regression guard at 0.02.
  - **The fitted-shadow test:** Ø6, Ø22 and slot 0.0034, 0.0054 and 0.0146 mm, and 0.0112, 0.0108 and 0.0174 mm with the model off. The limits are 0.006, 0.009 (was 0.011) and 0.016 (was 0.011) mm.
  - **The slot-cap test** under 3 × 1 px: 0.0158 mm, and 0.0352 mm with one cap shrink; its limit was 0.015 mm and is now 0.02 mm.
- **Studied with the new renderer, not adopted.** The re-centred second pass, with the shadow model's footprint from traced rings, its paper fitted from 1.5 σ and a ridge of 10⁻⁴ (§3, **The shadow model beside an edge it shades**).
  - **Better:** the tables' summed error, 1851 → 1270 µm; the noise-free 3 px photo, 100.8 → 29.6 µm; rectangles with all effects but the shadow, mean 15.1 → 1.8 µm.
  - **Worse:** the contact-shadow seeds 107 → 192 µm; the noise-free 3 px photo with the shadow 45 → 70 µm; the motion-streak and defocus plates by 16–28 %.
  - A contact shadow lies mostly within the radius of the kernel that the paper cannot observe, and the start bias had been offsetting it.
- **Checks run.** `pytest` with runtime warnings as errors: **1302 passed**. Ruff and Prettier passed. **74 browser scenarios** passed with the system Chrome.

## The blur beside a shadow — November 13, 2026

Branch `claude/shadow-free-blur`, on `main` at `81248a7` (after #113). The tracing code there is that of PR #107, against which every figure here was measured. See [reference-sheet tracing](reference-sheet.md), §3 (**The blur beside a shadow**), for the method and tables.

- **The cause.** The edge blur is each profile's 25–75 % rise between its window's end levels. Beside a soft shadow the paper's light is still rising there, and that rise read as blur. Under a 3 px sensor blur the overhead photo measured 3.88 px without a shadow, 4.17 px beside the renderer's 25 % shadow and 4.18 px beside a contact shadow. The second pass's windows and the curvature corrections took the wider blur.
- **The fix** (`edges._paper_light_variation`, `edges._measure_blur`). A Gaussian-blurred straight edge is A + (L(0) − A) Φ(t/σ) plus the paper light's own variation, masked to the paper side and blurred. That term is computed from the fitted shadow's light and subtracted before each width is read, and the blur, covariance or per-direction widths are measured again. The shadow is then fitted again with them.
- **Where it applies.** Only where the model is used and takes at least 3 % of the light (`shadow.NOTICEABLE_DEPTH`, now also the trace's reporting threshold), and not on a part traced with a thickness (below). The rendered blurs read 3.90 and 3.94 px.
- **Results.** Over seeds 201–206 the summed mean error fell:

  | Photo | Before (µm) | After (µm) |
  | --- | --- | --- |
  | Tilted 1 px test photo | 20.3 | 18.2 |
  | Overhead | 19.2 | 17.7 |
  | 1 × 3 px | 73.4 | 44.7 |
  | Contact shadow, 3 px | 195.3 | 159.3 |
  | Two lights, 1 × 3 px | 117.8 | 65.7 |

  - **Single shadowed photos.** All 18 that moved improved in total, the 47 % shadow from 41.4 to 25.3 µm summed.
  - **Rectangles and capsules.** Of 84 cases, 28 moved, all with the shadow, and 26 improved.
  - **Unchanged to the last digit:** shadow-free photos, the motion-streak and defocus plates, and the thick plates.
- **What got worse:**
  - **Ø6 on the tilted test photo,** 0.0023 → 0.0039 mm. On nine of 12 directional rows Ø6 rose by 0.0008–0.0029 mm, and hole positions by up to 0.0029 mm on two of them.
  - **A sharp 120 × 70 rectangle** under the shadow, 1 × 3 px: 0.0202 → 0.0907 mm. Under 3 × 1 px turned 30°: 0.0119 → 0.0394 mm. Its widths match the shadow-free photo's within 1 %, but one corner is fitted as an arc too short to measure that stands 0.09 mm proud. The 80 × 30 rectangle improved under both blurs.
  - **Time:** a trace with a shadow taking 3 % or more of the light fits it twice and measures its widths again: the tilted test photo takes 1.43 s, against 1.03 s. A shadow-free trace is unchanged (1.02 s).
- **Found on `main`, not this change.** A 4 mm plate tilted 22° under 1 × 3 px fails to trace on all six noise seeds. Its thickness-corrected outline crosses itself where support switches between the top and bottom edges, and the same photo without a shadow fails too. Its default seed traces on `main`, but fails both without the shadow and with the shadow-free blur; five thick-part tests failed with it, three on that photo. Under 3 px none of seven seeds' features can be scored. A part traced with a thickness therefore keeps the blur measured with the shadow in.
- **Not adopted, and why:**
  - **Re-centring the second pass**, by repeating it from its own result, with the shadow model's footprint taken from the traced rings. Pass 2 is anchored where it starts, and the classified mask lies a third of σ into the dark side. On exactly blurred plates that put straight sides 0.049 px into the material at 3.85 px; with both changes, 0.0015 px.
    - **What it exposed.** On rendered photos the start bias had been offsetting JPEG encoding's 0.020–0.031 px shift of a 3.9 px edge toward the paper (0.008 px as PNG), and the shadow model's 0.068 px outward on the side a 30 % shadow falls on. Measured against geometry mapped exactly through the renderer's camera and the tracer's rectification, every shadowed seed set read worse: contact 3 px 321 µm, 1 × 3 px 90, two lights 137.
    - **Without those biases** (PNG renders, the shadow-free blur), the re-centred pass reads straight sides within 0.004 px over three seeds, where the single pass reads 0.04–0.06 px in.
    - The patch and the study scripts are kept outside the repository for when the shadow model's bias beside an edge is removed.
  - **A contact shadow read from each edge profile's shape** (a joint fit of edge, shadow strength, blur width and a symmetric blur shape). In exact 1-D profiles the one-sided shadow and the symmetric blur separate. On rendered photos it found shadows of strength about 0.2 on shadow-free edges and moved them up to 0.16 px: the renderer's blur chain is not one parametric shape.
- **Checks run.** `pytest` with runtime warnings as errors: **1302 passed**. New tests:
  - `test_a_soft_shadow_is_not_read_as_edge_blur`: exactly rendered scenes; 18.7 % and 4.3 % wide become 1.6 % and 0.1 %, a contact shadow's 8.2–8.4 % under 40 % of that, no shadow within 0.5 %.
  - `test_a_soft_shadow_does_not_widen_the_measured_edge_blur`: the rendered 3 px photo with the 25 % and contact shadows within 1.5 % and 2.5 % of the shadow-free photo's blur, where they read 7.6 % and 7.7 % wide.
  - Planted fault caught: the light not removed (both tests fail).
  - Ruff passed. **74 browser scenarios** passed with the system Chrome.

## The paper's light as a fitted shadow — November 13, 2026

Branch `claude/shadow-light`, on `main` at `1d32c43` (after #92), which includes the shadow-harmonic change below (#85). It takes up the shadow-harmonic record's "not corrected": under a soft shadow and a wide blur the slot read up to 0.051 mm off and the outline 0.029 mm, because the paper's light curves where each profile's line is fitted. See [reference-sheet tracing](reference-sheet.md), §3 (**Shadows**), for the method and tables.

- **The model** (`shadow.fit_paper_light`). For a part thin beside its distance to the light, the light a point of paper loses is the footprint convolved with a kernel set by the light: L = P − K ∗ F. P is a quadratic; K ≥ 0 is fitted on nodes 1.1 mm apart out to 9 mm with no assumed shape, from the photo's linear light from 2.5 σ to 15 mm round the part, with the photo's blur applied and the step's own tail subtracted. Its smoothness weight is the one that best predicts the 1.5 mm of paper nearest the edges from the rest.
- **The level** (`sheet._modelled_level`). Each profile's paper is the model's light plus a line fitted to the residual, and the level is the blurred step's exact value at the edge, A/2 + ∫₀^∞ B φ. Without a shadow it is the line method.
- **Adequacy.** The model is used only if it predicts the held-out band within 2 % of the paper's light beyond the fit's residual. Over 19 rendered cases every shadow it improved stayed under 1.5 %; the long light's sharp-edged shadow gave 2.7–5.4 % and is left to the line, and the trace says so.
- **Not adopted, and why:**
  - A quadratic per profile: Ø6 0.078 mm off without a shadow.
  - Choosing, ring by ring, whichever paper model better predicted the window's inner half from its outer half: it kept the model on the long light, where the failure is inside 2.5 σ.
  - A per-profile switch by window residual: no gain.
  - A 2-D half-plane correction for the blur along an edge: round a hole the tangent line runs into the material, and Ø6 got worse.
- **Shadows the model was not written for.** The renderer gained `shadow_kernel` (test-only): a contact shadow, a disc lamp, two lights and a long light. Mean worst errors over seeds 201–206, Ø6, Ø22, slot, position, outline in µm:
  - Contact shadow, 3 px: 77.5, 77.4, 75.0, 13.3, 89.5 → 33.3, 46.6, 45.3, 14.3, 55.8.
  - Two lights, 1 × 3 px: 31.5, 31.6, 73.9, 15.5, 68.6 → 9.8, 17.6, 37.7, 16.0, 36.8.
  - Disc lamp, 1 px: 4.2, 5.6, 9.1, 6.6, 7.1 → 3.3, 6.6, 10.2, 4.4, 8.1.
  - Long light: unchanged. No shadow: unchanged within 0.0001 mm.
- **The renderer's shadow.** 3 px blur, noise-free: Ø6, Ø22, slot 0.0141, 0.0158, 0.0244 → 0.0020, 0.0068, 0.0055 mm, outline 0.0277 → 0.0188 mm. Over seeds 201–206: 1 × 3 px slot 44.1 → 21.0 µm and outline 31.5 → 19.6 µm; the 1 px test photo 22.7 → 20.3 µm summed over the five features.
- **What got worse:**
  - **The 22° 4 mm plate's outline,** 7.1 → 10.3 µm over six seeds (0.0071 → 0.0107 mm in the table). The uncorrected shadow had offset the walls' error: without a shadow it reads 0.0119 mm either way.
  - **The small holes under a directional blur:** the diameter's error changes sign. Under 3 × 1 px turned 30° over seeds 101–112, Ø6 went from −0.005 to +0.006 mm and hole positions from 11.4 to 13.5 µm, while Ø22, the slot and the outline improved.
  - **Without a shadow,** a small fitted kernel moved noise-free directional renders by up to 0.0025 mm.
  - **The disc lamp's** Ø22 and slot, by 1 µm.
  - **The benchmark example's** worst error, 0.015 → 0.017 mm (the 22° plate's R8 corner); its median went 0.004 → 0.003 mm ([photo benchmark](photo-benchmark.md)).
  - **Time:** a trace takes 0.96 s, against 0.71 s.
- **Found on `main`, not this change.** A sharp-cornered rectangle under 3 × 1 px turned 30°, without a shadow, reads its outline 0.317 mm off on `main` at `1d32c43`; it read 0.079 mm at every merge up to #85 and 0.317 mm from #91 (`bf592fa`) on, its outline 28 vertices against 22.
- **Checks run.** `pytest` with runtime warnings as errors: **903 passed**. New tests:
  - `test_a_fitted_shadow_puts_edges_back_where_a_line_cannot`: exactly rendered scenes; the line 0.09–0.10 px outward, the model within 0.003 and 0.049 px; the contact shadow 0.22–0.25 → 0.15–0.17 px; no shadow under 0.002 px of change; a sharp shadow rejected.
  - `test_a_shadow_fitted_round_the_part_keeps_its_sizes_under_a_wide_blur`: rendered photos and the trace's notes.
  - Planted faults caught: the model off, no adequacy gate, no blur in the model, a fixed smoothness weight.
  - Ruff passed. **74 browser scenarios** passed with the system Chrome.

## A shadow's push on a hole's centre — November 12, 2026

Branch `claude/shadow-blur`, on `main` at `f1679bb` (after #77). It takes up the directional-blur record's "what got worse" below: under a soft shadow and a wide blur, hole positions read 0.021–0.027 mm off. See [reference-sheet tracing](reference-sheet.md), §3 (**Shadows**), for the method and tables.

- **The cause.** The second edge pass smooths each point's shadow correction along its ring with a Gaussian of 20 points, and a ring of fewer than 120 points was given its mean alone. A 6 mm hole is 99 points round. Its correction's first harmonic round the ring, the part that differs between the shadowed side and the other, is the shift of its centre, so each small hole kept the shadow's whole push. On the noise-free 3 px photo with the 25 % shadow, against the same photo without it, each Ø6 hole's shadowed wall read 0.04–0.06 mm further into the hole and its opposite wall up to 0.02 mm into the material.
- **The fix** (`sheet._smooth_along_ring`). The harmonic is fitted in arc length round the ring and kept with the gain max(0, 1 − 9V/|d|²), V being the variance of its estimate from a jackknife over eight sectors of the ring: one within three standard errors of zero is noise and is dropped, as before. Only the rest is smoothed.
- **Results** (worst hole position, mm): 3 px isotropic blur with the shadow 0.0273 → 0.0088; 2 px 0.0107 → 0.0038; 1 × 3 px with noise, JPEG, lens and light 0.0212 → 0.0069; 3 × 1 px turned 0°–120° on overhead and 22° photos 0.021–0.026 → 0.006–0.014; 2 × 1 px turned 37° 0.0089 → 0.0054; the tilted 1 px test photo 0.0045 → 0.0045, and with the 47 % shadow 0.0125 → 0.0111. Sizes and outlines in these renders moved by at most 0.0008 mm. Over noise seeds 101–112 of the 1 × 3 px photo the mean went from 0.0253 to 0.0147 mm: each feature's systematic error from 0.011–0.023 to 0.003–0.008 mm, its random spread (SD) from 0.004–0.007 to 0.005–0.012 mm.
- **What got worse.** On the 1 px photo over those seeds the mean hole position went from 0.0053 to 0.0055 mm (overhead 0.0053 to 0.0054 mm). Noise-free renders without a shadow can keep a small harmonic that is not a shadow's: a 6 px motion streak 0.0019 → 0.0030 mm, a 2.5 px defocus disk 0.0030 → 0.0040 mm, the 5° 4 mm plate 0.0054 → 0.0059 mm, and 1 × 1.3 px renders by 0.0001–0.0002 mm. The threshold was chosen on six seeds of the tilted 1 px photo (mean 0.0042 mm as before; 0.0052, 0.0049 and 0.0045 mm at one, two and three standard errors). The benchmark example's worst errors moved by at most 0.002 mm ([photo benchmark](photo-benchmark.md)).
- **Not corrected.** Under the same shadows and blurs the slot reads up to 0.051 mm off and the outline 0.029 mm: the paper's light is curved where its slope is fitted. With the renderer's own shadowed paper light in place of the fitted lines (a test-only oracle, not a method) the 3 px photo read its slot and outline 0.004 and 0.008 mm off, against 0.024 and 0.028 mm, so a better paper-light model would remove most of it. A quadratic fitted to each profile's paper side is not that model: it read Ø6 0.078 mm off even without a shadow or noise.
- **Checks run.** `pytest` with runtime warnings as errors: **629 passed**. New: `test_ring_smoothing_keeps_a_significant_first_harmonic` (a 0.2 px harmonic kept within 5 % in noise, at least 47 of 50 pure-noise rings dropped, arc length on unevenly spaced points) and `test_a_soft_shadow_under_a_wide_blur_keeps_the_holes_in_place` (the 3 px and 1 × 3 px photos under 0.014 mm); `test_ring_smoothing_averages_the_slope_correction_round_a_closed_ring` now checks a third harmonic against the kernel's own transfer. Planted faults caught: the harmonic dropped, kept without the significance test, and fitted in sample order. Ruff passed. **74 browser scenarios** passed with the system Chrome. A trace of the tilted photo takes 0.73 s, against 0.75 s on `main`.

## Two-way parts under a directional blur — November 13, 2026

Branch `claude/rect-regression`, on `main` at `f2e0fd6` (after #104). See [reference-sheet tracing](reference-sheet.md), §3 (**Without a covariance**), for the method and table.

- **What was reported.** A sharp-cornered 120 × 70 rectangle under 3 × 1 px turned 30°, the case the directional-blur record below left unsolved at 0.079 mm, read 0.317 mm off on `main`. Bisecting the merges put the change at `dcb14e5` (the circle-consistent final joins of #84's lineage, merged through #90): its parent `123160e` reads 0.079 mm.
- **What the change exposed.** The joins were not at fault. Its outline had been 4 lines and 2 blur-rounded corner arcs, one too short to measure (R1.52 mm). With fitted circles kept exact, that arc missed its line by 0.09 px, the join was refused and the boundary kept as a traced outline. But the fitted lines themselves stood 0.45 mm short of each other; the 0.079 mm had come from the corner arcs standing proud of them.
- **The cause.** Two edge directions cannot fit a covariance, so every edge was traced with the median width, 1.95 px, which the long sides set. The short sides' own width was 3.56 px. Their paper windows, 2.5–5 times 1.95 px out, lay inside the step's own tail, and the line read it as a slope.
- **The fix** (`edges.edge_widths_by_direction`). Without a covariance, each 30° bin's width is measured from its clean profiles, with windows of 5 times its own width. Where the bins differ by more than 15 %, each edge is searched with its own bin's width, or the nearest measured one's; curvature corrections keep the one σ.
- **With the soft-shadow model of #103.** That model blurred its kernel and the step's own tail with the one width, read the wider edges' tail as shadow beside them, and the 3 × 1 px turned rectangles read 0.028–0.040 mm off with the first version of this fix. It is now given a covariance whose spread across the two best-supported directions is their measured width (`edges._covariance_from_directions`, aligned with the first direction, its unmeasured cross term taken as 0).
- **Results.** The case reads 0.0044 mm, with its joins resolved. Of 84 rectangle and capsule cases (four shapes, seven blurs, clean, full and shadowed), 24 moved, all sharp-cornered rectangles under a directional blur; 23 improved, from 0.0088–0.553 to 0.0022–0.0202 mm, and one, an 80 × 30 rectangle under 2 × 1 px turned 45° with the shadow, went from 0.0115 to 0.0118 mm. Under 3 × 1 px along an axis a 120 × 70 rectangle read 0.547 mm off and now 0.0035 mm. The documented results, directional and turned-blur tables, the motion-streak and defocus plates and noise seeds 201–206 of six photos (tilted, overhead, 1 × 3 px, thick, contact shadow, two lights) are unchanged to the last digit.
- **Not adopted.** Tracing a corner sharp where a final join fails at an arc too short to measure. It made the case analytic again but read 0.415 mm off, as the lines were still 0.45 mm short, and once the widths were right no join failed. A first bisection had blamed #91 (`bf592fa`), but that merge sits on a side lineage without #85; `main`'s own history put the change at `dcb14e5`.
- **Checks run.** `pytest` with runtime warnings as errors: **1041 passed**. New tests:
  - `test_edge_widths_by_direction_reads_each_way_a_two_way_part_faces`: given widths; two measured directions and their mean normals, unmeasured bins, the second pass's windows, the nearest-bin rule and the shadow model's covariance.
  - `test_a_two_way_part_under_a_turned_blur_is_traced_with_each_way_s_width`: the rendered case under 0.02 mm, joins resolved, the trace's note.
  - Planted faults caught: no per-direction widths, and one width for every direction.
  - Ruff passed. **74 browser scenarios** passed with the system Chrome.

## A blur that differs by direction — November 12, 2026

Branch `claude/directional-blur`, on the slot end-cap commit below and `main` at `485da7e` (after #47). It addresses the [directional blur](validation/scientific-model-review.md#directional-blur) of the scientific model review and differs from the [directional-spread qualification](validation/directional-spread-qualification.md)'s decision, which this record does not alter: that record qualified a research diagnostic, found missed cases and unknowns, and concluded that no production correction was justified. This branch adds one, with the rules that record found missing, and tests it on that record's kinds of case. The cases come from this repository's renderer, some built for this check, so they are not the independent evaluation that record asked for; real shaken captures are still needed. See [reference-sheet tracing](reference-sheet.md), §3, for the mathematics and full tables.

- **The defect.** One median blur width served every edge. Under a 1 × 3 px sensor blur Ø6 read 0.067 mm off overhead and 0.080 mm at 22°; a 3 × 1 px blur did not trace, and one turned 30° read Ø6 0.138 mm and the outline 0.337 mm off.
- **Measurement.** An edge's width across normal n is σₙ² = nᵀSn for a Gaussian blur of covariance S; `edges.edge_covariance` fits S by least squares to clean single-step profile widths. Every hole of the 1 × 3 px render gave the same S, fitting each profile within 0.03 px.
- **The curvature finding.** Circles first corrected with S's tangential variance averaged round them, tr S / (4R), still read the small holes 0.10 px large; on exactly blurred holes the true shrink was 0.77 of that at every radius. The edge is set by the variance of the tangential component *given* the normal one, det S / nᵀSn, which averages √det S round a circle. Predicted shrinks of 0.192, 0.096 and 0.048 px for holes of 17, 34 and 68 px matched the exact contours' 0.196, 0.097 and 0.048 px; the research record's experiment derived the same term. Curvature corrections take σ = (det S)^¼.
- **The qualification's findings, and the rules that answer them.**
  - *Unbalanced orientation:* a direction counts only with 15 clean profiles in a 30° bin, three counted bins are required, and counted bins weigh the same. A sharp-cornered rectangle, isotropic or not, is never fitted. On a rendered tilted photo turned 45°, an unweighted fit followed the outline's two dominant directions, left another bin 11.5 % off and was rejected (Ø6 then 0.057 mm); weighted, that bin is 7 % off and the photo traces within the limits.
  - *Minority disagreement hidden in a pooled statistic:* each bin's median relative variance residual is judged alone, against 10 % and three of its standard errors, on the final pass only (the first pass's windows suit the isotropic guess). Bins of 30° do not see a variation that repeats within one.
  - *Sampled corners and thin features:* profiles that fall back after their rise or overshoot are left out. A thin circular-segment hole on an evenly blurred photo had read 2.45 times wider one way and switched the trace by direction.
  - *False flags on isotropic photos:* rendered photos up to 22° fit 1.00–1.05 and keep one width (the switch is at 1.15); the documented table moves by at most 0.0005 mm, from the widened blur window.
- **Results on that record's kinds of case** (outline error in mm, `main` in brackets): sharp rectangle 0.0036 (0.0036) isotropic, 0.0084 (0.0375) at 1 × 3 px, 0.079 (0.079) at 3 × 1 px turned 30°, unsolved; R8 rectangle 0.0073 (0.0378) and 0.0047 (0.420); capsule 0.0040 (0.0344) and 0.0034 (0.440); motion streaks of 6 and 10 px, which pass the adequacy rule though not Gaussian, 0.0137 (0.356) and 0.0257 (0.0136), with Ø6 0.0029 (0.122) and 0.0031 (0.086); defocus disks keep one width.
- **Also found.** `edges.edge_sigma` read plateaus in a fixed ±8 px window and measured a 3 px blur 11 % narrow; the window is now widened to 5 σ. An isotropic 3 px blur at 22° reads its outline 0.018 mm off, where it read 0.057 mm.
- **What got worse.** Under the 25 % shadow with a wide blur, hole positions: 0.016 → 0.021 mm on the 1 × 3 px realistic render, 0.011 → 0.022 mm with a 3 × 1 px blur turned 30° (whose Ø6 and outline went from 0.138 and 0.337 to 0.004 and 0.022 mm), 0.019 → 0.027 mm with an isotropic 3 px blur; the 1 × 3 px render's slot 0.029 → 0.051 mm; and the 10 px motion streak's outline 0.014 → 0.026 mm. The paper's slope is fitted over 2.5–5 σₙ, which with the blur measured right reaches the cast shadow's own edge, where its light is curved. A trace takes 0.82 s against 0.67 s.
- **A crash fixed.** A thick part at 22° under a 1 × 3 px blur had a hole fitted as a zero-length line and an arc closing on itself, which stopped the trace; such a ring now keeps its traced outline.
- **Checks run.** `pytest` with runtime warnings as errors: **627 passed**. New: `test_a_directional_blur_shrinks_a_circle_by_its_geometric_mean_variance` (exact blurred holes), `test_the_blur_covariance_needs_three_supported_directions_and_must_fit_each` (support and adequacy rules on given widths), and `test_a_directional_blur_is_measured_by_direction_and_stays_within_limits` (rendered 1 × 3, 3 × 1, turned and tilted blurs within the limits; the thick tilted case traces). Planted faults caught: no covariance, the quadratic mean in place of the geometric, isotropic slot caps, a fixed width window, one σ in the level search, no bin rule, no adequacy rule, and an unweighted fit. `tests/test_support_transport.py`'s stub asserted a scalar blur; it now accepts one per point. Ruff passed; browser scenarios as recorded in the evidence table.

## Slot end caps placed with their radius fixed — November 11, 2026

Branch `claude/slot-caps`, on `main` at `5c07d0f` (after #46; the figures below were taken on `eec45d0` and are unchanged on `5c07d0f`). See [reference-sheet tracing](reference-sheet.md), §7, for the method.

- **The defect.** The 24 × 8 slot read 0.018–0.022 mm long in the 5° and 9° photos of the 4 mm plate, with its radii right to 0.003 mm: the end caps' centres were too far apart. Each cap is part top edge (rescaled by the parallax correction) and part bottom edge (beside the refined wall). Mapped against the true slot on a clean render, the top-edge points read 4–6 µm into the hole and the bottom-edge points 4–8 µm into the material, beyond the caps' 10 µm blur shrink. The cap's centre along the slot came from the arc's free three-parameter fit, which couples it with the radius, so that uneven pattern moved it.
- **The fix** (`fitting._end_cap_axial`). The radius stays half the spacing of the sides, and only the centre's place along the slot is fitted, to the blurred radius r − s(r), without the points within 2.5 σ of the tangent points.
- **Why it is better.** Over a half turn the free fit's axial centre has a variance of 1/(½ − (2/π)²) = 10.6 noise units, against 2 with the radius fixed: 2.3 times the standard deviation. On blurred slot outlines with noise of 0.05 px correlated over 4 points, the slot length's spread fell from 0.032 to 0.017 px. With one whole side moved out by 0.1 px, as a wall or a shadow on one side does, the length is 0.064 px off, where it was 0.104 px. With only one flank of each cap moved by 0.1 px and the side line left exact, the free fit does better (the length 0.002 px off, against 0.126 px); a real photo moves the side with its flank.
- **Rendered photos.** Slot error (the larger of length and width) and hole position, in mm, before → after:

  | Photo | Slot | Hole position |
  | --- | --- | --- |
  | 9° tilt, 4 mm, shadow | 0.0175 → 0.0074 | 0.0097 → 0.0069 |
  | 9° tilt, 4 mm, no shadow | 0.0223 → 0.0056 | 0.0057 → 0.0032 |
  | 5° tilt, 4 mm, shadow | 0.0184 → 0.0021 | 0.0062 → 0.0054 |
  | Overhead, 4 mm, height from the holes | 0.0135 → 0.0086 | 0.0078 → 0.0084 |
  | 22° tilt, lens, shadow (thin) | 0.0073 → 0.0073 | 0.0093 → 0.0044 |
  | 4000 × 3000 overhead, ideal light | 0.0025 → 0.0053 | 0.0029 → 0.0031 |

  The slot's centre is one of the six position points, hence the position changes. The 9° slot's remaining 0.0074 mm is its width, from the side lines. The 4000 × 3000 overhead slot is within the length's spread between noise seeds: over seeds 3, 11 and 19 it read 0.0015, 0.0004 and 0.0042 mm, against 0.0020, 0.0028 and 0.0080 mm; on the 2400 × 1800 overhead photo, 0.0005, 0.0054 and 0.0005 mm, against 0.0074, 0.0062 and 0.0051 mm.
- **Photo benchmark example.** The slot length's worst went from −0.007 to −0.015 mm, in the 9° photo, whose slot width reads −0.015 mm with either fit: that photo's slot edges lie about 7.5 µm inside the true edge all round, which shortens a slot by twice that. The free fit's −0.004 mm there came from errors that cancelled. Median, 95th percentile and worst are unchanged (0.004, 0.014 and 0.015 mm).
- **A tone-curve finding, not adopted.** A camera saving with a plain 1.8 gamma leaves the overhead photo 0.114 mm off (§3). A blurred edge is point-symmetric in linear light, so the decoding curve could in principle be fitted to make edge profiles symmetric (radiometric calibration from edges, after Lin and others, 2004). A power correction xᵏ applied after the sRGB decoding brings the errors under 0.01 mm at κ = 0.79 (gamma 1.8) and 0.96 (gamma 2.2), and the exact mid-level needs 0.785 and 0.967. The most symmetric power is a different one, 0.731 and 0.849, because an sRGB-decoded gamma curve is not a power; it would leave edges 0.05–0.09 σ off. Saved-domain noise and JPEG also bias a symmetry statistic. Within one pair of tones any monotone curve can be matched by moving the edge, so a two-tone scene cannot determine the curve without a model of real camera curves, which needs many tone pairs (Grossberg and Nayar's empirical response model). Nothing was changed.
- **Checks run.** `pytest`: **594 passed** on `5c07d0f` (509 on `eec45d0`). New: `test_slot_end_caps_are_placed_with_their_radius_fixed`, which fails with the free fit's centre. Ruff passed. All 74 browser scenarios passed with the system Chrome.

## Camera height from the holes' roundness — November 11, 2026

Branch `claude/camera-height`, on the narrow-wall commit below. It follows up that record's "what got worse". See [reference-sheet tracing](reference-sheet.md), §5, for the method.

- **The defect.** In a frontal photo the sheet fixes neither the focal length nor the camera height. Without EXIF a typical 26 mm lens was assumed: 9 % off for the rendered 28.6 mm lens at 440 mm, which left the 4 mm plate's outline 0.105 mm off, and 35 % off for a 40 mm lens at 600 mm (0.43 mm).
- **The fix** (`edges.roundness_focal`). A hole's near side is traced on the top edge and its far side on the bottom edge, so with a wrong height the corrected hole is stretched along the direction from the nadir. The focal length whose pose makes the round holes round is searched over 10–200 mm, the walls are refined again with that camera, and the trace says so. A slot, or any hole that is not round, is left out.
- **Exact silhouettes.** Holes drawn as the overlap of a bottom outline and its magnified top outline give the focal length within 0.05 % (0.009 % measured). A hole centred on the nadir, or no round hole, determines nothing.
- **Rendered overhead photos of the 4 mm plate** (worst errors in mm; Ø6, Ø22, slot, hole position, outer; camera height found against the true one):

  | Photo | Lens assumed (narrow-wall commit) | Height from the holes | Height (mm) |
  | --- | --- | --- | --- |
  | 28.6 mm lens, 440 mm, shadow | 0.0361, 0.0074, 0.0257, 0.0256, 0.1058 | 0.0077, 0.0054, 0.0135, 0.0078, 0.0047 | 437.2 / 440.0 |
  | Same, no shadow | 0.0351, 0.0083, 0.0264, 0.0262, 0.1079 | 0.0069, 0.0057, 0.0137, 0.0057, 0.0088 | 436.4 / 440.0 |
  | 24 mm lens, 380 mm | 0.0220, 0.0059, 0.0081, 0.0245, 0.1043 | 0.0047, 0.0075, 0.0081, 0.0077, 0.0087 | 381.0 / 380.0 |
  | 40 mm lens, 600 mm | 0.1250, 0.0140, 0.0685, 0.0913, 0.4289 | 0.0033, 0.0040, 0.0125, 0.0163, 0.0347 | 623.4 / 600.0 |
  | Noise seed 3 | 0.0371, 0.0084, 0.0231, 0.0238, 0.1041 | 0.0008, 0.0060, 0.0077, 0.0078, 0.0250 | 448.5 / 440.0 |
  | Noise seed 11, no shadow | 0.0323, 0.0093, 0.0067, 0.0259, 0.1075 | 0.0046, 0.0067, 0.0053, 0.0071, 0.0100 | 435.7 / 440.0 |

  The longer lens's camera is farther away, where the parallax it measures is smaller, so its height is 3.9 % off. Photos whose focal length the sheet or EXIF gives are unchanged.
- **The narrow-wall record's inference holds.** With the height from the holes, hole positions on the overhead photo read 0.0078 mm, against 0.0256 mm with the assumed lens: the guessed height had made them worse, not the wall model.
- **Photo benchmark example.** Median absolute error 0.004 mm, 95th percentile from 0.033 to 0.014 mm, worst from 0.105 to 0.015 mm; the overhead photo's camera height is found as 444.5 mm for 440 mm.
- **Not verified.** The holes are assumed round; a hole made oval along the direction from the nadir would bias the height. A part without round holes still uses the assumed lens.
- **Zero blur.** #39 made the edge levels fall back when `edges.edge_sigma` returns 0. The wall refinement, now `reference._refine_walls`, divided by the same σ: its weights came out NaN and happened to leave the points alone, with numpy's warnings. It now returns the points as traced (`test_wall_refinement_leaves_points_as_traced_without_a_measured_blur`, which fails without the guard).
- **Checks run.** `pytest`: **508 passed**. New: `test_the_camera_height_makes_thick_holes_round_again`, the zero-blur test above; `test_frontal_photo_without_exif_finds_its_camera_height_from_the_holes` replaces the test that allowed half as much again as the limits for the assumed lens, and holds two lenses to the plain limits. Four planted faults were each caught: a slot kept in the fit, no flatness test, no parabola refinement, and the estimate found but not used. Ruff passed. All 74 browser scenarios passed with the system Chrome. The height search adds about 0.1 s to a frontal trace without EXIF.

## Near-frontal wall tone and cubic blur measurement — November 11, 2026

Branch `claude/narrow-walls`, on `main` at `5588a52` (the browser scenarios on `de6f65a`; the one change between, #39, touches only a zero-blur fallback). It addresses the near-frontal regression recorded in the next section. See [reference-sheet tracing](reference-sheet.md), §3 and §5, for the mathematics.

- **The defect.** At 5° tilt the 4 mm plate's walls are under 2.5 σ almost everywhere. No wall tone was measured, so nothing was corrected: Ø6 read 0.0205 mm off and the slot 0.0466 mm. A narrow band on its own confounds the wall tone with the edge offset.
- **The fix** (`edges.pooled_wall_tone`): one tone shared by up to 160 bands of 1–3.5 σ, the one that minimises their total fixed-tone residual. For each edge offset a band's residual is exactly quadratic in the tone (`edges._wall_tone_parabolas`), so the search takes about 0.02 s; written as repeated fits it took 1 s, and the refactor agrees with them to 2 × 10⁻⁹ px. Where the minimum is flat or at an end of the range, the old bound is noted instead.
- **What the first version found.**
  - On exact profiles the tone came out at 16.8 for 15, with edges 0.014 σ off. The two-step fit read its profiles by bilinear sampling, which is off by up to 2.1 grey levels in 200 at a blurred edge's shoulders. With Keys cubic sampling the tone is 15.11 and the edges are within 0.001 σ.
  - Cubic profiles alone made the rendered photos worse (5° Ø6 from 0.0068 to 0.0116 mm), until the blur was measured the same way. `edges.edge_sigma` also read bilinear profiles. Bilinear sampling adds a variance of 1/6 px² on average, so on exactly blurred edges it read σ 2.2–4.2 % high at 1.6 px and up to 8.4 % at 1.2 px, against 0.6 % and 2.3 % with cubic sampling. Every model that takes σ had been given the larger blur. The benchmark example's reported blur drops by 2.7 %.
  - Bands under σ are left out. On noise-free profiles under 0.4 σ, cubic sampling's 0.3-level error alone made a false minimum (186 for 15, edges 0.18 σ off) that the flatness test passed.
- **Rendered photos** (worst errors in mm; Ø6, Ø22, slot, hole position, outer):

  | Photo | `main` | This branch |
  | --- | --- | --- |
  | 5° tilt, 4 mm, 25 % shadow | 0.0205, 0.0130, 0.0466, 0.0125, 0.0072 | 0.0068, 0.0025, 0.0184, 0.0062, 0.0063 |
  | 5° tilt, 4 mm, no shadow | 0.0161, 0.0134, 0.0448, 0.0111, 0.0028 | 0.0042, 0.0053, 0.0189, 0.0052, 0.0020 |
  | Overhead, 4 mm, focal length from EXIF | 0.0159, 0.0099, 0.0305, 0.0164, 0.0203 | 0.0009, 0.0049, 0.0105, 0.0087, 0.0193 |
  | Overhead, 4 mm, phone lens assumed | 0.0505, 0.0138, 0.0475, 0.0149, 0.1048 | 0.0361, 0.0074, 0.0257, 0.0256, 0.1058 |
  | Tilted 47 % shadow (blur measurement only) | 0.0018, 0.0093, 0.0155, 0.0150, 0.0101 | 0.0006, 0.0086, 0.0143, 0.0144, 0.0088 |

  On the other documented photos ([reference-sheet tracing](reference-sheet.md), results) most figures improve slightly. The largest increase is 0.0015 mm: Ø6 on the tilted 2400 × 1800 photo, from 0.0021 to 0.0036 mm.
- **Photo benchmark example.** Median absolute error from 0.005 to 0.004 mm, 95th percentile from 0.043 to 0.033 mm, worst 0.104 to 0.105 mm (the overhead photo's outline).
- **What got worse.** Overhead with an assumed lens, hole positions go from 0.0149 to 0.0256 mm, and the benchmark example's centre distances from −0.015 to −0.035 mm at worst (the overhead photo). The likely cause is the guessed camera height: the parallax correction misplaces each hole's near side, and the wall's pull on its far side had partly offset it. With the focal length from EXIF, positions improve from 0.0164 to 0.0087 mm. This is inferred from that comparison, not isolated.
- **Tests changed.**
  - `test_two_step_wall_model_is_unbiased_with_a_known_wall_tone_and_degenerate_without` had shown the free fit's degeneracy through bilinear sampling's error. It now adds half a grey level of noise: the free fit's edges scatter by 0.14 σ, the fixed-tone fit's stay within 0.01 σ.
  - `test_inside_and_outside_fillets_of_an_l_shaped_plate` allows 0.012 mm (was 0.01 mm), and under half each fillet's reported uncertainty. At the 2.5 px blur the inside R3 fillet reads 0.011 mm large. Given the true blur it reads 0.0106 mm large in this pixel phase and 0.0001 mm with the plate moved 0.37 px. That is the test renderer's discrete blur of edges on pixel boundaries, which the 1.2 % larger bilinear blur had offset.
  - The sheet-reference browser scenario's provisional width, before a thickness is entered, now accepts 120–123 mm (was 120–121 mm). Traced without a thickness, the 4 mm part's silhouette is its top and bottom faces together. `main` kept that outline as traced and aligned it at 7.44°; the branch fits it as arcs and lines and aligns it at 6.47° (true 8.00°). With the thickness entered both trace 120 × 70 within 0.1 mm, which the scenario still checks.
- **Checks run.** `pytest`: **505 passed**. New: `test_one_wall_tone_shared_by_narrow_bands_is_recovered`, `test_edge_blur_is_measured_without_the_samplers_own_blur` and `test_a_near_frontal_thick_photo_estimates_its_wall_tone_from_narrow_bands`. Five planted faults were each caught: bilinear profiles in the two-step fit or in the blur measurement, no band rule, no flatness test, and no parabola refinement of the tone. Ruff passed. All 74 browser scenarios passed with the system Chrome. A near-frontal trace takes 0.73 s, against 0.68 s on `main`.

## Edge levels follow a shadow's slope — November 11, 2026

Branch `claude/sloped-levels`, on `main` at `76f03fc`. The figures below were taken on `47e3352`; the changes since touch no tracing code. It implements the roadmap item "edge levels that follow a shadow's slope". See [reference-sheet tracing](reference-sheet.md), §3, for the mathematics.

- **The defect.** A soft shadow brightens the paper away from an edge. The edge's mid-level, the mean of the medians at the profile's two ends, then sat too far out, about 2.7 σ² b / (b₀ − a). On the tilted rendered photo a shadow removing 25 % of the light put Ø22 0.026 mm off, and one removing 47 % 0.054 mm.
- **The fix** (`sheet.half_level_search` with σ, used in the second edge pass):
  - The paper side's light is fitted as a line beyond 2.5 σ, after removing the step's own blurred tail, and the material side keeps a flat median.
  - The level, (A(e) + B(e))/2 + (b₁ − a₁) σ/√(2π), is exact at the edge for a Gaussian-blurred step between linear plateaus.
  - The correction from the median crossing is smoothed along each ring over 20 points.
- **How it was settled.**
  - Fitting both sides read a thick part's narrow wall as a slope, so the material side keeps its median. Which side is paper comes from the classified mask 3 σ out.
  - Fitting one side alone read the step's own tail as a slope (0.011 px on a blurred hole), so the tail is removed first.
  - Without smoothing, small features got noisier. A slope-significance shrinkage gave back much of the correction (Ø22 0.0078 mm under the shadow), and 20-point smoothing did best.
- **Exact profiles.** On sloped profiles the crossing is within 0.002 px of the edge, flat plateaus included (the end medians: 0.003 px off flat, up to 0.18 px on the slopes). On blurred discs of 7.5–55 σ the radius is within 0.005 px of the blur-curvature series, and closer to it than the medians.
- **Rendered photos.**
  - Over six noise seeds of the tilted photo with the 25 % shadow, the mean errors went from 0.0103, 0.0244, 0.0290, 0.0044 and 0.0234 mm (Ø6, Ø22, slot, position, outer) to 0.0026, 0.0055, 0.0126, 0.0054 and 0.0046 mm. Without a shadow, and overhead, they are unchanged within 0.002 mm.
  - On the documented photos, the 22° photo of the 4 mm plate went from 0.0249 to 0.0058 mm on Ø22 and from 0.0173 to 0.0067 mm on the outline; the 4000 × 3000 tilted photo from 0.0103 to 0.0012 mm on Ø22.
- **What got worse.** The 5° photo of the 4 mm plate, whose walls are too narrow to model: Ø6 from 0.0078 to 0.0205 mm and the slot from 0.025 to 0.047 mm. There the shadow's outward push had cancelled the walls' inward pull; without a shadow the old trace already read Ø6 0.013 mm and the slot 0.042 mm. The photo benchmark's overhead example (4 mm thick) reads its outline 0.10 mm short, where it read 0.09 mm. That trace's notes already give the walls' bound.
- **Checks run.** `pytest`: **501 passed**. New: `test_sloped_plateau_levels_put_the_crossing_on_the_edge`, `test_ring_smoothing_averages_the_slope_correction_round_a_closed_ring` and `test_a_soft_shadow_no_longer_pushes_edges_out`, which replaces the deep-shadow test that bounded the old bias (its "tighten the bounds when this is improved"). The new shadow test fails with `main`'s edge tracer. Ruff passed. All 74 browser scenarios passed with the system Chrome. A trace of the rendered tilted photo takes 0.59 s, against 0.62 s on `main`.

## Rounded polygons are not taken for circles — November 11, 2026

Branch `claude/circle-gate`, on `main` at `363f295` (after the renderer fix below). It resolves the second item found and not fixed in the exact-corner entry below.

- **The defect.** `fit_ring` takes a whole ring as one circle when a circle fits it within max(tol, 1 % r) RMS. The radius-relative allowance keeps slightly out-of-round holes circles, but a rounded polygon passes it too. A rendered 12-gon on a 45 mm circle with R12 corners lies 1.95 px (0.39 mm) RMS from its best circle, eight times the line tolerance, and was exported as one cylinder.
- **The fix.** A ring that passes only by the allowance, not within the line tolerance itself, is also described as lines and arcs, and that description wins when it has straight edges and its worst residual is under a third of the circle's.
- **After.** The 12-gon with R12 corners and a 16-gon with R15 corners are their lines and arcs. The 12-gon's radii are within 0.033 mm. The 16-gon's 157.5° fillets are within 0.063 mm, where the reported standard deviation is 0.285 mm, because the outline moves only 0.02 times a change of radius. A rendered disc and holes 1 % and 2 % out of round stay circles.
- **Checks run.** `pytest`: **474 passed**. Both cases of the new `test_a_rounded_polygon_close_to_a_circle_is_not_taken_for_one` fail without the fix. Ruff passed.

## Exact coverage in the test renderer — November 11, 2026

Branch `claude/edge-orientation`, on `main` at `5cebd27`. It resolves the first item found and not fixed in the exact-corner entry below.

- **The finding.** That entry blamed the sub-pixel tracer for placing edges along the pixel axes and along the diagonals about 0.03 px apart. The cause is the test renderer instead. `synthetic.coverage` sampled each pixel's coverage on eight sub-rows, exact along each sub-row and quantised across them. At rational slopes, where every pixel along an edge has the same sub-pixel phase, that quantisation does not average out: square edges at 45° and at 26.6° (slope ½) read 0.012 to 0.027 px out or in, depending on the phase, against at most 0.003 px at other angles.
- **How it was found.** An analytically blurred square, sampled at pixel centres with no rendering, traces within 0.003 px at every angle and phase tried: 0°, 26.6°, 44° and 45°, each at four sub-pixel shifts. The rendered square showed the offset, and it shrank five- to eightfold with 64 sub-rows.
- **The fix.** `coverage` now accumulates each edge's exact signed area per pixel, as a polygon rasteriser does, so the coverage is exact. Against shapely's area of each pixel square it agrees to 3 × 10⁻¹⁶ over 3000 random pixels of a turned plate with a hole and a slot, crossing the image border. It renders that plate in 5 ms. Rendered square edges now read within 0.004 px at 45° and 26.6° at either phase. The octagon's 135° R4 fillets read 0.022 mm small, where they read 0.068 mm small before, within the reported ± 0.078 mm.
- **What moved.**
  - The documented rendered-photo accuracy figures (`docs/reference-sheet.md`, results) move by at most 0.002 mm, the largest the 4000 × 3000 overhead slot from 0.0032 to 0.0015 mm; the table now shows the exact-coverage run.
  - The fillet uncertainty's 0.03 px systematic edge allowance (`fitting.EDGE_SYS_SD`) is kept, now stated as an allowance for what rendering leaves out (demosaicing, JPEG, a lens blur that is not Gaussian), not as a measured tracer offset.
  - A rendered triangle's sharp 60° corners now bound any fillet under R0.59 mm, where it was under R0.5 mm. At an acute tip the tracer's local level cannot reach both plateaus, its points sit a little off the half-level, and their residual sets the bound. The test allows R0.75 mm there and keeps R0.5 mm at right and wider corners.
- **Checks run.** `pytest`: **472 passed**. The new `test_rendered_coverage_is_exact_and_edges_keep_their_place_at_any_phase` fails with the earlier sub-row coverage. Ruff passed.

## Corner sweep script — November 11, 2026

Branch `claude/corner-sweep`, on `main` at `48e17d2` (after the fillet-corner change below). It adds `scripts/corner_sweep.py` and `make corner-sweep`, the exact-blur corner sweep behind the entry below, so that its figures can be reproduced.

- **What it does.** It blurs filleted pentagons (corners of 60°, 90°, 120° and 150°; r = 5 to 80 px; σ = 1.6 and 2.5 px) in the continuum by vertical slices, independently of `fitting.corner_level`. It traces each half-level outline exactly and runs it through `backend.reference`'s fitting chain with snapping on. It reports the worst radius error per corner angle in units of the blur shrink, the corners lost, and the corners reported sharp whose bound is below their true radius; either of those makes the exit status 1. `--backend PATH` runs another checkout's fitting chain; `--quick` runs four cases.
- **Reproduced.** On this branch: 0.00, 0.01, 0.03 and 0.28 s at 60°, 90°, 120° and 150°, no corner lost, five small 150° fillets reported sharp with bounds of 6.42, 7.95 and 8.04 px against true radii of 5, 5 and 8 px; exit status 0. With `--backend` on `main` at `dd65399`: 1.1, 2.5, 8.0 and 19.3 s, and two corners lost (a 150° R40 px and a 120° R12.5 px corner at σ = 2.5 px); exit status 1. Each run takes about four minutes.
- **Checks run.** `tests/test_corner_sweep.py` checks the script's integral against the closed form at a disc's centre (to 10⁻¹⁰), a straight edge's half-level (to 10⁻⁸ px), and one case's fit; it takes about six seconds. `pytest`: **457 passed**. Ruff passed.

## Exact blurred corners, two-chord arcs and sharp corners — November 11, 2026

Branch `claude/fillet-corners`, on `main` at `ae69552`. Its "before" figures were taken on `dd65399`, which has the large-radius and stub fixes below; the bed-placement change after it touches no tracing code. See [reference-sheet tracing](reference-sheet.md), §4 and §7, for the mathematics.

- **How it was found.** The fillet-radius entry below left corners other than right angles unverified. An exact continuum blur of filleted polygons (from the 2026-11-10 study, now `scripts/corner_sweep.py`, `make corner-sweep`) traced corners of 60° to 150°, and the pipeline's fitting chain was run on those outlines. That showed four defects. Every "before" figure here is `main` at `dd65399`, with the large-radius and stub fixes.
- **Defect 1: wide corners.** The disc shrink s(r) holds only in the middle of a long arc. On exact outlines, fillets read up to 19 s large at 150° and 8 s at 120°, and nothing flagged them. (Before the stub fix, which refits small arcs on their points between the lines, it was 49 s, and rendered 150° R4 corners were up to 1.9 mm off.)
- **Defect 2: two-chord arcs.** An arc cut into only two chords goes back to two lines under the large-radius fix's rule that one chord is not an arc. A 150° R40 px corner at σ = 2.5 px and a 120° R12.5 px corner lost their arcs, moving the outline 1.4 and 1.9 px.
- **Defect 3: tilted edges.** Douglas–Peucker hands each line the start of the next arc. Beside large radii that tilted the edges (0.24° beside R80 px), snapping kept the tilt, and fillets built on those edges read up to 2.5 s off at 90° and 8 s at 120°.
- **Defect 4: sharp corners.** Blur rounds a sharp corner, and it was fitted as a fillet: R0.4 to R1.1 mm on rendered sharp plates, exported as cylinders.
- **The fixes** (`backend/fitting.py`):
  - Fillets are refined against the exact blurred corner (`corner_level`), on the arc and the edges out to 5 σ. Each gets a standard deviation that carries noise, its measured correlation, a 5 % blur uncertainty and a 0.03 px systematic edge error.
  - A fillet the photo cannot tell from a sharp corner is traced sharp, with a bound on any fillet there.
  - After the large-radius rule, runs along one circle that no line fits, whose straight-looking edges each bow along that circle, are marked curved (`_curved_runs`). The bow test keeps the facets and flats that rule keeps as lines.
  - Lines are refit on their straight parts before snapping (`refit_lines`).
  - Undetermined radii and sharp corners are named in the trace's notes and warnings, each note within the profile's 300-character limit.
- **Exact outlines, before and after.** Worst radius errors in units of s over 24 cases (σ = 1.6 and 2.5 px, r = 5 to 80 px):

  | Corner | Before | After |
  | --- | --- | --- |
  | 60° | 1.1 s | 0.00 s |
  | 90° | 2.5 s | 0.01 s |
  | 120° | 8.0 s | 0.03 s |
  | 150° | 19 s | 0.28 s |

  Two corners lost their arc before, their edges meeting with no warning; none does after. Five small 150° fillets (r ≤ 3.2 σ) are traced sharp, each with a bound above its true radius. These are the counts of `make corner-sweep`, which takes every corner into account; an earlier summary that left out cases with a lost corner gave 16 s and 0.22 s for 150°.
- **Rendered plates, before and after** (5 px/mm, traced with snapping on):

  | Plate | Before | After |
  | --- | --- | --- |
  | 120 × 70, R20, 0.34 mm blur | 0.006 mm | 0.002 mm |
  | 120 × 70, R30, 0.34 mm blur | 0.005 mm | 0.001 mm |
  | 12-gon (150°), R4, 0.32 mm blur | 0.13 mm, no uncertainty | 0.11 mm (reported ± 0.19) |
  | Octagon (135°), R4, edges on the pixel axes | −0.070 mm | −0.068 mm (reported ± 0.078) |
  | Hexagon (120°), R3 | 0.014 mm | 0.014 mm |
  | L-plate, inside and outside R8 | 0.003 mm | 0.003 mm |
  | Sharp 120 × 70 plate | four R0.4 to R0.6 mm fillets | sharp, any fillet under R0.23 mm |
  | Sharp hexagon, turned | six R0.6 to R1.1 mm fillets | sharp, any fillet under R0.45 mm |
  | Sharp plate, 0.5 mm blur | four R1.1 mm fillets | sharp, any fillet under R0.28 mm |

  On the photo benchmark's three rendered photos the R8 row is unchanged (+0.005 mm). The slot width moved from −0.023 to −0.021 mm, because its sides are now fitted without their end caps' first points.
- **Statistics.** Over forty tracings with 0.1 px noise correlated over four points, radii are unbiased within four standard errors. The reported standard deviation is 1.3 to 1.4 times the observed spread, and under half without the measured correlation. At 150° with R8 px fillets the photo cannot resolve the radius (observed spread 10 px); the fit names those fillets in every tracing, with a linearised standard deviation that understates the spread, so the note says "or more".
- **Checks run.** `pytest`: **456 passed**, none skipped (OpenSCAD is installed on this workstation). 25 tests are new: 14 in `tests/test_fidelity_math.py` and 11 in `tests/test_sheet_reference.py`. The large-radius fix's tests pass unchanged. In the stub fix's `test_a_stub_cut_off_a_straight_edge_is_fitted_as_part_of_it`, the snapped case now expects the plate's three blur-rounded right angles to be sharp, each with a bound under 0.6 mm on any fillet, in place of arcs under 0.6 mm. Each of seven faults planted in this change, one at a time, failed at least one test: no two-chord runs, chords not required to bow, no systematic edge term, the disc model only, a wrong sign in the corner integral, noise correlation ignored, and lines not trimmed at arcs. Ruff passed. The two reference-sheet, eight workbench and two placement browser scenarios passed with the system Chrome; the others were not re-run. `make freecad` was not run (FreeCAD is not installed on this workstation). A full trace of the rendered plate takes 0.65 s at 2400 × 1800 and 1.89 s at 4000 × 3000, against 0.57 and 1.72 s on `main`.
- **Found and not fixed.**
  - The sub-pixel tracer places edges along the pixel axes and along the diagonals about 0.03 px apart. A 135° corner magnifies that twelve times, so the octagon's fillets read 0.07 mm small; the systematic edge term carries it into the reported uncertainty. (Later traced to the test renderer, not the tracer: see "Exact coverage in the test renderer" above.)
  - The circle gate (RMS within 1 % of the radius) accepts a rounded 12-gon with R12 corners on a 45 mm circumradius as one circle.
  - With snapping off, short free arcs at wide corners are still biased; they are only named.
- **Not verified.** No real photo. A real lens's blur is not exactly Gaussian, and the model assumes it is.

The [suggested split-plan record](validation/split-plans.md) covers the subsequent
bounded search for the fewest fitting pieces, explicit apply/rebuild behavior
and preservation of measurements and exports.

The [curved-placement record](validation/curved-placement.md) covers conservative
fitted-curve enclosures, CAD-solid witness checks, and measurements independent
of export triangulation.

## Continuous-angle bed placement — November 11, 2026

Branch `codex/analytic-bed-placement`, based on `main` at `dd65399`, in an
isolated local worktree. The original checkout on `codex/slicer-integration`
was preserved. See [the derivation](research.md#continuous-angle-rectangular-placement)
and [user controls](print-planning.md).

- Reproduced before the change: a 125 × 10 × 4 mm bar was reported too large
  for a 100 × 100 mm usable rectangle because only 0° and 90° were checked.
  The new solver finds 45°, with a 95.459415 × 95.459415 mm footprint.
- Exact-fit synthetic rectangles rotated by 0.1234567°, 17.1234567°,
  67.8912345° and 123.456789° are recovered without an angle grid. Each is
  refused when both bed dimensions are reduced by 0.0001 mm.
- Thirty seeded polygon cases retain constructed feasible placements; random
  beds are compared with 3601 independently sampled angles. Returned witnesses
  are also checked with Shapely rotation. This checks software containment,
  not photographic or manufacturing accuracy.
- Real CAD builds of single and split bars preserve dimensions, volume, source
  recipes and export orientation. Applying each suggested turn to its actual
  output mesh independently satisfies the selected envelope. Both slicer
  manifests and the split manifest preserve the same placement result.
- Fitted curves retain a conservative solid-bounds check. An unsuccessful XY
  enclosing-rectangle check reports unknown; no sampled polygon is promoted
  to proof that the exact curved outline fits. Shaped/excluded/ambiguous beds,
  margins, build height and the legacy 90° flag retain coverage.
- `python -m pytest -q`: **431 passed**. The fitted-build assertion was also
  rerun after adding the geometry-basis check. Production TypeScript/Vite
  build, `make lint` and `git diff --check` passed.
- All **49 Chromium scenarios** passed across two batches: the new desktop and
  390 px mobile scenarios plus four existing print planning scenarios (6),
  followed by all remaining browser scenarios (43). They exercise keyboard
  disclosure, displayed angle and footprint, unchanged measurements, edit
  invalidation and rebuild, automated axe checks, capture/calibration, import
  recovery, reference-sheet tracing, assistant proposals and slicer exports.
- One 2000-vertex convex-polygon refusal took 0.077 seconds locally. This is
  one synthetic timing sample, not a throughput or latency guarantee.

The accepted [desktop](images/diagonal-placement-desktop.png) and
[mobile](images/diagonal-placement-mobile.png) screenshots were visually inspected.
No native slicer import, toolpaths, physical print, deployment or release was
validated by these checks. Reference-library code and outputs were unchanged.

## Stubs go back to their edges — November 11, 2026

Branch `claude/compassionate-darwin-rpfrg8`, on `main` at `7fc0d22`, run in a managed cloud session. This is the last item in the entry below's list of defects found and not fixed. See [reference-sheet tracing](reference-sheet.md), §7, for the method.

- **The defect as reported.** `fit_ring` returned `None`, and the outline stayed a polyline, when a breakpoint cut a short straight stub off a straight edge next to a sharp corner. The stub is too short to be a line. It was fitted with the corner's blur-rounded join as one arc, and that arc failed the residual check.
- **Reproduced first.** The reported script gave `None` at `sigma_px` 1.0 for flats of 4, 6 and 10 mm, and five lines and five arcs at 1.6. At 1.0 one breakpoint edge is 2.44 mm long, against a `min_line` of 2.47 mm, with a line RMS of 0.02 tolerances. The arc through it and the corner has a radius of 3.23 mm and a largest residual of 8.0 tolerances, against a limit of 6. The breakpoint is there because a chord between two corners' rounded joins runs parallel to the edge between them: every point of the edge is equally far from it, and which one counts as farthest is a matter of rounding.
- **It was wider than `None`.** Where the same arc passed the residual check, the outline was fitted with it and nothing was reported.
  - On exact geometry, a 100 × 60 rectangle whose ring starts 0.4 to 2.8 mm before or past a corner came out as four lines and an arc with a radius of 3 to 13 million. A ring's first point is always a breakpoint.
  - 330 rings were rendered from nine sharp-cornered shapes at 5 px/mm (a rectangle, an L, a five-sided plate, a triangle, a plate with two chamfers, a plate with five facets, and the reported plate with its three flats) and a 30 mm part at 5 and 10 px/mm, each at ten rotations from 0° to 45° and blurs of 1.1, 1.7 and 2.4 px, which is 0.22, 0.34 and 0.47 mm at 5 px/mm. 21 were `None`. Of the 309 fitted, 11 had the fitted outline more than 1 mm from the part, up to 7.5 mm. The 286 right-angle corners of the rectangle and the L were arcs of 1.9 to 18 blur widths, 85 of them over 3.
  - 13 rendered photos of the test plate with sharp corners in place of R8 were traced through the API with snapping on: nine of the plate as rendered for the tests, overhead and at 22°, with four noise seeds and blurs of about 0.3 to 0.5 mm, and four of the 4 mm plate with its thickness entered. 2 outlines were polylines and 3 traces were refused. Of the 8 fitted, 5 had the outline's size 0.67 to 3.77 mm off: a corner arc that swept 146° to 200° stood out from the plate.
- **The fix.** An arc with eight or more points clear of its lines has the points near those lines trimmed before its fit, a stub's among them. A smaller arc was fitted to all of its points. Now each line beside a smaller arc runs on to the last of the arc's points within half the tolerance of it, and the arc is fitted to the points between. Fewer than three points define no circle: the arc is dropped and its two lines meet at a corner. The change is in the trimming step of `fit_ring`.
- **Two tests on breakpoint edges were tried first and measured.**
  - Joining a short edge to the line edge beside it when the two together still fit one line within tolerance, as first proposed. It ended every `None` in the 330 rings, and on the outlines of the nine thin-plate photos above, taken from the API's traces, it read the plate's size within 0.06 mm. But a long line outweighs what it takes in. Every sharp-cornered ring lost corner arcs to its lines, and so did real fillets: on rendered 60 × 40 mm plates 23 of 24 R0.5 corners and 15 of 24 R1 corners became sharp, R2 corners read up to 0.23 mm off where they had read 0.02, and lines held points 9 to 14 tolerances from them.
  - Testing the short edge's own points against the line, to an RMS of half the tolerance times the edge's share of `min_line`. It kept the fillets and ended 20 of the 21 `None`s. But a stub often shares its edge with the rise of the corner, and edge noise of a fifth of the tolerance is already at that limit for a stub under 0.4 of `min_line`. On the nine outlines from the API four still had a corner arc sweeping 158° to 177°, with the size 0.37 to 1.52 mm off. With the test on points all nine are within 0.053 mm.
- **After the change.**
  - The reported plate at `sigma_px` 1.0 is five lines and five arcs for flats of 4, 6 and 10 mm. The R30 arc reads 0.006 to 0.007 mm small, and the three right-angle corners are arcs of 0.51 to 0.54 mm.
  - Of the 330 rings none is `None`. The 21 that were are within 0.54 mm of the part. Of the other 309, 120 are closer to the part by more than 0.05 mm and none is further by more than 0.03 mm. 4 remain more than 1 mm away, for the two reasons given under "Found and not fixed". The 300 right-angle corners are arcs of 1.4 to 2.2 blur widths. 19 rings have fewer corner arcs: corners with fewer than three points between their lines.
  - On the exact outline of a blurred sharp-cornered plate the corner arcs are 1.71 to 1.87 blur widths at 25 ring starts, where they were 1.71 to 20.2. With edge noise of a fifth of the tolerance they are 1.61 to 2.23, where 8 of 25 outlines had been `None`. Opposite edges stay the plate's width and height apart within 0.0005 mm, and 0.002 mm with the noise.
  - Through the API, 11 of the 13 photos are four lines and their corner arcs, with the outline's size within 0.058 mm with snapping on and 0.107 mm with it off. The holes and the slot are within the test limits in every trace, before and after. The other two are refused as before, for the reason given under "Found and not fixed".
- **Rounded corners are fitted as before.** 90 rings of R8 and R20 plates and a stadium, at the same rotations and blurs, are identical before and after, as are 300 noisy R8 rectangles. On 72 rendered rings with R0.5 to R3 corners at 5 and 10 px/mm, R2 and larger at 5 px/mm and R1 and larger at 10 px/mm are unchanged. Smaller fillets read closer. Fitted freely at 5 px/mm, R1.5 was up to 0.55 mm off and is up to 0.07, and R1 was up to 0.56 and is up to 0.17. Snapped, R1 and R1.5 read within 0.02 mm before and after. R0.5 at 5 px/mm, an arc shorter than the blur is wide, read up to 0.83 mm off and reads up to 0.34.
- **The related case.** A 120 mm plate with R20 corners and a 4 mm flat between them, rendered at 5 px/mm with `sigma_px` 1.6 and not rotated, came out as four lines and four arcs before and after in ten constructions of its outline, so the reported failure was not reproduced. The same failure appears at R12 with a 3 mm flat at `sigma_px` 1.0: breakpoints cut the flat into edges of 1.60 and 2.20 mm, neither is a line, and both corners and the flat are fitted as one arc of radius 14.02. It is the same after this change, and of 108 such plates (R12 to R40, flats of 3 to 12 mm, three blurs) it is the only one that is not four lines and four arcs with radii within 0.05 mm. It needs a different change: the flat has no line edge beside it to go back to, and what would make it a line is a test of consecutive short edges that together reach `min_line`.
- **Checks run.** `pytest`: **416 passed** and 2 skipped (the OpenSCAD checks; OpenSCAD is not installed in this session). 9 tests are new: 3 in `tests/test_fidelity_math.py` and 6 in `tests/test_sheet_reference.py`. All 9 fail on the unchanged code. Ruff passed. Twenty faults were planted in the new step, one at a time, and 18 failed a test. One of the other two matters only at a corner so shallow that points lie within half the tolerance of both its lines. The other matters only if a stub of the line before an arc runs through the ring's first point, and no test has one. The browser scenarios, Prettier and `make freecad` were not run; nothing in the frontend changed.
- **Found and not fixed.**
  - A straight edge shorter than `min_line` that is not part of a longer one is still not a line. That is the related case above, a facet of 3.2 mm that the ring's first point cut in two (one of the 4 rings still over 1 mm off), and any chamfer under `min_line`. Its points are fitted as an arc: on exact geometry a chamfer of 0.2 to 2.8 mm across a rectangle's corner comes out with a radius of 2 to 8 million, before and after.
  - A sharp corner's arc is the blur's rounding, about 1.8 blur widths. Where it is not made a tangent fillet, the radius correction for blur enlarges it about its centre by about a sixth, it sweeps about 120° and stands out from its two edges. That is the 0.04 to 0.11 mm by which the outline's size is off with snapping off, and it is the same before and after.
  - At an acute corner the blur rounds the outline further than an arc follows. Three of the 30 triangles, all at the 0.47 mm blur, have a fitted outline that crosses itself (5 before), which the tracer answers with the polyline.
  - A 4 mm plate with sharp corners photographed at 22° is refused, before and after. Its outline crosses itself at a corner once the thickness correction has moved its points, before anything is fitted.
  - With edge noise of 0.4 of the tolerance, twice what the rendered photos carry, one corner in 196 was five nearly collinear points and came out with a radius in the thousands of blur widths.
- **Not verified.** No real photo. Every figure above is from rendered images or exact outlines.

## Large-radius corners stay arcs — November 11, 2026

Branch `claude/keen-brahmagupta-imy1g4`, on `main` at `5508f49`, run in a managed cloud session. This is the defect the fillet-radius entry below left as found and not fixed. See [reference-sheet tracing](reference-sheet.md), §7, for the method.

- **The defect.** A rounded corner could be cut into a run of short straight lines. `fit_ring` places a breakpoint only where the outline bows 1.5 × tolerance from a chord, so on an arc of radius R it leaves chords of up to √(12 R tol). Any breakpoint edge of at least `min_line` whose points fit a line within tolerance was taken as a line, and chords that long pass both tests. It was reported for R20 at a 0.34 mm blur. The condition is wider than that: on rendered, blurred plates it also broke R25 and larger at a 0.23 mm blur, R12 at 0.46 mm, and R5 on a 36 mm plate, whose `min_line` is 1 mm.
- **What it cost.** On rendered photos of the test plate with R20 corners in place of R8, traced through the API, the overhead photo's outline fell back to a polyline of 67 segments. With R25 corners the overhead photo gave 20 lines and 10 arcs with the outline 0.96 mm off in size, and the 22° photo of the 4 mm plate gave 22 lines and 16 arcs with the outline 2.66 mm off. The test plate itself, with R8 corners, was never affected.
- **Reproduced first.** The reported harness (a 120 × 70 mm plate rendered at 5 px/mm and blurred) gave four lines and four arcs at R12 and R16, twelve lines and five arcs at R20, and 37 pieces at R30. Twelve of the new tests failed on the unchanged code. The other two guard straight edges and pass before and after.
- **The fix.** Each edge taken as a line is tested against the circle fitted to its neighbours, and joins the arc when its own points lie on that circle to an RMS of half the tolerance. Edges are tested in order, so an arc grows chord by chord. A chord absorbed on its own, still between two lines, becomes a line again.
- **After the change.**
  - The reported cases, R20 and R30 at a 0.34 mm blur, are four lines and four arcs. Their radii read within 0.003 mm fitted freely and 0.006 mm as fillets, and opposite edges are the plate's width and height apart within 0.002 mm.
  - Through the API, the plate with R20 corners reads its radii 0.005 mm small on the overhead photo, with the outline's size 0.002 mm off. With R25 corners the radii are 0.015 mm large on the 22° photo and within 0.001 mm on the 22° photo of the 4 mm plate, whose outline is 0.016 mm off.
  - 18 rounded plates and stadiums from R2 to R60, each rendered at blurs of 0.23, 0.34 and 0.46 mm and four rotations, make 216 rings. 41 came out as their design's lines and arcs before, and all 216 after.
  - 42 rendered photos of plates and stadiums with R5 to R30 corners were traced through the API: blurs of 0.29 to 0.55 mm, up to three noise seeds, overhead and at 22°. None gave the design's lines and arcs before, and all 42 after. The 989 chords absorbed in them sat at a median of 0.17 and at most 0.45 of the tolerance from their circle, against the limit of 0.5.
- **Straight edges.** The existing accuracy tests pass at their unchanged limits, and the test plate's slot is still two lines and two arcs. A stadium's 4 mm sides between R30 ends stay lines, on exact geometry and in four rendered photos. So does a 4 mm flat running tangentially off the end of an R60 arc, on exact geometry at a 0.03 tolerance. A corner turned by three 4 mm facets is fitted as before, on exact geometry and in four rendered photos. On 351 plates whose short side is a 3 to 12 mm flat between two R12 to R40 corners (216 on exact geometry, 135 rendered), the flat stayed a line and both corners kept their radius in all but one. In that one the flat's own breakpoint edge was shorter than `min_line`, so it was never a line.
- **What is absorbed that was a line.** Five 3.2 mm facets turning a corner in 15° steps bow 0.10 mm from a circle. At a 0.47 mm blur that is 1.5 × tolerance, and in two rendered photos the corner became an arc; at 0.29 mm the fit was unchanged. A flat running tangentially off the end of an arc is kept once it is about as long as the arc's longest chord. On exact geometry at R60 and a 0.05 tolerance, where that chord is 6.0 mm, the flat is kept from 4.5 mm and absorbed at 4 mm.
- **Checks run.** `pytest`: **407 passed** and 2 skipped (the OpenSCAD checks; OpenSCAD is not installed in this session). 14 tests are new: 7 in `tests/test_fidelity_math.py` and 7 in `tests/test_sheet_reference.py`. Ruff passed. Ten faults were planted in the new step, one at a time, and each failed at least one test. The browser scenarios, Prettier and `make freecad` were not run; nothing in the frontend changed.
- **Found and not fixed.**
  - A corner whose traced edge wanders from its circle by more than half the tolerance over one chord is still cut up, and its outline stays a polyline as before. Of 18 rendered photos of the test plate with R20 and R25 corners, two still failed: R25 at blurs of 0.47 and 0.55 mm. With R25 corners the plate's Ø6 holes sit 2.2 mm from the corner's edge, and nine of the eleven chords left as lines lie within 3.2 mm of a hole. The same corners without the holes passed at both blurs.
  - A short arc's radius is poorly determined. Strips with a 12° or 15° bend at R45 to R115 came out with both arcs at blurs of 0.22 and 0.34 mm and four rotations, where they had been cut up, but a freely fitted radius was up to 2 mm off. At 0.45 mm one of the two arcs was missing.
  - An arc that meets a straight edge at a sharp corner, as on a half disc, keeps one chord as a short line beside each corner.
  - A straight stretch shorter than `min_line` beside a sharp corner is fitted as an arc with a large residual, and the whole ring then stays a polyline. This is the same before and after the change. It has since been fixed where the stretch is part of a longer straight edge: see "Stubs go back to their edges" above.
- **Not verified.** No real photo. Every figure above is from rendered images, and a real edge's roughness is not modelled: an edge rougher than half the tolerance would leave a large-radius corner cut up as before.

## Fillet radii under blur — November 11, 2026

Branch `claude/fillet-blur`, on top of `claude/drawing-exports` (`ee03d72`). See [reference-sheet tracing](reference-sheet.md), §4, for the mathematics.

- **The defect.** With design-intent snapping on, which is the default, a rounded corner between two straight edges is fitted as a fillet tangent to both. Its radius came out too large by about four times the blur shrink s = σ²/(2R): 0.027 mm on an R8 corner at a 0.34 mm edge blur, 0.053 mm on R4, and 0.16 mm on R2.5 at a 0.46 mm blur. The exported STEP and DXF carried those radii.
- **How it was found.** The photo benchmark's rendered example showed the R8 corners 0.029 mm large with snapping on and 0.008 mm with it off. No earlier test compared a snapped corner's radius with its design.
- **The cause.** A fillet's centre is tied to its radius, and blur moves the traced arc toward the centre without moving the centre. A radius-only fit that ignores the blur settles three shrinks large, and the correction written for free circles added a fourth.
- **The fix.** Fillets are fitted with the blur in their model and are not corrected afterwards. Points within about 2.5 σ of where the arc meets an edge are left out.
- **Reproduced first, then fixed.** On exact geometry the earlier fit leaves fillets 3.7 to 4.0 s large and the new one is within 0.3 s. On rendered, blurred plates the three cases above now read within 0.007 mm. On the benchmark's three rendered photos the R8 row's mean error fell from +0.029 to +0.005 mm (worst from +0.036 to +0.012 mm), and no other row changed.
- **Checks run.** `pytest`: **393 passed** and 2 skipped (the OpenSCAD checks; OpenSCAD is not installed in this session). 7 tests are new: 4 in `tests/test_fidelity_math.py` and 3 in `tests/test_sheet_reference.py`. Five of six faults planted in the fix failed a test; the sixth, a wrong derivative of the shrink, changes only how fast the fit converges on these inputs. Ruff passed. `make freecad` passed, with the plate's corner cylinders at 7.999 mm where they were 8.025 mm (design 8). The two reference-sheet browser scenarios passed with Playwright's bundled Chromium; the others were not re-run locally.
- **Found and not fixed.** A corner of large radius can be cut into short straight pieces. On a rendered 120 mm plate at a 0.34 mm blur, one of four R20 corners was traced as a run of short lines, and the arcs left around it were several millimetres off in radius; the other three corners read within 0.07 mm. At R30 every corner broke up. R16 and smaller were not affected, nor was R20 at a 0.23 mm blur. The tolerance that accepts a stretch as straight grows with the blur, and a 3 mm chord of a large arc can then pass. This is the same before and after this change. It has since been fixed: see "Large-radius corners stay arcs" above.
- **Not verified.** No real photo. Corners other than right angles: the fit handles any angle, and the factor of three was derived and tested for right angles only.

## SVG and 1:1 PDF drawings — November 11, 2026

Branch `claude/drawing-exports`, on top of `claude/photo-benchmark` (`bfaa21e`). See [export formats](exports.md) for their use.

- **What they are.** Every build now also writes the DXF's loops as `profile.svg`, at one user unit per millimetre, and as `drawing.pdf`, a page that prints at 1:1 with a 100 mm ruler along each axis and a centre mark in each round hole (`backend/drawing.py`). Both are written directly, without an SVG or PDF library. The PDF page is 210 × 279.4 mm, the area A4 and US Letter share.
- **Read back by four programs that share no code with the writer**, on the fitted build of the rendered 4 mm plate, whose solid is 120.0175 × 70.0168 mm:
  - Chromium 153 (SVG): outline 120.0175 × 70.0168 mm, slot 23.9797 × 7.9764 mm, bore 21.9749 mm.
  - FreeCAD 1.0.2 (SVG import): the same sizes, and an outline perimeter of 366.2904 mm against 366.2905 from the fitted lines and arcs. FreeCAD's importer turns every edge into a B-spline, so the DXF and STEP remain the route into CAD.
  - MuPDF 1.28.6 (PDF): outline 120.017 × 70.017 mm, bore 21.975 mm, both rulers 100.000 mm.
  - pypdf 7.0.1 in strict mode (PDF): one page of 210.0 × 279.4 mm, the title and the four text lines, with no structural complaint.
- **A defect found by the tests and fixed before any release.** An SVG arc is defined by its end points and radius. For a half turn, such as a slot's end, rounding the end points moved the arc by the square root of the rounding: 0.02 mm at four decimals on a 4 mm slot end. Arcs are now written in pieces of at most a third of a turn, with five decimals, and a test with slots at five angles fails without that.
- **Checks run.** `pytest`: **386 passed** and 2 skipped (the OpenSCAD checks; OpenSCAD is not installed in this session). 21 tests are new: 18 in `tests/test_drawing.py`, which read both files back with parsers written for the tests and compare the enclosed regions with the design, and one each for plain, fitted and split builds through the API. Twenty faults planted one at a time in the writer (a mirrored drawing, a reversed arc, a wrong scale, a wrong page, a wrong ruler, a broken cross-reference table and others) each failed a test. Ruff and Prettier passed. The production build and the 10 browser scenarios of `workbench.spec.ts` and `sheet-reference.spec.ts` passed with Playwright's bundled Chromium, including downloads of both new files; the other scenarios were not re-run locally.
- **Not verified.** No page was printed: this session has no printer. Whether a printer keeps the scale is what the rulers are for. No laser-cutter or vector-editor program other than the two above read the SVG. The PDF names the standard Helvetica font without embedding it, as PDF allows; it was not checked against PDF/A.

## Photo benchmark runner — November 11, 2026

Branch `claude/photo-benchmark`, on top of `claude/phone-photo-decoding` (`bd5dc55`). See [the photo benchmark](photo-benchmark.md) for its use.

- **What it is.** `make photo-benchmark PHOTOS=folder` (`scripts/photo_benchmark.py`) traces a folder of reference-sheet photos with the workbench's own trace function and compares each trace with caliper measurements listed in the folder's `benchmark.json`: outline, hole diameters, non-round openings, radii and distances between hole centres. It reports each dimension's mean error, its spread between readings and its worst reading, and splits each photo's errors into a scale error and an edge offset.
- **No real photo was measured.** No photo taken by a camera and no calipered part was available in this session. The runner is the means to record such a result; none is recorded.
- **Checked against the test suite's own measure.** On three rendered photos of the 4 mm test plate, the runner's worst errors per feature equal those of `tests/synthetic.py`'s `feature_errors` to four decimals (for the 22° photo: Ø6 0.0166, Ø22 0.0251, slot 0.0236, outer 0.0174 mm).
- **On rendered photos** (22°, 9° and 0° tilt, 4 mm thick, design dimensions as the caliper values): 48 dimensions, median absolute error 0.019 mm, 95th percentile 0.036 mm, worst 0.088 mm. The worst is the outline length in the overhead photo, whose trace notes that the walls are too narrow to measure. Distances between hole centres stayed within 0.016 mm in every photo.
- **Two observations from that run.** In the two tilted photos the split gives an edge offset of +0.009 mm with a scale error under 0.001 %, which agrees with the shadow being the main remaining error there. With design-intent snapping on, the R8 corners read 0.029 mm large on average, against 0.008 mm with it off; the cause has not been investigated.
- **Formats.** A folder mixing a JPEG, a PNG and a HEIC of the rendered photos traced all three.
- **Checks run.** `pytest`: **365 passed** and 2 skipped (the OpenSCAD checks; OpenSCAD is not installed in this session). 41 tests are new, in `tests/test_photo_benchmark.py`. Sixteen faults planted one at a time in the runner (a wrong sign, a dropped tolerance, a reused feature, a miscounted miss and others) each failed at least one test. Ruff passed. The browser scenarios were not run locally; no backend or frontend code changed.
- **Not verified.** Real photos, real calipers and real parts. The matching of caliper values to traced features by nearest size has been exercised on one plate design only.

## Phone photos: HEIC, AVIF and up to 70 megapixels — November 11, 2026

Branch `claude/phone-photo-decoding`, on top of `claude/colour-edge-mix` (`3b55fca`).

- **Before.** The tracer accepted PNG, JPEG and WebP up to 10 MiB and 16 megapixels. A 24-megapixel JPEG was refused for its size, and HEIC and AVIF for their format.
- **Formats.** HEIC is decoded by pi-heif 1.4.0 (libheif 1.23.0, libde265 1.1.0). AVIF is decoded by Pillow 13.0.0. Two HEIC fixtures written with pillow-heif 1.8.1 trace like the same pixels saved as JPEG, including a stored rotation, and return the EXIF 35 mm focal length. No photo taken by a phone was available, so an iPhone's tiled HEIC with a gain map or depth image is not verified.
- **A decoder crash, found and contained.** Mutating one or a few bytes of a valid HEIC 150 times produced one segmentation fault in pi-heif while it read metadata; two changed bytes are enough. HEIC is therefore decoded in a child process (`backend/heic.py`). Through that path, 805 mutated or truncated HEIC files gave no crash of the service and no unhandled error. The same mutation of 3005 AVIF files in the service gave no crash; Pillow reported damage as `RuntimeError`, which is now a refusal and not a server error.
- **Size.** Uploads may be 32 MiB and 70 megapixels; other request bodies keep the 10 MiB limit. A reference-sheet photo above 16 megapixels is reduced to 16 by averaging linear light. Over all pixel phases that left a blurred edge's mean position within 0.015 source pixels at 24 and 50 megapixels, where averaging saved values moved it by about 0.04. An 18-megapixel rendered photo traced within 0.01 mm on a 60 mm disc.
- **Checks run.** `pytest`: **324 passed** and 2 skipped (the OpenSCAD checks; OpenSCAD is not installed in this session). Ruff and Prettier passed. The production build and the 15 scenarios of `workbench.spec.ts` and `recovery.spec.ts` passed with Playwright's bundled Chromium, including a new one that uploads a HEIC whose type the browser does not report. The other browser scenarios were not re-run locally.
- **Time and memory.** Rendered reference-sheet photos of 25 megapixels (JPEG and HEIC) and 51 megapixels (JPEG) traced in 8 to 10 seconds with a peak of 0.9 GB in the service, the same peak as a 16-megapixel photo, and 0.4 GB in the HEIC child. Each read a 60 mm disc to about 0.001 mm. These renders are flat colour and compress to under 1 MB; a real photo of that size takes longer to decode.
- **Not verified.** No real phone photo was decoded. The child's memory and processor limits apply on POSIX systems only. The frontend's HEIC acceptance was exercised in Chromium only.


## Edges measured in linear light — November 11, 2026

Branch `claude/linear-light-edges` (from `020c0e2`). See [reference-sheet tracing](reference-sheet.md), §3 and Results, for the method and the re-measured accuracy table.

- **The defect.** The reference-sheet tracer measured edge positions on the photo's saved values. A camera blurs in linear light and then saves through a tone curve, so the mid-level of a blurred edge sat 0.53 σ inside the darker side for the test plate's tones. The synthetic photos could not show it, because `tests/synthetic.py` mixed and blurred tones on the saved scale.
- **Reproduced first.** With the renderer changed to mix light linearly and save through the sRGB curve, the unchanged tracer failed the existing accuracy tests. On the overhead photo it gave 0.263 (Ø6), 0.250 (Ø22), 0.257 (slot) and 0.353 mm (outer), against limits of 0.03 to 0.06 mm.
- **After the change** the tracer decodes the photo as sRGB and measures in linear light. The same photo gives 0.003 mm or less, and every existing accuracy test passes at its unchanged limit.
- **Found in review and fixed in a follow-up** (branch `claude/colour-edge-mix`, from `33c9972`). Measuring on luminance alone lost parts that the tracer could still find: a pure green part on a 220 grey sheet, and a grey sheet on a green table, both traced before this change and failed after it. The change was merged before the fix was pushed. The measurement mix is now chosen per photo, by the contrast it leaves at the boundary's weakest stretch: luminance while that is at least 24 saved grey levels, otherwise the candidate mix with the best weakest stretch. Both cases trace within 0.002 mm on a 60 mm disc. A first version of this fix chose the mix from the part's typical colour; review showed that a part of two colours could then lose the boundary of its smaller colour (a plate read 66 mm wide, not 80, and lost a hole), which the weakest-stretch rule prevents and a test now holds. A yellow part on white paper on a darker table is not found as a sheet's content, before or after; that is unchanged.
- **Checks run.** `pytest`: **313 passed** and 2 skipped (the two OpenSCAD checks; OpenSCAD is not installed in this session). That is the 304 tests before, plus 11 new: 4 in `tests/test_fidelity_math.py` and 7 in `tests/test_sheet_reference.py`. The production build and all **46 browser scenarios** passed with Playwright's bundled Chromium on the first commit, and the two reference-sheet scenarios again after the review fix, after the fixture `tests/e2e/fixtures/plate-on-a4.jpg` was regenerated as `render(thickness=4.0, quality=85)`. Ruff and Prettier passed. `make freecad` passed on the new photo: one valid solid of 8 planes and 11 cylinders, 120.017 × 70.017 × 4.000 mm, radii 2.992, 3.988, 8.025 and 10.987 mm.
- **Shadows are now the main remaining error** in the rendered tilted photos, and are not corrected. In the renderer a shadow now removes a stated share of the light. The test photos' 25 % shadow darkens the saved paper by about 12 %, lighter than the 25 % the earlier renderer applied to saved values; a 47 % shadow reproduces that earlier look and roughly doubles the errors (0.054 mm on Ø22). Both depths are tested.
- **The wall model's benefit depends on the shadow.** Without a shadow it cuts the 9° photo's hole errors about eightfold. With the 25 % shadow and this plate's dark walls, the uncorrected trace reads the holes better, because the wall and shadow biases have opposite signs.
- **Not verified.** No real photo was measured. A real camera's tone mapping on top of the sRGB curve is not modelled by the renderer or undone by the tracer. A plain-gamma camera costs 0.02 mm at 2.2 and 0.11 mm at 1.8 on the overhead photo. The comparison that chose the wall model's 1–3 σ taper, and the hand-cropped rows of the accuracy table, were recorded with the earlier renderer and were not repeated. Tracing without a reference sheet is unchanged and still works on saved values.

## FreeCAD import of fitted exports — November 11, 2026

`make freecad` (new; `scripts/freecad_check.py`) traces and builds the synthetic tilted 4 mm plate photo with the workbench API on `main` at `2c0dc34`, then has FreeCAD 1.0.2 (the official `conda-Linux-x86_64-py311` AppImage, extracted; `FREECADCMD` set to its `freecadcmd`) import the STEP and DXF exports. It closes the "open the fitted STEP/DXF in a CAD package" item left open on #16. The plate's design is 120 × 70 mm with R8 corners, 4 × Ø6 holes, a Ø22 bore and a 24 × 8 slot.

- **STEP:** one valid solid of 8 planes and 11 true cylinders, 119.999 × 70.006 × 4.000 mm. Cylinder radii are 2.996 (×4, design 3), 3.985 (×2, slot ends, design 4), 8.004 (×4, corners, design 8) and 10.987 mm (bore, design 11). The volume is 0.032% above design.
- **DXF**, through FreeCAD's own DXF importer: 6 lines, 6 arcs and 5 circles with the same radii, and no other edge types.
- The check fails on a wrong face type, a radius more than 0.05 mm off, a size more than 0.1 mm off, a volume more than 0.2% off, or a wrong DXF entity count; each case was confirmed with a corrupted report. Without FreeCAD it stops with a message instead of passing.
- FreeCAD shares the OpenCascade kernel with the STEP export, so this shows that a separate CAD application imports the files as exact geometry of the right size; it is not an independent kernel check. The photo is synthetic, and FreeCAD is not installed by setup or run in CI.

## Reference-sheet tracing and mathematical verification — November 10, 2026

Branch `claude/photo-fidelity-phase1` (from `09d2f46`). See [reference-sheet tracing](reference-sheet.md) for the method and the accuracy table.

- `PLAYWRIGHT_CHROMIUM_EXECUTABLE=/usr/bin/google-chrome ./scripts/test.sh` passed twice: production typecheck/build and **46 Chrome browser scenarios** (44 before, plus 2 in `tests/e2e/sheet-reference.spec.ts`), with no failures or skips. The final code then passed **300 Python tests** (237 before, plus 63 new: 37 in `tests/test_sheet_reference.py` and 26 in `tests/test_fidelity_math.py`) and a rerun of the sheet, workbench and recovery browser specs (16 scenarios) after the last backend change, which turned unexpected reference-trace failures into recoverable 422 responses. `make lint` passed Ruff and Prettier.
- Six hostile inputs (blank, noise, a 20-pixel image, an empty sheet, stripes, and a part over the sheet edge) each return a specific, recoverable message instead of a server error.
- The new browser scenarios trace a rendered tilted phone photo of a 4 mm plate on an A4 sheet. They check the width taken from the sheet, a single thickness-correcting re-trace on build, export dimensions 120 × 70 × 4 mm within 0.1 mm, 11 cylindrical STEP faces, DXF `ARC`/`CIRCLE` entities without polylines, 5 OpenSCAD `circle()` calls, a version 3 project, an accessibility scan of the photo dialog, the sheet-proportions warning for a wrongly chosen US Letter sheet, and switching the reference in the outline dialog.
- Mathematical verification found and fixed four defects before any accuracy figure was recorded:
  - the fixed-point lens inverse, 4.6 px wrong at the image corners for k₁ = −0.25 (now Newton's method, ≤ 1.4 × 10⁻¹² px);
  - `cv2.remap`'s 1/32-pixel position quantisation, up to 0.086 px in the measurement image (now exact float64 cubic resampling);
  - an off-centre first edge pass that grew holes by about 0.09 px (now two passes);
  - a test-renderer compositing error that biased every synthetic edge by about 0.017 mm.
- The two-step wall model was kept only in the range where it improved results. Over 0.25–4 σ it made the 22° thick photo worse (Ø6 0.021 against 0.010 mm without it). The tapered 1–3 σ range improved every feature at 9° tilt and four of five at 22°.
- These are synthetic photographs; no real photo, physical part, slicer or print was measured.

## Bambu Studio and PrusaSlicer handoff — November 9, 2026

The workbench exports neutral 3MF geometry and tailored handoff ZIPs for Bambu Studio 2.9.1 and the requested PrusaSlicer 2.9.7. Optional direct opening uses fixed installed executables and a retained local model copy. Neither slicer is installed or launched by setup or the checks below.

- `PICAD_TEST_URL=http://127.0.0.1:18001 make test-app` passed: **237 Python tests**, production typecheck/build, and **39 Chrome browser scenarios**, with no failures or skips. `make lint` passed Ruff and Prettier. After the final cleanup-copy and development-proxy fixes, the production build, all **12 slicer/workbench browser scenarios**, and lint passed again.
- Independent 3MF readers verified package relationships, millimetre units, object/build references, per-object dimensions, closed and consistently oriented meshes, hole topology and volume against the final CAD solids. Combined split objects retain assembly coordinates; individual part files start at XY zero and bottom Z zero. Every archived payload hash and referenced filename was checked.
- Browser checks downloaded real 3MF and both handoff ZIPs, preserved the selected printer/material plan, required an explicit native-open click, recovered from status/launch failures, blocked stale geometry downloads, and exercised selection, keyboard and selected axe A/AA rules at a 390-pixel viewport. Native discovery/launch replies in browser tests were fixtures; geometry and downloads used the real CAD service.
- Launcher tests used mocked processes to verify fixed arguments without a shell, retained copies, disabled/missing-program states, arbitrary-path/argument rejection, same-origin loopback restrictions, attempt cooldown and repeated request cancellation. Independent review found and corrected a development proxy Host rewrite and inaccurate cleanup wording. A real Vite proxy check accepted the local origin through to model lookup and rejected a cross-origin request with 403, without launching any software.
- The refreshed local service passed the sample smoke check. Read-only status reported neither requested slicer executable available and direct opening disabled. The original browser project was saved locally before refreshing the service; its open tab was preserved and its recipe restored in a separate preview tab.

This run used Python 3.12.3, Node.js 22.13.1 and Google Chrome 157.0.8103.50. Native Bambu Studio/PrusaSlicer import, installed-version verification, slicing and physical printing remain unverified. These are software and synthetic-geometry results; they do not establish material suitability, physical dimensions, fit or strength. Reference-library source and dependencies did not change. Remote CI results belong to the new revision.

## Repository and OpenSCAD integration — November 9, 2026

The full repository workbench now includes OpenSCAD source export and opens the preserved Revision 7 companion workspace from its header. The app serves published companion files on the same origin through an explicit allowlist; local build outputs, environments, and scratch files remain outside that route.

- `make test-app` passed: **202 Python tests**, production typecheck/build, and **34 Chrome browser scenarios**, with no failures or skips. The Python suite completed in 21.95 seconds and the browser scenarios in 2.9 minutes. `make lint` passed Ruff and Prettier checks.
- Native OpenSCAD rendered exported source for scaled and simplified profiles containing two through-holes, both as a single part and as a split assembly. The library's independent mesh checker confirmed closed, manifold, consistently oriented meshes, matching CAD bounds and volume, and the expected hole topology. Both selected split pieces also matched their CAD dimensions and volume. These tests use the final prepared polygons and effective thickness rather than the source-image outline or unscaled inputs.
- Browser checks downloaded the new `.scad` source through the export dialog and opened `/reference-library/index.html#cad` in a separate tab while the original model and its download remained available. Existing measurement, design, assistant, recovery, accessibility, and mobile scenarios also passed. The refreshed workbench screenshot was visually reviewed.
- Route checks served the bundled public handbook, drawing, worksheet, SCAD example, and PDF, and rejected private directories, personal output paths, traversal, null-byte paths, and an allowlisted symlink escaping the library.

This run used Python 3.12.3, Node.js 22.13.1, OpenSCAD 2021.01, and Google Chrome 157.0.8103.50. The tests used synthetic geometry and generated imagery; no personal source photo was used, and no part was sliced, printed, or physically qualified for dimensions, fit, or strength. This is local evidence; remote CI results belong to the new revision. The companion's separate verification record covers its own library, browser, and native-build checks.

## Measured-feature scale and recovery improvements — November 9, 2026

The workbench now supports an explicitly applied two-point reference in the orientation-adjusted working image, alongside manual outside-width entry. An optional independent outside-height comparison stays separate from XY design scaling. Version 2 recipes retain validated endpoint/length/frame notes and the optional check without embedding a photograph.

- `PICAD_TEST_URL=http://127.0.0.1:18000 make test-app` passed: **180 Python tests**, production typecheck/build, and **33 Chromium browser scenarios**, with no failures or skips. `make lint` passed. Dependencies and lockfiles did not change.
- The ten added browser scenarios verify real CAD dimensions, inch conversion, save/restore started in inches, held-out height comparison before design scaling, blank checks, invalid drafts/imports, manual width overrides, same-frame and changed-frame retracing, failed-retrace retention, fixture-assisted retrace/Undo, and printer-search recovery on desktop and mobile.
- The endpoint checks include a 3–4–5 diagonal and reversed endpoints, draft edits that do not change applied scale, and independent mobile touch-to-image mapping at device pixel ratio 2. The expanded measurement tools pass the selected axe WCAG A/AA rules at a 390-pixel phone viewport with no horizontal overflow. Complete screen-reader, cross-browser, and device-lab qualification remain outside this run.
- Damaged PNG compressed-data chunks now return a recoverable HTTP 422 instead of an uncaught decoder error. A regression checks rejection followed by a successful valid trace.
- Personal source photos, private project folders and local model providers were not used. Assistant answers and deliberately changed trace frames in lifecycle checks are fixtures; geometry builds and exports use the real local CAD service.
- The reference-library files are unchanged in this update. Its separate release and CI evidence remain attached to Revision 6 / pull request #9; this workbench run does not replace those results.

The run used Python 3.12.14, Node.js 22.13.1 and the system Chrome fallback. These are software and synthetic geometry checks. No physical part was sliced or printed, and the endpoint/height tools do not establish metrology accuracy, fit or manufacturing acceptance. GitHub CI results belong to this update's pull request.

## Review fixes: recovery, tracing accuracy, and input checks

Separate code reviews of the backend, frontend, and reference library found 30 defects. This change set fixes them, removes the warnings from CI and the test runs, and adds a regression test for every code fix. The run below used the local workstation: Python 3.12.3, Node.js 22.13.1, Google Chrome 157.0.8103.38 through the system-Chrome fallback, and OpenSCAD 2021.01.

- **CI and build.** Both workflows use the Node 24 releases of their actions (v7 of `checkout`, `setup-python`, `setup-node`, and `upload-artifact`), run on `ubuntu-26.04`, and run once per pull-request push instead of twice. The tests and smoke check use `httpx2`, which Starlette's test client now expects. The production build puts three.js (1,003 kB, 272 kB gzip) and the other libraries (289 kB) in their own chunks, apart from the application's 76 kB. The development server binds to loopback by default, as `dev.sh` already did.
- **Frontend (10 fixes).**
  - **Try again** repeats only the failed step, using the inputs on screen. Before, an error with no retry of its own replayed an earlier step and could silently restore old dimensions and design settings.
  - A failed retrace no longer marks the model outdated.
  - An AI answer no longer takes focus from a field being edited.
  - Focus returns to the control that started busy work.
  - Undoing a suggestion that was never built keeps the model current.
  - Unit switching converts out-of-range entries.
  - Restored project names are cleaned like typed ones.
  - The outline toggle is disabled without a photo.
  - Printer profiles that describe one bed are not reported as ambiguous.
  - Leaving or reloading the page releases its temporary model files.
- **Backend (12 fixes).**
  - Malformed EXIF no longer returns HTTP 500.
  - Camera MPO JPEGs and 16-bit grayscale PNGs trace.
  - A speck inside a hole is ignored like a tiny hole.
  - Outlines now follow pixel edges, not boundary-pixel centres. The old tracing made outer spans 1 px short and holes 1 px large; a 51 px hole in a 401 px part was 2.2 % oversize. The sample is now 34.05 mm tall at 80 mm wide (previously 34.01 mm).
  - Negated wording such as "don't change the thickness" no longer authorizes a size proposal.
  - Expiry deletes only directories holding this application's job files, and it survives a failed pass.
  - Null bytes in frontend paths return 404.
  - Job files use explicit UTF-8.
  - Each hole ring is bounded before parsing.
  - The traversal test now reaches the download route.
  - The benchmark's dimension hint judges the model's raw proposal.
- **Workbench results.** `make test-app` passed with **179 Python tests** (146 before), production typecheck/build, and **23 Chromium browser scenarios** (15 before). The backend tests produced no warnings. `make lint` passed. `scripts/smoke.py` passed against the running service.
- **Regression checks.** 27 new or changed backend tests and 9 browser scenarios failed on the previous code. The strengthened traversal test passes on both versions, because that route was already safe.
- **Reference library (8 fixes; see its [changelog](../reference-library/CHANGELOG.md)).** `make release` passed over `file://` with **157 Python tests**, **25 Node test groups**, **101 page assertions**, **49 Photos assertions**, and **16/16** plate checks. `make test-library` passed the same counts over loopback HTTP.

HawkScan was not run because no `HAWK_API_KEY` is configured. These are software and geometry checks of synthetic fixtures; no part was sliced or printed. The CI results for this change set belong to its pull request.

## Reference library Photos fix: blob-URL race

After Revision 4 merged, both library CI runs failed. The Photos check's final assertion found two "Not allowed to load local resource: blob:null/…" console errors. The same failure appeared locally in about 1 run in 4, and in 1 of 20 instrumented runs, always as a filtered gallery refreshed. The gallery revoked its previous thumbnails' object URLs while those images still referenced them, so a lazy load that started late requested a revoked URL. The fix creates URLs only for the gallery actually shown and detaches old thumbnails before revoking. A new deterministic assertion (49 in total) fails on the previous code and passes now. The library and workbench results for this fix are in its pull request and the library's [verification record](../reference-library/VERIFICATION.md).

## Reference library Revision 4: Photos workspace

This change set adds the library's offline Photos workspace (Revision 4). It shares the browser checks' loopback server so the Photos check runs over both transports, and it keeps `reference-library/.venv` out of the library archive. The workbench code is unchanged. The run below used the same workstation and tools as the section that follows.

- Root commands: `make setup-library` completed, then `make test-library` passed. It ran **129 Python tests** and **22 Node test groups**, then **99 page assertions** and **48 Photos assertions** over loopback HTTP.
- Library: `make release` passed with both browser checks over `file://` (99 and 48 assertions) and **16/16** plate checks after an OpenSCAD render. Two PDF, HTML, and archive builds were each byte-identical, and ReportLab 4.4.9 and 4.5.1 produced the same PDF.
- Workbench: **146 Python tests** and `make lint` passed. The Chromium scenarios were not rerun because no workbench code changed.

The Photos checks use generated images in fresh browser contexts. They do not establish that a particular browser keeps photos for a `file://` page, and they are not a reconstruction or accuracy benchmark.

## Mesh interoperability and library review fixes

This change set addresses the automated review findings on the reference library's STL checker and homography calculator. It also adds `tests/test_mesh_interop.py`, which runs the library's independent STL checker on workbench exports. The run below used the local Linux workstation: Python 3.12.3, Node.js 22.13.1, uv 0.11.16, Google Chrome 157.0.8103.38 through `PLAYWRIGHT_CHROMIUM_EXECUTABLE`, and OpenSCAD 2021.01.

- Workbench: `./scripts/test.sh` passed with **146 Python tests** (the previous 142 plus 4 interoperability tests), production typecheck/build, and **15 Chromium browser scenarios**. `make lint` passed.
- Interoperability: the combined STL, an STL built from a traced photograph with two round holes, and both pieces of a 2 × 1 split bundle are closed, manifold, consistently oriented, and outward-facing. Each has one component and one genus per hole. Their volumes are within 0.01 % of the CAD solid, and split pieces start at the origin. The documented `python3 -m cadkit meshcheck … --expect-mm 80` command exits 0 on a workbench export.
- Reference library: `make release` passed with **129 Python tests**, **12 Node test groups**, **98 browser assertions** over `file://`, and **16/16** plate checks after an OpenSCAD render. The same 98 assertions also passed over loopback HTTP. Regenerated HTML matched the committed file, and the PDF matched its recorded SHA-256.

These are software and geometry checks of synthetic fixtures. They do not establish dimensional accuracy for an arbitrary photograph, and no part was sliced or printed. The CI results for this change set belong to its pull request.

## Repository command integration

The root Makefile exposes setup, build, test, and lint commands for the workbench and reference library while preserving each component's existing entry points. The combined `make setup` completed successfully. `PICAD_TEST_URL=http://127.0.0.1:8001 make test` then passed against an isolated workbench instance:

- Workbench: **142 Python tests**, production typecheck/build, and **15 Chromium browser scenarios**.
- Reference library: **119 Python tests**, **11 Node tests**, and **98 browser assertions** over loopback HTTP.

There were no failed or skipped tests in that completed run. `make lint`, shell and JavaScript syntax checks, and documentation file-link checks also passed. The library HTTP server closed after both a successful check and a deliberately failed browser launch. Interpreter paths containing spaces were checked through the library Makefile. No generated library content or dependency versions changed.

Direct library browser checks retain the `file://` default. This managed browser blocks that transport; the local pass above establishes HTTP behavior. The library CI checks both transports. Remote results below apply only to their named commits.

## Current design, print and assistant changes

The complete `PICAD_TEST_URL=http://127.0.0.1:8001 ./scripts/test.sh` run passed against an isolated instance of the design, print, and assistant implementation: **142 Python tests**, production typecheck/build, and **15 Chromium browser scenarios**, with no failures or skips.

The Python checks comprise 34 original CAD/API tests, 26 real geometry/printing tests, 6 printer-catalog tests, 69 assistant tests, and 7 benchmark tests. The browser run includes the original six workflows, five assistant-control scenarios, and four design/print scenarios.

Additional verified behavior:

- XY/thickness design scales change real STEP/STL geometry while preserving measured source inputs. Split solids are distinct pieces, preserve total volume, and match their preview meshes and ZIP manifest.
- Nozzle-relative simplification changes the actual CAD/DXF outline and retains holes. Printer checks use the exact matching nozzle profile, mark ambiguous/shaped/excluded beds unverified, and check margins, height, and 90-degree rotation.
- Version 2 saves restore design and appearance; version 1 imports still work. Invalid oversized recipes preserve the current project, and backend-normalized printer dimensions reach the interface and resaved recipe.
- Apply is explicit. Undo after a completed AI-assisted build restores the prior actual preview and settings; exports stay stale until a correct rebuild. Manual edits invalidate old proposals; stopped waits ignore late answers.
- Actual split meshes support assembled/separated inspection without changing downloaded ZIP bytes. A real WebGL context loss recovers through Retry. A retired-canvas event regression was found and fixed before this passing run.
- The expanded controls pass the selected axe-core checks on a 390 px viewport. Printer search tolerates punctuation and spacing. These checks are not a claim of complete accessibility conformance.
- The catalog contains 429 model groups, 70 manufacturer/profile families, and 1,106 nozzle profiles. Two imports of the pinned source produced identical bytes; three familiar models were independently checked against their inheritance chains. Unknown hardware capabilities remain unknown.

Ruff, touched frontend/browser-source Prettier checks, shell syntax, and local documentation links pass. The new printer data is fetched only when the design panel opens. No model weights or Ollama binaries are committed or downloaded in CI.

## Original CAD release: local results

| Check | Observed result |
| --- | --- |
| `./scripts/setup.sh` | Passed. Reused the Python environment, performed a frozen uv sync and clean npm install, and built the frontend successfully. |
| `./scripts/test.sh` | Passed: 34 backend tests, production typecheck/build, and 6 Chromium browser tests. No failed or skipped tests in that completed run. |
| Mobile typography follow-up | The affected keyboard/accessibility/mobile scenario passed again after the final helper-text adjustment. |
| Python lint and shell syntax | Ruff and `bash -n` passed for the application, backend tests, smoke helper, and shell scripts. |
| Frontend formatting | Prettier check passed for TypeScript, TSX, CSS, HTML, and browser-test/configuration files. |
| Package advisory check | `npm audit` reported zero known advisories at the time of this check, including development dependencies. |
| Running development service | The smoke helper passed through the Vite proxy on port 4173: served interface, traced sample, built solid, and downloaded STEP. |
| Visual comparison | [Passed](../design-qa.md), with paired source/implementation evidence and desktop/mobile captures. |

## Optional local assistant

The assistant uses the deterministic tracing and CAD pipeline. Proposals require user review; measured width and thickness are never proposal fields. Explicit design percentages can resize the resulting geometry.

- The 69 assistant checks and 7 benchmark-report checks are included in the complete 142-test run above. They use a local test HTTP daemon or explicit fixtures and do not measure an LLM's quality.
- The assistant checks cover loopback-only connections, rejected remote URLs and cloud aliases, unavailable/empty model lists, no automatic pulls, bounded context, discarded invalid or dimensional proposals, malformed output, timeout recovery, and the cancellation/concurrency boundary.
- Ruff passed across `backend`, `scripts`, and `tests`; the Ollama shell helper passed syntax checks and a verified-install run. Frontend type checking/build and touched-source Prettier checks passed.
- The actual **Ollama 0.40.15** runtime downloaded from its official GitHub release, matched SHA-256 `628c018404a4206493efd38e46251c154ede5141b8b8dc85c659b3b027c47379`, and started on `127.0.0.1:11434` with `OLLAMA_NO_CLOUD=1`.
- Live API checks reported the runtime version and an empty model list. The CAD backend correctly reported Ollama running with no models and returned HTTP 409 for an uninstalled model without changing CAD state.
- The actual `qwen3:1.7b` pull failed at the model manifest because the managed proxy denied `registry.ollama.ai`. The [recorded comparison preflight](benchmarks/ollama-preflight.json) found all three shortlisted models missing and attempted **zero inferences**. Model weights, answer quality, memory use, and inference speed remain unverified.

The model shortlist is provisional. See [local AI setup](ollama.md) and [model research](ollama-models.md). Network draft changes must be applied before downloading and comparing the candidates; integration fixtures are not substitutes for that test.

## GitHub-hosted CI

Both workflows completed with **Success** for merge commit `5d6a446d6175e4ad1bd0c01c0166b05e0d1e393a`:

| Workflow | Recorded run | Scope |
| --- | --- | --- |
| Validate workbench | [42528803054](https://github.com/bartytime4life/Pictures-to-3D-CAD-Models/actions/runs/42528803054) | Locked workbench setup/build, Chromium installation, Ruff, Python and browser workflow checks |
| Validate reference library | [42528803055](https://github.com/bartytime4life/Pictures-to-3D-CAD-Models/actions/runs/42528803055) | Library regeneration and drift checks, Python/Node tests, required OpenSCAD plate pipeline, and browser checks |

These runs use `ubuntu-latest`, Python 3.12, and Node.js 24. They validate that exact merge commit. They do not validate later repository-command or browser-transport changes before those changes receive their own completed runs.

Earlier workbench evidence remains available: the [feature run](https://github.com/bartytime4life/Pictures-to-3D-CAD-Models/actions/runs/42528243229) passed for `f4b924517c6f58fe34686f380c478e55ba67d4ef`; the [original CAD run](https://github.com/bartytime4life/Pictures-to-3D-CAD-Models/actions/runs/42519068333) passed for `96d73c6ef1b6ee50759f1835e63717835772b4f1`.

The library has a separate [verification record](../reference-library/VERIFICATION.md) describing its 157 Python tests, 25 Node test groups, and browser assertions. Those checks are additional to the workbench's 179 Python tests and 23 browser scenarios; they do not evaluate real photograph reconstruction, physical printing, or LLM quality. Counts, skips, and browser transport belong to the particular recorded invocation rather than the mere presence of a test command.

## Geometry and API evidence

The synthetic reference profile is 100 × 60 units with two 10 × 10 square holes. Scaling to 80 mm width and extruding 4 mm produces an 80 × 48 × 4 mm solid with expected volume **14,848 mm³**.

The backend suite verifies:

- Correct dimensions, positive volume, expected hole count, and matching settings revision.
- STEP re-import as one valid solid with the expected dimensions and volume.
- Binary STL structure, expected bounds, and exactly two incident triangles at every welded mesh edge.
- Independent STL checks by the reference library's `cadkit` (see above): closure, vertex manifoldness, orientation, one component, and one genus per hole for combined, traced, and split exports.
- DXF millimeter units and three closed profile rings for the two-hole fixture.
- Reproducible project-recipe content.
- Trace hierarchy, foreground inversion, EXIF orientation, and removal of source metadata from the normalized display image.
- Invalid image data, empty/edge-clipped images, upload and decoded-pixel limits.
- Nonfinite/invalid dimensions, invalid or intersecting profiles, invalid download paths, expiry, and deletion.
- CAD timeout cleanup, storage-capacity preservation, one-at-a-time image tracing, repeated request cancellation, and cleanup protection during active CAD work.

These fixtures establish software behavior under their stated conditions. They do not establish a dimensional accuracy guarantee for arbitrary photographs or replace physical measurement.

## Browser evidence

The original six scenarios below also passed in the complete 15-scenario run against the current built application:

1. Trace the supplied sample, render the actual solid, and download STEP, STL, and DXF files with format checks.
2. Change thickness, invalidate old exports, rebuild, switch display units without altering physical size, save a recipe, and restore/rebuild it.
3. Upload a photo, require measured dimensions, build a part, and preserve the prior valid result after a malformed upload.
4. Check keyboard dialog opening/closing and focus restoration, run axe-core A/AA rules on the workbench, and operate the export dialog at a 390 px mobile width without horizontal overflow.
5. Remove the current server artifact, surface its failed download in the UI without downloading an error file, and rebuild successfully.
6. Clear temporary exports through the interface, retain editable dimensions and outline, and build again.

The sample scenario recorded no JavaScript page exceptions or browser console errors. Expected failed HTTP requests in negative scenarios were checked as recovery behavior. The workbench returned zero violations in the selected axe-core rules. Complete screen-reader, cross-browser, and device-lab testing remain outside this run.

The final mobile typography change was followed by a passing rerun of scenario 4 against the development server. The local HTML Playwright report reflects the most recent local invocation. The GitHub workflow retains its own browser reports and failure traces according to its seven-day artifact policy.

## Runtime and reproducibility

- Tested runtime: Python 3.12.14, Node.js 24.22.1, npm 11.9.0, uv 0.13.5.
- Dependencies are recorded in `uv.lock` and `package-lock.json`; setup preserves both locks.
- Python is restricted to 3.12 because the selected CAD binary stack includes VTK 9.3.1 wheels through CPython 3.12. The project does not claim Python 3.13 support.
- The local machine already provided uv. The setup script's uv-absent bootstrap branch was not separately exercised in the local validation run.
- The service uses one API process and bounded CAD subprocesses. No GPU or third-party reconstruction API was required.
- A development startup and shutdown were exercised; the final single-service startup serves the built interface and API together.
- The Sites preview relay was unavailable. Actual Chromium against the application provided browser evidence; there is no published site or user-facing hosted preview.

## Remaining notices and limits

The build and backend tests run without warnings. The 3D stack is still the largest download: three.js is a 1,003 kB chunk (272 kB gzip) that loads with the page because the preview is on the first screen. The build's chunk-size limit sits just above it, so unexpected growth still warns. In the browser console, React Three Fiber 9.8.2 logs a `THREE.Clock` deprecation warning. It comes from the library, not this application, and only its version 10 pre-releases change it. Renderer dependency warnings are distinct from application console errors.

This is a working single-user, constant-thickness profile workbench. It has no public-service authentication, collaborative project database, arbitrary-object reconstruction, manufacturing certification, or validated metrology. See [scope](roadmap.md), [capture guidance](capture-guide.md), and [data handling](privacy-security.md).

## Independent height decision

The [engineering check](engineering-model.md) uses explicit user-entered bounds and a strict interval decision. [Audit and verification](validation/engineering-audit.md) records the scope, baseline finding, arithmetic oracle, recipe/state checks and browser evidence. This is synthetic software evidence; physical accuracy remains unqualified.

## Mathematics and science audit — November 16, 2026

The [current audit](science-audit.md) starts from PR #154's merged source and
maps calibration, optics, constrained fitting, geometry, uncertainty and relief
depth to their assumptions and evidence. Its [reproducible identity report](validation/evidence/science-audit-20261116/model-identities.json)
checks twelve Gaussian quadratic-light cases: maximum analytic/quadrature
difference `9.95e-14` light units, with maximum 128/256-order difference
`1.88e-12`. These are mathematical subproblem checks, not photo accuracy.

An independently integrated affine-light example retains an unresolved
two-dimensional model discrepancy: edge level `100.5984134206` versus the
normal-line routine's `99.9999478413`. The report does not label this outcome
a model pass. Updated relief guidance also states the conditions on learned
inverse depth and generalized bas-relief ambiguity. No two-dimensional optical
correction, metric learned-depth recovery or physical qualification is delivered.

Final local workbench verification: **1,479 Python tests passed**, 2 skipped,
and 5 tests that launch installed Blender deselected; all **6 reference-sheet
browser scenarios** passed against a dedicated rebuilt local app. Production
build, Python lint, frontend formatting and the new-report formatting passed.
The [commands, source bindings, exclusions and log hashes](validation/evidence/science-audit-20261116/verification.json)
retain that scope. This is not a full reference-library, all-browser,
hosted-CI, installed-runtime or physical qualification.

## Experimental normal derivative

The [frozen replay](validation/finite-analytic-normal-information.md) records 578 comparisons and ten trials. Only three trials improved conditional held-out RMS. The [error-control checks](validation/finite-normal-error-control.md) preserve the earlier failure.

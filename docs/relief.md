# Relief and lithophane studio

The studio turns any picture into a printable 3D surface without CAD work. Open the **Relief & Lithophane** tab in the header (or go to `/#relief`), choose a picture, and the model builds automatically. Both studios share one header: its tabs switch between **Flat part**, **Relief & Lithophane** and the **OpenSCAD** workspace, and on narrow screens every icon keeps a short label.

![Relief studio with the generated moon sample, its height map and 3D preview](images/relief.png)

The page shows the generated moon sample. The sample image is procedurally generated (a lit sphere with synthetic craters); it is not a photograph or third-party artwork.

The start screen shows the samples as a gallery: each card shows the picture the sample uses and says what it makes. The elevation sample is a TIFF, which browsers cannot display, so its card shows a globe icon instead. Two of the samples, produced together by [`scripts/generate_relief_samples.py`](../scripts/generate_relief_samples.py) from one seeded crater list, show the difference between brightness and true height:

- **Moon photo** loads the lit "photograph". Its relief follows *brightness*: the sunlit side comes out high and the shadowed side low, so it embosses the picture rather than recreating a ball. Brightness in a photo depends on lighting, not only on shape.
- **Moon depth map** loads the true height of the same sphere and craters as a 16-bit depth map, with white at 1.1 sphere radii. The card sets *Picture type* to depth map, turns auto levels off and sets Thickest to 34.6 mm. At 100 mm wide the sphere's radius is 30 mm, so the 33 mm span makes the dome a true hemisphere.
  - On a 1.6 mm base, the built dome's median height matches √(R² − r²) to within about 0.1 mm from the centre out to r = 28 mm (0.02–0.09 mm low at r = 0, 10, 20, 25 and 28 mm; 0.12 mm at worst on a 0.25 mm ring scan; the test allows 0.6 mm). The craters pull the median slightly low.
  - Its volume is 0.22 % below an ideal hemisphere plus base (67,779 against 67,926 mm³); the craters account for the difference.
  - To keep the hemisphere at another width, keep *Thickest − Thinnest* at 0.33 × the width.

| Mode | What you get | Typical use |
| --- | --- | --- |
| **Relief** | Raised picture on a flat base. Bright areas are high (or low, with **Sunken**). | Plaques, tactile pictures, embossed signs, textures |
| **Lithophane** | Thin panel whose thickness varies so that light shining through it reproduces the picture. | Lamp shades, window panels, night lights |

## Use it

1. Choose **Relief** or **Lithophane**.
2. Drop in a PNG, JPEG, WebP, HEIC or AVIF picture (up to 32 MiB), or pick the **Moon photo** sample. A picture larger than 1,400 pixels on its long side is reduced to 1,400 first; in Photo mode it is reduced by averaging its linear light, so fine light and dark detail keeps its brightness; depth maps and AI-depth inputs are resampled. A 16-bit grayscale PNG is read at full depth, so depth maps from other tools keep all 65,536 levels. To raise the *shape* of what a photo shows rather than its shading, use [AI depth](#ai-depth-from-an-ordinary-photo).
3. Set **Picture width**, the **Thinnest** and **Thickest** walls, and an optional **Frame**. The picture's height follows its aspect ratio; a frame is added outside the picture at full thickness.
4. Lithophane only: set the filament's **Half-value thickness** (see [calibration](#calibrate-a-filament)). The line under the build button shows the light range those settings can produce.
5. Changes apply on their own: about 0.7 s after you stop typing, the model rebuilds and the previous one is deleted from the server's temporary storage. While a rebuild is pending, the preview reads *Previous model · updating when you pause* and downloads are disabled. If the server rejects a setting, the error is shown once and the same settings are not retried; **Update model** retries by hand. If another model is still being built, the page waits for it (the server's `Retry-After`) instead of failing.
6. Download **STL** or **3MF** for your slicer, or the **Blender ZIP** to keep editing.

**Fine-tune** holds the optional controls: picture type (photo, photo → AI depth, depth map, or [elevation map](#elevation-maps-real-terrain-at-true-scale)), tone curve, auto levels, edge-preserving noise smoothing, nozzle width, the nozzle detail filter, sample spacing, material (for the mass estimate) and preview colour.

The 3D preview uses a low raking light so shallow relief is visible. It is a lighting choice only; the geometry is never exaggerated. The left panel switches between your picture and either the **height map** (relief: lighter is taller) or the **backlit prediction** (lithophane: the Beer–Lambert model of what the lit panel should look like).

## The science

Each step below is implemented in [`backend/relief.py`](../backend/relief.py) and checked by [`tests/test_relief.py`](../tests/test_relief.py).

### Colour to light

8-bit photo samples are sRGB-encoded. They are decoded to linear light with the IEC 61966-2-1 transfer function (linear below 0.04045, otherwise ((v + 0.055) / 1.055)^2.4) and combined into relative luminance

Y = 0.2126 R + 0.7152 G + 0.0722 B

using the Rec. 709 / sRGB primaries. A 16-bit grayscale image, or a picture marked **Depth map**, is treated as data and used without colour decoding.

### Relief: perceived lightness to height

Human lightness perception is roughly a cube root of luminance. A relief therefore maps CIE 1976 lightness L* = 116 f(Y) − 16 (with the standard linear segment near black) to height, so equal height steps look like equal tone steps. **Auto levels** (on by default) stretches the 0.5th–99.5th percentile tones to the full range, so the thinnest and thickest settings are actually reached. An optional tone curve raises the normalized value to the power γ before scaling to the thickness range.

### Lithophane: Beer–Lambert transmission

Light crossing an absorbing layer of thickness t is attenuated exponentially: T(t) = exp(−μ t). Relative to the thinnest wall, the viewer sees Y = exp(−μ (t − t_min)), so each point needs a thickness

t = t_min − ln(Y) / μ.

Here Y is the target's relative luminance. With **Auto exposure** (on by default) the photo's luminance is first divided by its 99.5th percentile, so the brightest 0.5 % of points print at Thinnest; without it, Y is the photo's own luminance. The material is described by its **half-value thickness** h, the extra thickness that halves the light, with μ = ln 2 / h. The panel's light range is (t_max − t_min) / h stops, or a contrast ratio of exp(μ (t_max − t_min)). Tones darker than that print at full thickness and are reported as **clipped shadows**. **Tone accuracy** compares the CIE L* of the target with the predicted transmission where the panel can show the tone, after filtering and quantization. A ΔL* of about 1 is barely visible.

Real filament also scatters light, so Beer–Lambert is a first-order model. The default half-value thickness, 0.5 mm, is a placeholder, not a measurement. Calibrate the filament you use.

### Printable detail

A nozzle cannot form lateral detail much narrower than its line width. When the nozzle filter is on, the thickness map is low-pass filtered with a Gaussian whose full width at half maximum equals the nozzle width (σ = w / (2 √(2 ln 2)) ≈ 0.4247 w). The RMS and maximum height removed are reported. Noise smoothing uses a bilateral filter, which averages only neighbouring samples of similar tone and so preserves edges.

Points are sampled every half nozzle width by default, and at least every 0.1 mm. When the grid is coarser than the photo's pixels, a Gaussian pre-filter (σ = half the sample step) removes detail the grid cannot represent, to avoid aliasing. The picture area is capped at 250,000 points; wider parts get a wider spacing, and the notes say so. A frame adds points beyond that cap. If the samples are finer than the photo's pixels, the notes say that too: interpolation adds no detail.

### Geometry and its checks

The thickness map is quantized to 16 bits (steps of span / 65,535, under 0.04 µm for typical settings). The STL, 3MF, height-map PNG and Blender scene all describe exactly that quantized surface.

Each grid cell is split into two triangles along the diagonal with the smaller height change, which follows ridges instead of cutting across them. Vertical walls drop to a flat base at z = 0, triangulated as a fan around an interior centre vertex so no triangle is degenerate. Every build is then checked independently:

- **Watertight and oriented:** every directed edge occurs once and its reverse occurs once.
- **One solid without holes:** the Euler characteristic V − E + F equals 2, which for one connected closed surface means genus 0 (the generators build one connected surface).
- **Volume, two ways:** the divergence-theorem sum of signed tetrahedra must agree, to 10⁻⁹ relative, with the sum over top triangles of projected area × mean height. That is the same theorem applied with the field (0, 0, z), for which the walls and base contribute nothing.

The mass estimate is volume × a typical datasheet density at 100% infill (PLA 1.24, PETG 1.27, ABS 1.04, ASA 1.07, TPU 1.21, nylon 1.14 g/cm³). Slicer infill settings change the real mass.

A height field printed flat has no overhangs. Slope figures describe how steep the surface gets, not a support requirement.

## AI depth from an ordinary photo

A photo's brightness depends on lighting as much as on shape, so **Photo** mode embosses the picture: the moon sample's sunlit side comes out high and its shadowed side low. **Photo → AI depth** instead estimates which parts of the scene are nearer, and raises those. It runs a small neural network on this computer's CPU; nothing is sent anywhere.

![AI depth turns the lit moon photo back into a dome](images/relief-ai-depth.png)

### Install it (once)

The model is optional and not downloaded by setup:

```bash
make depth-model
```

This runs `./scripts/depth-model.sh install`, which downloads **Depth Anything V2 Small** (99 MB, Apache-2.0) as the [onnx-community ONNX export](https://huggingface.co/onnx-community/depth-anything-v2-small) at a pinned revision, checks its SHA-256 and saves it as `.local/depth-model/depth-anything-v2-small.onnx` (or `PICAD_DEPTH_MODEL`). `./scripts/depth-model.sh status` re-checks the file and `remove` deletes it. The workbench checks the same hash before it loads the model, and refuses a different or damaged file. It runs with [ONNX Runtime](https://onnxruntime.ai/) on the CPU; no GPU is needed. `GET /api/relief/depth` reports whether the model is ready without running it.

The larger Depth Anything V2 models are licensed for non-commercial use only, so they are not offered.

### Use it

Pick the **Moon photo + AI depth** sample, or open **Fine-tune** and set **Picture type** to **Photo → AI depth**; the model rebuilds when you pause. The choice is unavailable until the model is installed, and applies to flat reliefs only: lithophanes need the photo's light, and spheres need a world map, so those use the photo instead.

The left panel's **Heights** view shows the estimate, and **AI depth map** downloads it as a 16-bit PNG (white = nearest) that you can edit and load back in as a depth map. The science check names the model, revision, network input size and time.

### What the network can and cannot tell you

- **Pre-processing** follows the model's published processor exactly. The picture is scaled, keeping its aspect ratio, so that the side whose scale factor is closer to 1 becomes 518 pixels. Each side is then rounded to a multiple of 14, the network's patch size. A 900 × 640 photo becomes 728 × 518. If that would make the long side exceed 1,554 pixels, as for a large picture more than 3:1, the long side is limited to 1,554. Pixels are resampled bicubically and normalized with the ImageNet mean and standard deviation.
- **Output.** The network predicts *relative inverse depth*: larger values mean predicted nearer surfaces. [Its affine-invariant training objective](https://arxiv.org/html/2406.09414v2) does not guarantee correct ordering on a particular photo. Under the ideal relation d = a / z + b, two distinct measured camera depths determine a and b; further reserved depths must check that relation. An ordinary uncalibrated photo supplies no metric depths. The output is resampled to the photo's pixels and stretched to 0..1 with white = nearest; this does not preserve physical depth ratios.
- **Size** therefore comes only from your **Picture width**, **Thinnest** and **Thickest**, exactly as for any depth map. Auto levels and the tone curve then shape the height range.
- **Flattening is legitimate.** A relief is a compressed rendering of depth anyway. Under orthographic viewing, a surface and a flattened, tilted copy of it shade identically under suitably changed lighting (the generalized bas-relief ambiguity: Belhumeur, Kriegman and Yuille, 1999). Sculptors exploit this. Your thickness range sets the compression.
- **Hidden surfaces stay hidden.** The network can only reason about what the photo shows. The moon sample's night side is black, so the estimated dome stops at the terminator instead of completing the disc.

### Measured on the moon sample

The moon photo and its depth map come from the same procedural sphere, so the true height behind the photo is known. `make depth-benchmark` ([`scripts/depth_benchmark.py`](../scripts/depth_benchmark.py)) compares both ways of getting height from the photo. Spearman's ρ measures ordering only (+1 = the same order as the truth). The aligned error is the RMS error after the best scale and shift, as a share of the true height span.

| Height from | Region | Spearman ρ | Aligned RMS error |
| --- | --- | --- | --- |
| Brightness (Photo mode) | sunlit disc (35% of picture) | −0.16 | 21.8% |
| AI depth | sunlit disc | **0.94** | **8.7%** |
| Brightness (Photo mode) | whole disc (40%) | 0.13 | 22.5% |
| AI depth | whole disc | 0.93 | 15.8% |
| Brightness (Photo mode) | whole picture | 0.87 | 19.2% |
| AI depth | whole picture | 0.83 | 11.9% |

On the sunlit surface, brightness follows the lighting and is unrelated to height; the network recovers the dome. Over the whole picture, brightness ranks well only because the black sky and the black, zero-height background coincide. The network's background is a soft gradient rather than flat. These figures come from one synthetic scene rendered with Lambertian shading. They show the method working, not its accuracy on your photographs. A `tests/test_depth.py` check asserts ρ > 0.9 and aligned error < 12% on the sunlit disc whenever the model is installed.

Inference took 0.4–0.7 s for the 728 × 518 moon on the 2026-11-14 test machine's CPU; a whole build took about 2.3 s.

## Spheres: globes and moon lamps

Choose **Shape: Sphere** to wrap the picture around a hollow ball instead of a flat panel, or pick the **Moon lamp** sample. With **Lithophane** this makes a lamp: a light inside shines out through walls whose thickness follows the picture. With **Relief** it makes a raised globe.

![Moon lamp from the generated moon map, with its sphere checks](images/relief-sphere.png)

- **Picture.** Use a 2:1 equirectangular "world map": longitude runs across, 0–360° eastward, and the rows run from the north pole at the top to the south pole at the bottom. The left and right edges meet seamlessly. Other shapes are stretched to fit, and the notes say so. The moon map sample, `moon-map.png`, comes from the same generator script. Its maria and power-law crater sizes are placed by great-circle distance, so nothing stretches near the poles.
- **Sizes.**
  - **Sphere diameter** is the outside at the thickest wall.
  - The inside is a smooth sphere of diameter D − 2 × Thickest.
  - **Bottom opening** is the diameter of the hole in that inside sphere, for the light and its cable.
- **Flat base.** One horizontal plane cuts both the inside and outside surfaces at the height where the opening has that diameter. A **Collar** band at full thickness keeps the outside cut circular, so the flat ring between the two cuts lies on the print bed. Its area is reported.
- **Physics.** A light at the centre shines along the radius, crossing exactly t of plastic, so the lithophane mapping t = t_min − ln(Y)/μ is unchanged. Seen from outside, a view ray at distance ρ from the centre of a uniform wall crosses √(R_out² − ρ²) − √(R_in² − ρ²) of plastic, more towards the edge. That is why lamps darken at their rim.
- **Detail filter.** On a sphere, a picture column is narrower near the poles (radius × sin θ × Δλ). The nozzle filter therefore uses one Gaussian width along meridians and a per-row width along parallels. The along-parallel part is applied as a circular convolution with transfer function exp(−2π²σ²f²), so it wraps across the seam.
- **Checks.**
  - The solid is a thick bowl: one closed surface with Euler characteristic 2.
  - Its divergence volume is computed about two origins, the sphere's centre and the bed origin. The two agree only for a closed surface.
  - The report gives the difference between the triangle mesh and the smooth surface's volume, which is integrated numerically; it is about 0.5 % for the 100 mm sample lamp and grows with diameter, because the inner surface's mesh is coarse beside a thin wall (0.2 % at 60 mm, 0.8 % at 150 mm and 1.4 % at 250 mm with a 0.8–3 mm wall).
  - It also reports the share of surface that faces downward more than 45° from vertical, mostly the inside of the dome, which prints as a ceiling.
- **Printing.** Print standing on the flat opening ring and check supports in your slicer. The outer surface is limited to 200,000 points; larger spheres get a wider spacing, and the notes say so.
- **Blender.** The ZIP builds the same triangles, ordered and oriented identically. A Geometry Nodes modifier moves each outer point outward along its radius by Strength × height-map value. Lamps render in Cycles with an emitting sphere just inside the wall, standing in for light scattered by the plastic.

## Elevation maps: real terrain at true scale

Set **Picture type** to **Elevation map** (under *Fine-tune*), or pick the **Moon elevation globe** sample, to build a relief from measured heights instead of picture tones.

- **Input:** a single-band TIFF or PNG of heights: 32-bit float, or signed or unsigned 16-bit integers. Choose the unit under **Heights are in**: kilometres, metres, or half-metres. Samples that are not numbers, or that lie beyond ±10⁷ (common fill values), are replaced by the median height and reported. Large maps are reduced by area averaging to at most 2,048 samples on their long side.
- **True scale:** heights become millimetres at the model's own scale.
  - Flat: mm per km = Picture width ÷ **Ground width** (the real distance across the map).
  - Sphere: mm per km = sphere radius ÷ **Body radius** (Moon 1,737.4 km, Earth 6,371 km, Mars 3,389.5 km).
- **Exaggeration:** **Exaggeration** multiplies that scale. Real terrain is small at print scale. The generated moon's 11.8 km of relief is 0.34 mm on a 100 mm globe, so the sample uses 12×, which is 4.07 mm.
- **Thickest is set by the data:** Thinnest + exaggerated relief. The lowest height maps to Thinnest. A pit narrower than the sample spacing is averaged away by the sampling grid's anti-aliasing filter (and, slightly, by the nozzle filter), so the printed minimum can be higher; the moon sample's deepest pit, one pixel of the map, prints at 2.8 mm on a 2 mm Thinnest. Tone settings (auto levels, tone curve, raised/sunken, noise smoothing) do not apply to measured heights. If the relief would exceed the 40 mm limit, the message names the largest exaggeration that fits, rounded down. If it would not fit inside the sphere, the message asks for a lower exaggeration or a larger sphere.
- **Elevation maps make reliefs only.** A lithophane's thickness encodes light, not height.

**NASA's Moon.** NASA's Scientific Visualization Studio publishes the [CGI Moon Kit](https://svs.gsfc.nasa.gov/4720), with displacement maps from LRO's laser altimeter (LOLA) at 4, 16 and 64 pixels per degree. Its page describes the formats:
- "floating-point TIFFs in kilometers, relative to a radius of 1737.4 km": choose *Kilometres*;
- "unsigned 16-bit TIFFs in half-meters", offset by 10 km so that all values are positive: choose *Half-metres*. The offset does not matter here, because only height differences shape the relief.

`ldem_4.tif` (1440 × 720, 4.0 MB), `ldem_4_uint.tif` (2.0 MB) and `ldem_16_uint.tif` (5760 × 2880, 31.7 MB) fit within the 32 MiB upload limit; `ldem_16.tif` (63.3 MB) and the 64 pixel-per-degree files do not. The page says the map is "centered on 0° longitude". The studio puts the image's left edge at its own 0° meridian, which only rotates the globe. NASA asks that the data be credited to "NASA's Scientific Visualization Studio", and notes the kit is meant for rendering. For science, use the source LOLA data.

The generated sample, `moon-elevation.tif`, uses the same layout: 1440 × 720 float32 kilometres. It is produced by [`scripts/generate_relief_samples.py`](../scripts/generate_relief_samples.py) from the same features as `moon-map.png`. Maria are about 2 km deep. Craters follow simple-crater proportions, with depth ≈ 0.2 × diameter and rim height ≈ 0.04 × diameter, capped at 4 km and 1 km.

## Calibrate a filament

Lithophane mode adds a **Calibration wedge** download: eight steps, each 10 × 25 mm, from the thinnest to the thickest wall. The wedge's risers are 0.02 mm ramps, far below printing resolution, and its volume equals that of ideal vertical steps.

1. Print the wedge in the filament you will use, with the same layer height and orientation you plan for the lithophane.
2. Hold it in front of the light you will use and photograph it with exposure and white balance locked, or measure each step with a light meter.
3. Enter each step's brightness under **Calibrate your filament**: pixel values (0–255) from a photo, or light-meter readings in any unit.
4. Press **Fit half-value thickness**. The app linearizes pixel values from sRGB, fits ln Y = a − μ t by least squares and reports the half-value thickness with its standard error and R². Readings at or near 0 or 255 carry no slope information and are skipped.
5. Press **Use this value**; the model rebuilds with it.

A high R² supports the exponential model for that filament and light; a low one means the readings are noisy, saturated or not in step order.

## Blender

The **Blender ZIP** rebuilds the exact exported solid as an editable Blender scene:

- `build_relief.py` is a static script from this repository. It contains no project values.
- `relief.json` holds the dimensions, sample spacing and thickness range.
- `heightmap.png` is the 16-bit height map, one pixel per surface point.
- `model.stl` is the same geometry as the STL download.
- `README.md` explains the files, and `manifest.json` lists their SHA-256 hashes.

Extract the ZIP and run `blender --python build_relief.py` in that folder. Alternatively, open the script in Blender's **Scripting** workspace and press **Run Script**. The scene contains:

- **Relief**: the same flat base, walls and triangulation as the STL. Its top vertices (vertex group `surface`) are lifted by a **Displace** modifier that reads the height map at pixel centres without interpolation. The modifier's *Strength* is the thickness span; change it to rescale the relief live.
- **Lithophanes:** a Cycles scene with a backlight panel and a *Volume Absorption* material whose density equals μ per millimetre. A render is a physical simulation of the Beer–Lambert prediction.
- **Reliefs:** a sun 25° above the horizon for a flat relief and 20° for a sphere (raking light), and the chosen colour.

Scene units are millimetres. Sphere scenes replace the Displace modifier with a Geometry Nodes modifier named *Radial height* (input *Strength*), because a sphere's thickness is added along each radius. To print an edited version, export STL with *Apply Modifiers* on and re-check it in your slicer; Blender edits do not update the studio.

The script also runs headless for checks:

```bash
blender -b --python build_relief.py -- --report report.json --export-stl out.stl
```

Add `--render out.png` to render the scene or `--save scene.blend` to keep it.

### Open Blender directly

On your own computer, the studio can open the scene for you. Start the server with the launcher enabled:

```bash
PICAD_ENABLE_BLENDER_LAUNCH=1 make start
```

The launcher looks for `blender` on `PATH`, then the Snap, macOS and Windows install locations. Set `PICAD_BLENDER=/absolute/path/to/blender` to choose one; it must be a single executable path, not a command line. **Open in Blender** then extracts the generated ZIP to `.local/blender-handoffs/<id>/` (or `PICAD_BLENDER_HANDOFF_DIR`) and starts `blender --python build_relief.py` there, without a shell. These copies remain until you remove them. Like the slicer launcher, it accepts only a same-origin JSON request from a loopback client, and `GET /api/blender` reports availability without starting anything. The installed version is not checked. The script was written for Blender 4.2 LTS or later and tested with Blender 5.3.0.

## Limits

- One picture carries no true depth. Photo mode makes a tone map, not a reconstruction of the photographed object's shape. AI depth and depth maps from other tools supply *estimated* relative depth: plausible ordering, unknown scale, nothing behind what the photo shows.
- Beer–Lambert ignores scattering, layer lines and colour. Thin walls under about 0.6 mm may print poorly; the defaults stay above that.
- Tone accuracy, light range and mass are model predictions. They are not measurements of a printed part.
- The source picture is uploaded to this app's backend, used once to compute the thickness map and deleted. Recipes and Blender ZIPs never contain it.

See the [science audit](science-audit.md) for the assumptions and limitations behind these calculations.

# Unity uGUI Layout Probe

**[Download the offline viewer](https://github.com/icekree/unity-ugui-layout-probe/releases/download/v0.2.0/viewer.html)** · Open viewer.html in your browser. Switch among seven built-in scenes, search nodes and inspect their parent paths. Orange dashes mark original bounds, green outlines show ancestor clipping. Load a generated summary.json locally. No server required.

![Offline layout inspector](examples/inspector.png)

[![Linux geometry and demo CI](https://github.com/icekree/unity-ugui-layout-probe/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/icekree/unity-ugui-layout-probe/actions/workflows/ci.yml)

Experimental Python geometry helpers for Unity uGUI layouts, with synthetic JSON/PNG demos, explicit unknowns, and a bounded case study.

**Experimental v0.2.0.** For developers who want to inspect an explicitly supplied RectTransform hierarchy, understand static overflow calculations, or reuse a small geometry reference. No game, IPA/APK, Unity installation, or Unity project is required.

Created by [icekree](https://github.com/icekree). Standard layout and clipping formulas are established work; this project contributes its implementation, explicit failure handling, original examples and verification.

| Start here | What you get |
| --- | --- |
| [Run the demo](#run-and-inspect) | Seven original scenes, exact measurements and explicit unknowns |
| [Borrow the geometry](docs/recttransform-overflow-python.md#reuse-only-the-standard-library-geometry) | A runnable standard-library example and hand-derived expectations |
| [Read the engineering case](docs/case-study.md) | Version, object and ZIP difference checks, with bounded evidence |

Input: [seven original JSON scenes](examples/layouts.json). Output: `summary.json`, numbered PNGs and an overview, generated from rectangles rather than game artwork.

Clone or download this repository and enter its directory first, then run:

```sh
uv run --with-requirements requirements.txt python demo.py
```

**Limits:** no systematic comparison against native Unity runtime results has been completed. Determinism does not establish correctness. Static overflow is not a confirmed runtime defect; `UNKNOWN` is not a pass. This is an experimental reference for explicit JSON inputs, not a Unity importer or UI test runner.

![Original synthetic scenes: inside, overflow, rotation/mirror, clipping, runtime uncertainty, hidden and unsupported Canvas](examples/overview.png)

Thin lines show original rectangles; thick lines show ancestor-clipped rectangles; cyan frames show viewports.

[Release and demo downloads](https://github.com/icekree/unity-ugui-layout-probe/releases) · [Linux CI](https://github.com/icekree/unity-ugui-layout-probe/actions) · [中文说明](README.zh-CN.md) · [Input and report contract](docs/format.md) · [Bounded engineering case](docs/case-study.md) · [Attribution](THIRD_PARTY.md) · [Release fixes](CHANGELOG.md)

## Visual references

- [Editable overflow and clipping diagram (SVG)](examples/recttransform-overflow.svg) shows the same child rectangle before and after clipping to a parent that matches the viewport.
- [Seven-scene overview (PNG)](examples/overview.png) and [individual demo images and results (ZIP)](https://github.com/icekree/unity-ugui-layout-probe/releases/download/v0.1.1/synthetic-demo.zip) come from the [synthetic JSON fixtures](examples/layouts.json). Run `demo.py` as shown below to regenerate them.
- [Social preview (PNG)](docs/social-preview.png) has a [rendering script](tools/render_social_preview.py). Run `uv run --python 3.12 --with-requirements requirements.txt python tools/render_social_preview.py` to regenerate it.

The original visuals and fixtures are available under the [MIT license](LICENSE).

## Run and inspect

[Calculate Unity RectTransform overflow with Python](docs/recttransform-overflow-python.md) walks through a complete input, the 15-pixel overflow / 0.75 outside-area calculation, clipping and UNKNOWN. For reuse without Pillow, run `uv run --python 3.12 python -m examples.reuse_geometry` from this directory; helper signatures remain experimental.

Use Python 3.12 and [uv](https://docs.astral.sh/uv/). The geometry module uses only the Python standard library; the demo pins `Pillow==12.3.0` and uses its bundled default font.

```sh
uv run --with-requirements requirements.txt python demo.py --input examples/layouts.json --output artifacts/demo
uv run --with-requirements requirements.txt python -m unittest discover -s tests -v
```

Default output is `artifacts/demo/<report_id>/`; the command prints this actual report directory. Each case has a numbered image; `overview.png` combines them and `summary.json` records hashes, environment, parameters, counts and per-node results. Different reports have separate directories, while the same analysis can be repeated in place. Existing symlink or hard-link output files are rejected before writing. You can also install `requirements.txt` in a Python 3.12 environment and run `python demo.py`.

The default fixture has nine nodes: eight computed and one `UNKNOWN`. The overflow example is a 20-pixel-wide box spanning x=95..115 in a 100-pixel-wide viewport: right overflow is 15 pixels and outside area ratio is 0.75. These [hand-derived expectations](examples/expected.json) are checked separately from report generation.

## What the reference covers

`geometry.py` contains CanvasScaler constant-pixel-size and scale-with-screen-size formulas, anchors, pivots, hierarchical TRS transforms, quaternion rotation, mirrored winding, convex ancestor clipping and screen overflow distances/area ratios. The demo supports only an explicitly declared Screen Space Overlay Canvas. Clipping means supplied rectangular ancestor geometry; it does not emulate arbitrary stencil masks, sprite opacity or Unity component behavior.

The input must supply runtime uncertainty and visibility state. No code discovers animations, scripts, layout groups, nested Canvas behavior, DPI or camera projection. A/B/C are static triage labels for computed overflow:

| Label | Meaning |
| --- | --- |
| A | Supplied state is visible, with no declared runtime uncertainty |
| B | Supplied state includes runtime uncertainty |
| C | Supplied state is hidden, disabled, near-transparent or expected |
| UNKNOWN | Geometry cannot be resolved; the report includes a reason |

C takes priority over B. Hidden nodes can still have valid geometry. Fully clipped valid nodes are counted as computed with `fully_clipped: true`; invalid or degenerate geometry is `UNKNOWN`. Nodes without overflow have no A/B/C label. Only successfully calculated geometry contributes to the computed count.

## Verification and reuse

The Linux CI uses Python 3.12, runs analytical and invalid-input tests, and generates the demo. Tests cover rotation, mirroring, clipping, tolerance, visibility/uncertainty, parent failures and repeatability. In the same environment, two runs must produce identical JSON/PNG bytes and leave the input bytes unchanged. Cross-version or cross-platform byte identity is not promised.

Standard matrix, polygon-clipping and Unity layout formulas are not new algorithms. This project's contribution is the small implementation, explicit failure contract, original fixtures, verification and bounded case documentation. See [source and specification attribution](THIRD_PARTY.md). Code and original fixtures are MIT licensed; Pillow retains its own license.

This is a finite portfolio artifact, not a maintained general parsing platform. [Issues](https://github.com/icekree/unity-ugui-layout-probe/issues) are open for small synthetic reproductions, analytical counterexamples, concrete reuse and citations. Do not upload game archives, credentials or private captures. No response or continued-development schedule is promised.

## Credit and citation

If you borrow code, retain the MIT copyright and license notice. Acknowledgment is appreciated, not an additional license condition. GitHub's **Cite this repository** entry uses [CITATION.cff](CITATION.cff) for the v0.2.0 software release; cite your actual tag or commit if using another revision.

Use the [feedback form](https://github.com/icekree/unity-ugui-layout-probe/issues/new?template=feedback.yml) to share a minimal original counterexample, a concrete borrowed function or a public citation. [Prepared English/Chinese sharing copy and portfolio text](docs/share.md) are available for accurate presentation.

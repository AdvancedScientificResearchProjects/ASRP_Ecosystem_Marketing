# Gate 0 visual review — current baseline

**Status:** `GATE_0_BASELINE_RECORDED / IMPLEMENTATION_NOT_ACCEPTED`

This is an evidence record for the initial audit. It is not a claim that all
visuals are acceptable.

## Confirmed structural results

- 83 SVG assets inventoried.
- 83 PNG assets present after rendering missing twins with `rsvg-convert`.
- 0 invalid SVG XML files.
- 0 missing EN/RU language twins in the inventoried bilingual asset families.
- 39 SVG files contain no SVG animation tag; this is not automatically a defect
  for static diagrams, but it must be classified per asset rather than ignored.
- Python regression suite: 5/5 passed after making the diagram test ignore PNG
  files when reading SVG metadata.

## Human/raster observations

### `docs/assets/diagrams/06-funding-stack.en.svg`

Initial rendered PNG showed the last `Ads & Affiliate` card cropped at the
bottom of the 900px canvas. The generator used seven 100px cards starting at
y=140 with 12px gaps, ending at y=912. The canvas was increased to 960px and
the EN/RU PNG twins were regenerated. The current raster is no longer cropped.

### `docs/assets/infographics/money-engine-full.en.svg`

The current artifact remains **REJECTED as the target money-engine product**:

- flat four-column card layout rather than a spatial/interactive map;
- no WebGL/HTML interaction layer;
- no camera, orbit, pan, zoom or node inspector;
- no true 3D depth model;
- no eight visible self-contained loops;
- arrows cross the card grid and are not a readable financial-flow language;
- source code disables arrow labels with `label = None`;
- animation is mostly opacity/starfield motion, not particles travelling along
  money/data edges;
- the full renderer does not generate the JSON graph it claims to depict;
- the existing `money_engine.json` is from the older renderer and is not a
  complete evidence-linked graph for this full artifact.

## Release decision

`06-funding-stack` geometry defect: **fixed in baseline**.

`money-engine-full`: **not accepted**. It must be replaced or substantially
re-architected according to the master task: evidence graph → financial graph
→ interactive 3D scene → SVG/PNG fallback → browser and raster QA.

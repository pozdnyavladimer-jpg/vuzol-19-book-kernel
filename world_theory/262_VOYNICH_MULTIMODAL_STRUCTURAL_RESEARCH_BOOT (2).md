# 262 — VOYNICH MULTIMODAL STRUCTURAL RESEARCH BOOT
**Version:** 0.1  
**Status:** Research protocol / experimental specification  
**Purpose:** Extend existing Voynich research methods with multimodal, position-aware, boundary-aware analysis and strict out-of-sample validation.

---

## 0. Research position

The Voynich Manuscript (Beinecke MS 408) remains undeciphered. This project does not assume that it is ordinary natural language, a cipher, executable code, or a procedural notation.

The system must distinguish:

1. **Observed data** — what is directly visible or present in a verified transcription.
2. **Computed features** — statistics and measurements derived reproducibly from the data.
3. **Hypotheses** — candidate explanations that may be tested.
4. **Interpretations** — semantic claims, which require independent evidence.

No glyph is assigned a semantic meaning merely because its distribution resembles a programming operator or a familiar word.

**Core rule:** Not every pattern is a meaning, and not every candidate transition deserves acceptance.

## 1. Research questions

### RQ1 — Segmentation
Do the results change materially when the assumed units are varied?

Test alternative representations:
- glyph-level segmentation;
- compound-glyph segmentation;
- EVA token segmentation;
- space-delimited token segmentation;
- image-derived segmentation based on measured gaps and glyph geometry.

Do not treat any one representation as ground truth without documenting its assumptions.

### RQ2 — Boundary structure
Do token-final and token-initial glyph groups show dependencies beyond what is expected from their individual frequencies?

Measure:
- final-to-initial pair frequencies;
- conditional distributions across boundaries;
- boundary-conditioned entropy;
- robustness under shuffled-token and shuffled-line controls.

### RQ3 — Spatial structure
Does a glyph, token, or pattern vary with its physical position?

Measure:
- normalized x/y coordinates;
- line and paragraph position;
- distance to margins and illustrations;
- local spacing before and after;
- orientation and region membership where measurable.

### RQ4 — Register and section differences
Do botanical, astronomical/cosmological, pharmaceutical, recipe, and label-like regions exhibit reproducibly different structural profiles?

Compare like with like. Record uncertain page classifications rather than forcing a page into one category.

### RQ5 — Text-image relationships
Are text regions statistically associated with visual structures, labels, diagrams, or repeated illustration components?

Association is not translation. A correlation between a label and an illustration does not establish what the label means.

### RQ6 — Predictive validity
Can a model trained on one subset predict structural properties of held-out folios, quires, or regions better than simple baselines?

A hypothesis that only explains its training pages is not validated.

## 2. Input and provenance requirements

Every input must carry provenance.

Minimum input package:
- high-resolution page images from a documented source;
- folio identifier and image/page identifier;
- verified transcription, with transcription convention and version;
- page/region classification and confidence;
- coordinates for glyphs, lines, text blocks, labels, and illustrations where available;
- manuscript/codicological metadata where supported;
- notes on damaged, obscured, cropped, or ambiguous regions.

Do not silently merge different transcription conventions. Preserve the original transcription and record every normalization as a separate derived layer.

### Data quality states
- `VERIFIED`: source and transformation are documented.
- `PARTIAL`: usable, but some regions or metadata are missing.
- `AMBIGUOUS`: multiple readings or segmentations remain plausible.
- `UNVERIFIED`: exploratory material; excluded from decisive claims.

## 3. Proposed architecture

```text
SOURCE IMAGES + TRANSCRIPTIONS + METADATA
                  |
                  v
           INGEST / PROVENANCE
                  |
          +-------+--------+
          |                |
          v                v
     IMAGE LAYER       TEXT LAYER
  glyph geometry      EVA / alternatives
  coordinates         token candidates
  spacing             line structure
  visual regions      glyph sequences
          |                |
          +-------+--------+
                  |
                  v
          MULTIPLE SEGMENTATIONS
                  |
          +-------+--------+
          |                |
          v                v
     BOUNDARY GRAPH    SPATIAL GRAPH
  final -> initial    glyph/token -> position
  neighbor relations  region/line/diagram
          |                |
          +-------+--------+
                  |
                  v
       REGISTER / SECTION COMPARISON
                  |
                  v
       SRI + FLOWER HYPOTHESIS SEARCH
          +3 explore / -3 audit
                  |
                  v
          SHADOW / RESIDUAL CHECK
                  |
                  v
            BINDU VERDICT
                  |
                  v
       MEMORYATOM / PATTERNATOM STORE
```

## 4. VTL-compatible data model

The relational graph and the six-dimensional GSL profile must remain separate.

### 4.1 Core entities
- `Folio`
- `ImageRegion`
- `GlyphInstance`
- `GlyphGroup`
- `Line`
- `TokenCandidate`
- `Boundary`
- `Illustration`
- `LabelCandidate`
- `Section`
- `Transcription`
- `Hypothesis`
- `Prediction`
- `Measurement`

### 4.2 Core relations
- `CONTAINS`
- `NEXT_TO`
- `PRECEDES`
- `FOLLOWS`
- `LOCATED_IN`
- `ALIGNS_WITH`
- `ASSOCIATED_WITH`
- `TRANSCRIBED_AS`
- `ALTERNATIVE_TO`
- `PREDICTS`
- `CONTRADICTS`

Relations must be evidence-backed. `ASSOCIATED_WITH` must not be silently upgraded to `MEANS`.

### 4.3 Example record

```yaml
record_type: GlyphGroupObservation
id: observation_example_001
folio: "f88r"
region_id: "region_example_04"
source_image: "documented_image_identifier"
transcription:
  convention: "EVA"
  value: "qokedy"
  source_version: "record exact version"
segmentation:
  candidate_id: "segmentation_A"
  units: ["q", "o", "k", "e", "d", "y"]
coordinates:
  x_norm: null
  y_norm: null
  line_index: null
  region_type: "label_candidate"
evidence_status: "PARTIAL"
claims:
  semantic_interpretation: null
```

This is a schema example, not a measurement from the manuscript.

## 5. Analysis modules

### M1 — Segmentation Ensemble
Run all documented segmentation candidates against the same source material.

Output:
- segmentation coverage;
- number of units;
- disagreement map;
- downstream feature sensitivity.

A result is fragile if it appears only under one arbitrary segmentation.

### M2 — BoundaryGraph
Build directed edges from candidate final units to candidate initial units.

Metrics:
- pair counts;
- conditional probability;
- conditional entropy;
- mutual information, where sample size supports it;
- confidence intervals or resampling stability;
- comparison with shuffled controls.

Avoid interpreting a high-frequency pair as a grammatical operator without additional evidence.

### M3 — SpatialGraph
Connect text units to measured page positions and regions.

Metrics:
- x/y distribution;
- line-initial and line-final tendencies;
- distance to illustration boundaries;
- spacing distributions;
- circular/angular position for diagram-associated text, where coordinates justify it.

### M4 — RegisterComparator
Compare regions such as:
- botanical prose;
- astronomical/cosmological diagrams;
- pharmaceutical material;
- recipes;
- short labels.

Use page-level and quire-level grouping to avoid treating many observations from one page as independent evidence.

### M5 — TextImageAssociation
Test whether text features associate with:
- repeated visual components;
- diagram sectors;
- plant illustration regions;
- containers or other depicted objects;
- label placement.

Use negative controls, such as spatially shuffled labels or mismatched regions.

### M6 — Predictive Evaluation
Split by folio or quire, not randomly by individual tokens alone.

Required comparisons:
- frequency baseline;
- n-gram or Markov baseline;
- position-aware baseline;
- segmentation-aware model;
- multimodal model.

Report performance on held-out data. Do not tune on the test set.

## 6. Controls and falsification

Every major claim must specify what could prove it wrong.

Required controls:
1. Shuffle token order within lines.
2. Shuffle lines within comparable regions.
3. Preserve token frequencies but randomize adjacency.
4. Compare alternative segmentation schemes.
5. Compare page labels against shuffled visual regions.
6. Test whether section differences persist after controlling for scribal hand, page, and sample size where metadata allows.
7. Repeat analysis on held-out folios.
8. Run sensitivity analysis over feature definitions and thresholds.

If a result disappears under small reasonable changes, mark it `FRAGILE`.

## 7. SRI / Flower protocol

For each research question:

### +3 — Candidate generation
Generate several competing explanations, for example:
- natural-language-like structure;
- cipher or transformed language;
- constrained notation or procedural register;
- mixed-register manuscript;
- artificial or generated text;
- artifact of transcription, segmentation, or page layout.

These are competing hypotheses, not presumed categories.

### -3 — Audit
For every candidate:
- list supporting observations;
- list contradictory observations;
- identify hidden assumptions;
- test alternative segmentations;
- compare with null models;
- predict held-out data;
- record what would falsify the candidate.

Do not let the model invent missing evidence to complete a pattern.

## 8. Shadow and Bindu verdicts

### Shadow record
Store:
- predicted feature;
- observed feature;
- residual/difference;
- uncertainty;
- data-quality state;
- alternative explanations;
- reproducibility status.

### Bindu verdict definitions
- `ALLOW`: the structural claim passes predeclared tests and independent validation.
- `HOLD`: evidence is insufficient or ambiguous.
- `REPAIR`: the analysis pipeline or source data requires correction.
- `BLOCK`: the claim fails a decisive control or contradicts reliable evidence.
- `UNKNOWN`: the question cannot currently be evaluated.

A verdict applies to a specific claim and dataset version, not to the manuscript as a whole.

## 9. GSL Text Encoder integration

The existing GSL Text Encoder v3 is a heuristic feature encoder, not a trained semantic decoder.

Use it only as an optional feature projection:
- input: measured structural features;
- output: six-dimensional state profile;
- retain raw features and relational graph alongside it;
- label all current mappings `HEURISTIC_UNCALIBRATED` until calibrated.

Do not interpret the six values as meanings of Voynich words. Do not train or tune the encoder on invented example strings and then report the output as a manuscript finding.

## 10. Memory model

### MemoryAtom
Store a reproducible observation:
- source;
- dataset version;
- method;
- measured result;
- uncertainty;
- code/version hash where available.

### ShadowAtom
Store unresolved contradictions, missing metadata, unstable segmentation, and failed predictions.

### PatternAtom — proposed
Store a recurring structural pattern only when:
- it appears across independent samples;
- it survives reasonable controls;
- its definition is explicit;
- its scope and exceptions are recorded;
- it has not been confused with semantic interpretation.

PatternAtom must link to its supporting MemoryAtoms and relevant ShadowAtoms.

## 11. Minimum viable experiment

Do not begin with the entire manuscript.

1. Select a small, documented set of pages containing both labels and continuous text.
2. Obtain page images and a consistent transcription.
3. Annotate a limited number of text regions with coordinates.
4. Run at least two alternative segmentation schemes.
5. Build boundary and spatial feature tables.
6. Compare labels with main text on the same pages.
7. Run shuffled controls.
8. Hold out complete pages for prediction.
9. Publish raw counts, assumptions, code, and failures alongside positive results.

### Minimum success criteria
- reproducible input and preprocessing;
- stable results across more than one reasonable segmentation;
- improvement over simple baselines on held-out pages;
- no dependence on one page or one arbitrary threshold;
- explicit uncertainty and counterexamples.

If these criteria are not met, the correct result is `HOLD`, not a forced interpretation.

## 12. Research output format

Each experiment should produce:

```yaml
experiment_id: "VMS_EXP_001"
question: ""
dataset_version: ""
source_provenance: []
segmentation_variants: []
features: []
controls: []
train_split: []
held_out_split: []
results: {}
counterexamples: []
limitations: []
shadow_atoms: []
bindu_verdict: "HOLD"
```

## 13. Non-goals and safety against overclaiming

This boot specification does not:
- translate the Voynich Manuscript;
- assign meanings to individual glyphs;
- establish that the manuscript is executable code;
- assume that diagrams reveal the meaning of nearby text;
- treat modern programming concepts as historical evidence;
- treat statistical regularity as proof of language;
- claim that a prototype has analyzed the full manuscript.

The objective is narrower and testable:

**Determine which structural properties of the manuscript are real, reproducible, position-sensitive, and predictive — before attempting semantic interpretation.**

---

## 14. First implementation sequence

1. Freeze and document source corpus and transcription version.
2. Create a page/region manifest.
3. Add multiple segmentation outputs without overwriting original EVA.
4. Implement `BoundaryGraph`.
5. Implement `SpatialGraph`.
6. Add shuffled controls and folio-level train/test split.
7. Connect feature outputs to GSL v3 as an optional projection.
8. Store observations, contradictions, and reusable patterns separately.
9. Run the first held-out experiment.
10. Review results before expanding to the full manuscript.

**BOOT principle:** Sri proposes; Flower explores and audits; Shadow records uncertainty; Bindu judges the evidence; Gate prevents unsupported claims from becoming canon.


## 15. M7 — Paired Structure Analysis (Structural Rhyme)

### Purpose
Detect whether two separate text or page structures exhibit a reproducible correspondence in their *relations and organization*, even when their glyphs or tokens differ.

This module borrows the analytical idea of pairing from parallelism, couplets, and structural analogy. It does **not** assume that the Voynich Manuscript is poetry, that paired passages are verses, or that any pair has a semantic equivalence.

### 15.1 Pair types
Evaluate distinct pair candidates separately:

1. `ADJACENT_LINE_PAIR` — neighboring lines on the same page.
2. `DISTANT_LINE_PAIR` — non-adjacent lines within a page or region.
3. `LABEL_TEXT_PAIR` — a short label and a nearby text passage.
4. `DIAGRAM_TEXT_PAIR` — a text region and a spatially related diagram region.
5. `CROSS_FOLIO_PAIR` — comparable regions on different folios.
6. `REPEATED_LAYOUT_PAIR` — regions occupying comparable positions in repeated page layouts.

Do not assume that visual proximity means semantic pairing. Store proximity as an observed relation only.

### 15.2 Pair representation
Represent each candidate as a graph or ordered feature structure:

```yaml
pair_id: "PAIR_EXAMPLE_001"
pair_type: "ADJACENT_LINE_PAIR"
member_a:
  source_id: "folio_region_line_identifier_A"
  sequence_features: []
  boundary_features: []
  spatial_features: []
member_b:
  source_id: "folio_region_line_identifier_B"
  sequence_features: []
  boundary_features: []
  spatial_features: []
comparison:
  shared_relations: []
  differing_relations: []
  order_correspondence: null
  positional_correspondence: null
  uncertainty: null
evidence_status: "PARTIAL"
semantic_equivalence: "NOT_ESTABLISHED"
```

This is a schema example, not a claim about an actual manuscript pair.

### 15.3 Comparison dimensions
For each pair, compare:

- sequence length and segmentation alternatives;
- repeated glyph groups and their relative positions;
- initial, medial, and final unit distributions;
- boundary transition patterns;
- local repetition and spacing;
- line position and page coordinates;
- relation order, including whether one structure mirrors or reverses the other;
- section, hand, folio, and layout metadata where available.

Use normalized and raw measurements side by side. A similarity score must not conceal which features produced it.

### 15.4 Structural rhyme
Define *structural rhyme* operationally as a similarity in a predeclared set of relations or positional patterns between two structures.

Possible forms:
- `IDENTICAL_ORDER` — corresponding relations appear in the same order.
- `MIRRORED_ORDER` — relations appear in reverse or reflected order.
- `PARTIAL_PARALLELISM` — only a subset of relations corresponds.
- `COMPLEMENTARY_STRUCTURE` — different features occupy comparable functional positions; this label requires a clearly defined test and must not imply meaning.
- `NO_SUPPORTED_PAIRING` — no stable correspondence is found.

A structural-rhyme claim must specify its feature set, comparison rule, threshold, and uncertainty before examining the held-out sample.

### 15.5 Null models and anti-overfitting
Compare candidate pairs against:
1. randomly paired lines from the same section;
2. length-matched but unrelated lines;
3. shuffled token order;
4. shuffled spatial coordinates;
5. pairs from different registers;
6. repeated sampling with page/quire-level separation.

Correct for multiple comparisons when searching many possible pairs. Prefer preregistered pair candidates or report the full search procedure.

### 15.6 Validation
A pair pattern is considered robust only if:
- it survives more than one reasonable segmentation;
- it is not explained by length or common-glyph frequency alone;
- it exceeds appropriate shuffled and matched controls;
- it recurs in independent pages or regions;
- its comparison rule predicts features of held-out pairs.

If it only appears after searching many combinations or tuning thresholds, label it `EXPLORATORY` or `FRAGILE`.

### 15.7 Output and memory
Each result should produce:
- `PairObservation` — the two source structures and measured features;
- `PairComparison` — shared, differing, mirrored, and missing relations;
- `ShadowAtom` — uncertainty, failed controls, or alternative pairings;
- `PatternAtom` — only for replicated structural correspondences.

Never store a structural pair as a translation or semantic equivalence unless independent evidence establishes that interpretation.

### 15.8 Relationship to existing modules
- `BoundaryGraph` compares local transitions across adjacent units.
- `SpatialGraph` records where units and regions occur.
- `RegisterComparator` compares classes of regions.
- `M7 Paired Structure Analysis` compares two larger structures and tests whether their internal relations correspond.

M7 therefore operates above individual glyph and boundary levels. It is a relational-comparison layer, not a replacement for the existing modules.

### 15.9 First paired-structure experiment
1. Select pages with multiple clearly separated text lines and identifiable regions.
2. Define candidate pairs before computing similarity.
3. Generate at least two segmentation variants.
4. Compare ordered sequence, boundary, and spatial features independently.
5. Run length-matched and shuffled-pair controls.
6. Repeat on held-out folios.
7. Report negative as well as positive results.

**M7 verdict rule:** Similarity is evidence of structural correspondence only to the extent that it survives controls. It is not evidence of rhyme, poetry, shared meaning, or translation by itself.

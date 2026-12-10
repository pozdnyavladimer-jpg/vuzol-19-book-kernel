# 261 — VOYNICH MULTIMODAL SRI DECODER BOOT
## Structural Grammar, Visual Context, and GSL State Encoding
**Version:** 0.1  
**Status:** RESEARCH BOOT / HOLD  
**Parent architecture:** VTL 260 · SRI 256–257 · Structural Vision 258 · Cross-Domain State Encoding 259 · GSL Text Encoder

---

## 0. Purpose

This document defines a reproducible research boot for studying the Voynich Manuscript as a multimodal structured artifact.

The target is not to invent a translation. The target is to test whether text blocks, visual objects, page layout, and recurring EVA forms exhibit stable relationships that generalize to pages not used during model construction.

The working pipeline is:

`IMAGE → LAYOUT → EVA TEXT → MORPHOLOGICAL SLOTS → RELATION GRAPH → GSL STATE PROFILE → SHADOW → BINDU → GATE`

The decoder must preserve the distinction between:

1. **Lexical semantics** — what a word names or means.
2. **Structural grammar** — how forms are arranged and constrained.
3. **Visual/contextual role** — how a text block relates spatially to an illustrated object or page region.
4. **State encoding** — a heuristic projection of observed features into a normalized 6D profile.

A structural pattern is not a translation. A 6D profile is not semantic understanding. A visual association is not proof that a label names the nearby object.

---

## 1. Core research question

Do text blocks in the Voynich Manuscript exhibit repeatable structural differences according to their page function and visual context?

Sub-questions:

- Do isolated labels differ from paragraph text in prefix, root, suffix, token length, entropy, or positional distribution?
- Within pharmaceutical pages, do labels near vessels differ from labels near roots, leaves, or other plant parts?
- Do these differences recur across pages and sections?
- Can a model trained on some pages predict structural properties on held-out pages?
- Does adding visual/layout information improve held-out prediction over text-only baselines?
- Can the observed structures be represented as a VTL relation graph without assigning unsupported lexical meanings?

---

## 2. Evidence levels and epistemic rules

Every claim and result must carry one of these statuses:

- `OBSERVED`: directly present in the supplied transcription, image, coordinates, or measured output.
- `REPRODUCED`: independently reproduced from identified source data and code.
- `HYPOTHESIS`: an interpretation to be tested.
- `UNKNOWN`: evidence is insufficient or conflicting.
- `HOLD`: do not promote the claim to an accepted rule.

Important distinction:

The numerical results quoted in the preceding discussion (for example, 43 labels, 552 paragraphs, prefix/suffix percentages, entropy values, and the 6.7× ratio) are **reported experiment outputs**, not independently verified facts in this boot. They must be reproduced from the exact EVA corpus, segmentation rules, page annotations, and executable code before being treated as established results.

Do not call a pattern “statistically confirmed” solely because groups have different percentages. Require uncertainty estimates, appropriate baselines, and held-out validation.

---

## 3. Inputs and data provenance

Required inputs:

1. High-resolution page images or stable image references.
2. EVA transcription with source/version and folio identifiers.
3. Word-level or glyph-level coordinates, where available.
4. Paragraph, label, and illustration-region annotations.
5. Object annotations with explicit confidence and provenance.
6. Reproducible parsing and feature-extraction code.

Each record must preserve:

- manuscript folio;
- side/region identifier;
- transcription source and version;
- EVA token exactly as supplied;
- normalized token, if normalization is applied;
- glyph segmentation hypothesis;
- bounding box / coordinates;
- line and paragraph identifiers;
- page region;
- label-vs-paragraph classification;
- object association and confidence;
- annotator/source and annotation notes.

Never silently normalize or rewrite the original EVA string. Store raw and normalized forms separately.

### 3.1 Page groups

Initial exploratory groups proposed in the conversation:

- `f1r`: text-only/control page.
- `f2r`: botanical page.
- `f75r`: biological/balneological page.
- `f88r`, `f99r`: pharmaceutical illustrations and labels.
- Follow-up pharmaceutical range: `f88r–f102v`, subject to exact folio coverage and image/transcription availability.

These are candidate sample groups, not a balanced or representative corpus. Page classification and exact label inventories must be verified against the selected source.

---

## 4. Multimodal observation model

Separate the page into three channels.

### 4.1 IMAGE SCAN

Extract only visible, annotatable features:

- object/region bounding boxes;
- object category, if annotators can identify it;
- shape and contour descriptors;
- color and texture descriptors;
- spatial relations between illustrated regions;
- confidence and ambiguity.

Do not infer hidden biological identity, medicinal function, or symbolic meaning from appearance alone.

### 4.2 TEXT SCAN

Extract:

- raw EVA tokens;
- glyph n-grams;
- candidate compound glyphs;
- token length;
- candidate prefix / root / suffix segmentations;
- line position: `LINE_START`, `LINE_MID`, `PRE_END`, `LINE_END`;
- paragraph position;
- neighboring-token context;
- frequency and conditional transition statistics.

EVA segmentation is a model choice. Test alternative segmentations, especially where glyph sequences may be treated as compounds.

### 4.3 LAYOUT SCAN

Extract:

- distance from each token/label to the nearest illustrated object;
- overlap or alignment with object bounding boxes;
- relative position (above, below, left, right, inside, adjacent);
- relation to paragraph boundaries and line baselines;
- whether the token is isolated, in a label cluster, or part of a continuous paragraph.

Do not define a label only by proximity. Store the rule used to classify it and test alternative distance thresholds.

---

## 5. Morphological slot hypotheses

Initial exploratory slot vocabulary:

- Prefix candidates: `ot-`, `ok-`, `qo-`, `qok-`, `ch-`, `sh-`.
- Ending candidates: `-ol`, `-or`, `-ar`, `-al`, `-aiin`, `-edy`, `-ey`, `-y`.
- Root: residual internal sequence under a specified segmentation hypothesis.

These are descriptive EVA pattern families, not established morphemes.

For each token, preserve multiple candidate parses when ambiguity exists:

`RAW_TOKEN → PARSE_HYPOTHESIS_1 / PARSE_HYPOTHESIS_2 / ...`

Do not force every token into a prefix-root-suffix structure. Include `UNPARSED` and `AMBIGUOUS` states.

Example schema:

```yaml
folio: f99r
token_id: f99r_line03_token04
raw_eva: "ot..."
segmentation:
  method: candidate_parser_v1
  prefix: "ot"
  root: "..."
  suffix: "..."
  confidence: 0.42
  alternatives: []
layout:
  block_type: LABEL
  nearest_object_id: vessel_02
  distance_px: null
  relation: adjacent
  annotation_confidence: 0.75
epistemic_status: HYPOTHESIS
```

The example is a schema illustration, not a real transcription.

---

## 6. Pharmaceutical internal comparison

Primary question:

Do labels associated with vessels differ structurally from labels associated with plant parts?

Candidate classes:

- `VESSEL_LABEL`
- `PLANT_PART_LABEL`
- `OTHER_OBJECT_LABEL`
- `PARAGRAPH`
- `UNCERTAIN_LABEL`

For each class, compare:

1. Prefix distribution.
2. Suffix distribution.
3. Root character and n-gram distribution.
4. Token length.
5. Root recurrence across folios.
6. Spatial attachment strength.
7. Local neighboring text context.
8. Conditional entropy and transition probabilities.

### 6.1 Root differentiation test

Test whether root features predict object class after controlling for:

- prefix and suffix;
- folio;
- Currier language (A/B);
- scribal hand, where known;
- line position;
- token length;
- transcription/segmentation convention.

The key test is generalization to unseen pages, not fit to the same pages used to discover the pattern.

### 6.2 Cross-page validation

Suggested order:

- Train on f99r, test on f100r.
- Train on f99r + f100r, test on f102v2.
- Rotate held-out folios where sample size permits.
- Keep all labels from one illustrated object together in the same fold to prevent leakage.

The sample is small. Report confidence intervals and exact denominators. Do not overinterpret a high score from a handful of labels.

---

## 7. Statistical controls

Required baselines:

1. Shuffled labels within the same page.
2. Shuffled labels across pages, preserving class counts.
3. Text-only model.
4. Layout-only model.
5. Prefix/suffix-only model.
6. Root-only model.
7. Combined text + layout + image-feature model.
8. Simple majority-class baseline.

Use page-level or object-level resampling where appropriate. Avoid treating every token as independent when multiple tokens come from the same paragraph, object, or page.

Report:

- sample counts;
- missing annotations;
- class balance;
- train/test split by folio;
- exact segmentation method;
- model and hyperparameters;
- held-out accuracy and macro-F1;
- confusion matrix;
- calibration / uncertainty;
- permutation-test result;
- effect size and confidence interval.

For entropy, calculate on held-out data and compare against baselines with identical sample structure. A reduction in entropy caused by sparse bins is not evidence of grammar.

---

## 8. GSL Text Encoder v3 — EVA feature adapter

### 8.1 Purpose

Add an EVA-specific adapter that maps observable structural features—not guessed word meanings—into a six-dimensional normalized state profile.

The existing `gsl_text_encoder_demo.ipynb` prototype uses hand-authored English/Python markers in `encode_text_to_state_v2`. It is a heuristic demonstrator, not a trained semantic model. The EVA adapter must therefore use explicitly documented feature rules and must not inherit English keyword assumptions.

### 8.2 Input features

Candidate features:

- prefix-family proportions;
- suffix-family proportions;
- root repetition / diversity;
- token-length distribution;
- line-position distribution;
- transition entropy;
- label-vs-paragraph status;
- layout attachment strength;
- visual-region category, if independently annotated;
- uncertainty and missingness.

### 8.3 Six-dimensional profile

Retain the existing GSL dimensions:

- `red_mass`: anomaly, pressure, instability indicators.
- `orange_flow`: transition/movement indicators.
- `yellow_struct`: repeated organization and structural regularity.
- `green_balance`: consistency/coherence across contexts.
- `blue_law`: constraint and rule-like regularity.
- `violet_future`: predictive transition potential / unresolved future structure.

These are engineering feature channels, not physical quantities, emotions, or proven universal semantic dimensions.

### 8.4 Critical safeguards

- Do not assign a dimension based on a desired interpretation.
- Define every feature-to-dimension mapping before evaluating the target pages.
- Normalize using training data only; do not leak test-page statistics.
- Keep raw feature vector alongside the 6D vector.
- Include `confidence`, `coverage`, and `unknown_mass`.
- Compare with random and shuffled baselines.
- Run sensitivity analysis under alternative feature mappings.

The output is a structural profile, not a translation and not a semantic verdict.

### 8.5 Suggested output

```yaml
folio: f99r
block_id: f99r_label_cluster_02
source_modality: EVA_TEXT_PLUS_LAYOUT
feature_profile:
  prefix_distribution: {}
  suffix_distribution: {}
  root_features: {}
  positional_features: {}
  layout_features: {}
gsl_state:
  red_mass: null
  orange_flow: null
  yellow_struct: null
  green_balance: null
  blue_law: null
  violet_future: null
  confidence: null
  coverage: null
  unknown_mass: null
model_version: eva_state_v3_candidate
epistemic_status: HYPOTHESIS
```

Null values are intentional placeholders; no scores should be invented.

---

## 9. Relation graph and VTL representation

Keep the visual relation graph separate from the GSL six-dimensional state vector.

Graph nodes may include:

- `PAGE`
- `ILLUSTRATION_REGION`
- `OBJECT_CANDIDATE`
- `TEXT_BLOCK`
- `EVA_TOKEN`
- `MORPHOLOGICAL_SLOT`
- `SPATIAL_RELATION`
- `PREDICTED_FUNCTION`

Edges may include:

- `CONTAINS`
- `NEAR`
- `ALIGNED_WITH`
- `LABELS_CANDIDATE`
- `PRECEDES`
- `FOLLOWS`
- `REPEATS_WITH`
- `PREDICTS`
- `CONTRADICTS`

Every semantic-looking edge must carry evidence, confidence, and provenance. `LABELS_CANDIDATE` must not be silently upgraded to `NAMES`.

Example:

```yaml
source: text_block_07
target: object_candidate_03
relation: LABELS_CANDIDATE
evidence:
  - spatial_adjacency
  - repeated_layout_pattern
confidence: 0.31
status: HYPOTHESIS
```

---

## 10. Sri cascade and decision logic

Proposed research cascade:

1. `RING_14 — OBSERVE`: collect raw image, layout, and EVA evidence.
2. `RING_10A — SEGMENT`: generate alternative glyph/slot parses.
3. `RING_10B — COMPARE`: compare labels, paragraphs, folios, and sections.
4. `RING_8 — RELATE`: construct image-text relation candidates.
5. `RING_6 — ROOT_DIFFERENTIATION`: test internal root features and class prediction.
6. `BINDU — VERDICT`: summarize evidence and unresolved uncertainty.
7. `GATE — PROMOTION`: decide whether a rule can be promoted to a reusable model.

The ring names and counts are architectural organization choices. They are not claims about the manuscript's original structure.

### 10.1 Shadow

Shadow records:

- unseen transitions;
- unstable segmentation;
- low sample size;
- conflicting annotations;
- page-specific effects;
- model drift;
- failure to generalize;
- discrepancies between visual and textual predictions.

### 10.2 OCTAVE_SHIFT

Trigger a candidate context shift only when a model trained in one context repeatedly fails on independent pages in another context.

A high out-of-vocabulary rate alone is insufficient. Compare against:

- sample-size effects;
- transcription differences;
- scribal variation;
- page-specific vocabulary;
- segmentation changes.

OCTAVE_SHIFT means “test a context-specific model,” not “a different language has been proven.”

### 10.3 Bindu verdicts

- `ALLOW`: a narrowly defined structural rule generalizes on held-out data and beats baselines.
- `HOLD`: evidence is insufficient or not independently reproduced.
- `REPAIR`: data, segmentation, or annotation defects need correction.
- `BLOCK`: a proposed claim conflicts with reliable evidence or fails required controls.
- `UNKNOWN`: the relevant evidence is unavailable.

An `ALLOW` applies only to the specific tested structural rule. It does not authorize a translation or semantic interpretation.

---

## 11. Current working hypotheses

These are hypotheses to test, not established facts:

**H1 — Label/paragraph distinction:** isolated labels and paragraph text may have different distributions of EVA forms and positional structures.

**H2 — Contextual label classes:** labels near vessels may differ from labels near plant parts in internal root features, after controlling for prefix/suffix, folio, and layout.

**H3 — Cross-domain structural roles:** some label patterns may recur across visually different sections. This could indicate a shared label convention, but not necessarily a universal “node/reservoir” meaning.

**H4 — Procedural paragraph structure:** paragraph text may contain more varied transition patterns than isolated labels. This must be tested against language and cipher baselines.

**H5 — Multimodal gain:** image/layout features may improve held-out prediction of text-block class beyond text-only features.

---

## 12. What would count as meaningful progress?

Strong evidence:

- a pattern is defined before testing;
- it reproduces from identified source data;
- it survives alternative EVA segmentations;
- it generalizes to unseen folios;
- it beats shuffled and simple baselines;
- it is not explained by page, hand, section, or class imbalance;
- independent annotations agree on visual relationships.

Weak evidence:

- a pattern appears only in one or two folios;
- percentages differ without uncertainty estimates;
- a root is defined after seeing the desired class;
- the same pages are used for discovery and confirmation;
- a 6D profile looks intuitively meaningful but has no predictive validation.

No result from this boot alone establishes a translation, the original language, a cipher key, or an executable command system.

---

## 13. Implementation plan

### Phase A — Data audit
- Identify exact EVA source and version.
- Reconcile label counts and page inventories.
- Verify f88r–f102v page coverage.
- Preserve original images and transcription provenance.

### Phase B — Annotation
- Annotate object regions and text blocks independently.
- Record uncertainty and annotator agreement.
- Separate vessel labels, plant-part labels, other labels, and paragraphs.

### Phase C — Structural parser
- Implement multiple candidate EVA segmentations.
- Extract prefix/root/suffix and positional features.
- Retain ambiguous and unparsed forms.

### Phase D — Root differentiation
- Compare vessel vs plant-part label roots.
- Control for prefix/suffix, folio, hand, Currier language, and token length.
- Validate on held-out folios and object clusters.

### Phase E — GSL EVA v3
- Implement feature-based adapter.
- Keep feature mapping explicit and versioned.
- Test whether 6D profiles add predictive value beyond raw features.

### Phase F — Multimodal validation
- Compare text-only, layout-only, image-only, and combined models.
- Test on unseen folios.
- Use shuffled and permutation baselines.

### Phase G — VTL integration
- Export evidence-backed relation graphs.
- Store predictions and residuals as MemoryAtom / ShadowAtom candidates.
- Promote reusable patterns only after independent validation.

---

## 14. Boot prompt for the next AI / researcher

You are continuing research on the Voynich Manuscript using the VTL / Sri / GSL framework.

Do not invent translations or assign meanings to EVA tokens. Treat all proposed morphemes and functional roles as hypotheses.

Your first task is to audit the exact source data, code, page annotations, and reported sample counts. Reproduce the current statistics before extending them.

Then test whether isolated labels and paragraph text differ structurally, and whether vessel labels can be distinguished from plant-part labels using internal root features on held-out folios.

Keep the visual relation graph separate from the GSL 6D state vector. The GSL EVA adapter must encode measured structural features, not guessed semantics. Compare it against text-only and shuffled baselines.

Use Shadow to preserve uncertainty, Bindu to issue a scoped verdict, and Gate to prevent unsupported claims from becoming canon.

The research objective is reliable structural prediction first, semantic interpretation only when independently anchored.

**Core rule:** Not every pattern that looks meaningful is evidence. Not every label names the nearest object. Not every state profile is meaning.

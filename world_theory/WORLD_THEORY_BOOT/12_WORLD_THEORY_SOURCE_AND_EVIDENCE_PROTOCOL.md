# WORLD THEORY — SOURCE AND EVIDENCE PROTOCOL

## 1. Purpose

This document defines how World Theory records, evaluates, and links evidence.

Its purpose is to make every important claim traceable to its basis and to prevent an analogy, interpretation, or hypothesis from being presented as an established scientific result.

The protocol applies to research notes, diagrams, tables, code documentation, public posts, and book-kernel material. Fictional or worldbuilding passages should be labelled as such when they could otherwise be mistaken for factual claims.

## 2. Core rule

Every significant claim must make clear:

1. What exactly is being claimed?
2. In which domain and scope does it apply?
3. What kind of claim is it?
4. What evidence or reasoning supports it?
5. What are its limitations?
6. What would count as evidence against it?
7. Which project documents and tests depend on it?

A source is not evidence for a claim merely because it uses similar words or images. The source must support the specific statement being made.

## 3. Claim status

Use the following labels consistently:

- **FACT** — supported by reliable evidence within a clearly stated scope. Include a source or reproducible result.
- **MODEL** — a definition, representation, or rule adopted by the World Theory project. It may be useful without being a claim about how nature fundamentally works.
- **HYPOTHESIS** — a proposal that could be tested, but is not yet established.
- **FICTION** — narrative, metaphor, or worldbuilding content that is not being asserted as factual.
- **HOLD** — unresolved, insufficiently specified, or awaiting evidence.

Do not use FACT to mean “widely repeated,” “intuitively convincing,” or “consistent with the project's vocabulary.”

A claim may contain more than one type of statement. Split it into separate claims when necessary rather than assigning one status to a paragraph containing facts, models, and hypotheses.

## 4. Source quality

Evaluate sources in relation to the claim and the field.

### Preferred source types

Where appropriate, prioritize:

1. Original peer-reviewed research for specific experimental findings.
2. Systematic reviews and meta-analyses for summaries of a research area.
3. Established textbooks and authoritative academic references for foundational concepts.
4. Official scientific agencies, standards bodies, and technical documentation for their own data, standards, and systems.
5. Reproducible datasets, code, and methods that allow independent inspection.

Preprints, conference papers, technical reports, and specialist commentary can be useful, but their review status and limitations must be stated.

Popular articles, videos, social posts, and unsourced diagrams can help locate an idea. They should not normally be the sole support for a technical or scientific claim.

A source's reputation does not remove the need to check whether it actually supports the statement.

## 5. Source record template

Create a source record for every source used to support a major claim.

### WT-SOURCE-XXXX — Short source title

- **Full title:**
- **Authors / organization:**
- **Publication or release date:**
- **Source type:** research article / review / textbook / official data / standard / technical documentation / other
- **Journal, publisher, or host:**
- **DOI or stable URL:**
- **Access date:**
- **Relevant page, section, figure, table, or dataset:**
- **Exact claim supported:**
- **What the source demonstrates:**
- **What it does not demonstrate:**
- **Limitations or caveats:**
- **Related claim IDs:**
- **Review status:** UNCHECKED / CHECKED / NEEDS REVIEW

Record enough detail for another reader to find the relevant passage or data. Do not invent page numbers, quotations, publication details, or DOIs.

## 6. Claim-to-evidence record

Each major claim should have a stable identifier.

### WT-CLAIM-XXXX — Short claim title

- **Claim:** One precise sentence.
- **Domain:** physics / chemistry / materials / biology / neuroscience / computing / cosmology / project architecture / other
- **Scope:** Conditions and boundaries where the claim is intended to apply.
- **Status:** FACT / MODEL / HYPOTHESIS / FICTION / HOLD
- **Supporting sources:**
- **Relevant evidence or data:**
- **Reasoning or derivation:**
- **Alternative explanations:**
- **Known limitations:**
- **Potential falsifying observation or test:**
- **Related gaps:**
- **Related implementation or experiment:**
- **Last reviewed:**

A claim without supporting evidence may still be recorded as MODEL, HYPOTHESIS, or HOLD. Do not disguise the absence of evidence by attaching an unrelated citation.

## 7. Evidence types

Distinguish the kind of support being used:

- **OBSERVATION:** a recorded measurement or documented event.
- **EXPERIMENT:** a controlled procedure with stated methods and results.
- **DERIVATION:** a result obtained from stated assumptions and mathematical steps.
- **SIMULATION:** output from a computational model; conclusions are limited by its assumptions and implementation.
- **IMPLEMENTATION TEST:** evidence that software behaves as specified in tested cases.
- **COMPARISON:** an analysis showing similarities or differences between defined systems.
- **ANALOGY:** a conceptual comparison used to aid understanding; not proof of a shared mechanism.
- **INTERPRETATION:** an explanation or reading of evidence that may admit alternatives.

These categories are not interchangeable. For example, a simulation can show what follows from its assumptions; it does not by itself show that nature uses those assumptions.

## 8. Rules for cross-domain connections

When connecting two scientific or technical domains, document the bridge explicitly.

### WT-BRIDGE-XXXX — Short bridge title

- **Source domain:**
- **Target domain:**
- **Concept in source domain:**
- **Concept in target domain:**
- **Proposed mapping:**
- **What is preserved by the mapping:**
- **What is not preserved:**
- **Evidence for the connection:**
- **Status:** FACT / MODEL / HYPOTHESIS / ANALOGY / HOLD
- **Test that could strengthen or reject the connection:**
- **Related claim IDs:**

A shared pattern, shape, equation form, or word does not establish a common cause. State exactly what has been compared and what conclusion is justified.

## 9. Rules for images, diagrams, and visual material

For every scientific or technical image:

- identify the original creator or source where known;
- record whether it is an observation, photograph, diagram, simulation, or illustration;
- preserve scale, units, labels, and relevant context;
- state whether the image has been cropped, recolored, annotated, or otherwise modified;
- do not infer a physical mechanism from visual resemblance alone;
- link the image to the claim it is intended to support.

A conceptual Flower diagram should be labelled as a project model. It must not be presented as a direct photograph or established map of a physical structure unless that is what the source actually provides.

## 10. Equations, metrics, and code

For every equation or metric:

- define each symbol;
- state units and dimensions where applicable;
- list assumptions and boundary conditions;
- identify whether it is established, derived for the project, or proposed;
- provide a worked example or test;
- identify the source or derivation;
- state what the equation does not establish.

For code:

- record repository path and revision or commit where possible;
- identify inputs, outputs, dependencies, and configuration;
- provide reproducible test instructions;
- separate passing implementation tests from validation of the underlying scientific model.

A program can correctly implement an incorrect or unvalidated model. Code execution alone does not establish scientific truth.

## 11. Citation and quotation rules

- Cite the source next to the claim it supports.
- Prefer the original research or authoritative source over a secondary summary when practical.
- Quote only what is necessary and preserve the author's meaning.
- Mark direct quotations clearly.
- Do not present paraphrases as direct quotations.
- Follow the source's licence and applicable quotation limits.
- Record access dates for online material that may change.
- If a source cannot be accessed or checked, mark the record UNCHECKED or HOLD.

Never fabricate a citation to make a section appear complete.

## 12. Contradictory evidence and revision

When sources disagree:

1. Record the competing claims.
2. Check whether they use the same definitions, methods, populations, scales, and conditions.
3. Identify differences in evidence quality and uncertainty.
4. Preserve unresolved disagreement.
5. Update the claim status only when the evidence justifies it.

Do not delete an earlier claim merely because it was contradicted. Preserve a revision note explaining what changed and why.

### Revision record

- **Claim ID:**
- **Previous wording and status:**
- **New wording and status:**
- **Reason for revision:**
- **New or conflicting evidence:**
- **Date:**
- **Reviewer:**

## 13. Minimum publication checklist

Before publishing a major section, verify:

- [ ] Every significant factual claim has an appropriate source or reproducible evidence.
- [ ] Each source supports the exact claim attached to it.
- [ ] FACT, MODEL, HYPOTHESIS, FICTION, and HOLD are distinguished.
- [ ] Scope and limitations are stated.
- [ ] Analogies are not presented as causal explanations.
- [ ] Equations define their variables and assumptions.
- [ ] Simulations are not presented as observations of nature.
- [ ] Code tests are not presented as proof of scientific validity.
- [ ] Conflicting evidence and uncertainty are visible.
- [ ] Links and bibliographic details have been checked.
- [ ] The claim register and research-gap register are updated.

## 14. Relationship to the World Theory process map

The evidence protocol applies to every stage:

`Field → Interaction → Vector → Form → Memory → Transition → New Field State`

For each stage and each connecting arrow, identify:

- the domain-specific entities and variables;
- the mechanism being described;
- the evidence type;
- the claim status;
- the source or test;
- the known limits.

The process map organizes questions. It does not replace the established theories and methods of each scientific domain.

## 15. Governing principle

The purpose of evidence is not to decorate the theory with citations. It is to constrain what the theory is allowed to claim.

When the evidence is incomplete, show the boundary. When a model is useful, identify it as a model. When a hypothesis fails, record the result.

`Not every intent has the right to become action.`

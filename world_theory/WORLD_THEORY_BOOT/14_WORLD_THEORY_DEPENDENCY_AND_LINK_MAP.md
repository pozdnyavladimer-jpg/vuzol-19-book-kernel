# WORLD THEORY — DOCUMENT DEPENDENCY AND LINK MAP

## 1. Purpose

This document defines how the documents in `WORLD_THEORY_BOOT` depend on and refer to one another.

It helps maintain the package as a coherent guide rather than a collection of independent notes. When a core definition changes, this map helps identify which documents may need review.

This is a documentation dependency map. It does not claim that the scientific domains described by the project share one physical mechanism.

## 2. Package structure

The boot package currently contains the following planned sequence:

```text
WORLD_THEORY_BOOT/
├── README.md
├── 00_WORLD_THEORY_MASTER_OVERVIEW.md
├── 01_WORLD_MECHANISM_MAP.md
├── 02_SCIENCE_AND_MODEL_BOUNDARIES.md
├── 03_TOPIC_TO_FILE_NAVIGATION.md
├── 04_READING_PATH.md
├── 05_TOPIC_DOCUMENT_STANDARD.md
├── 06_WORLD_THEORY_INTEGRATION_AUDIT.md
├── 07_WORLD_THEORY_CLAIM_REGISTER.md
├── 08_WORLD_THEORY_GLOSSARY.md
├── 09_WORLD_THEORY_RESEARCH_GAPS.md
├── 10_WORLD_THEORY_END_TO_END_DEMO.md
├── 11_WORLD_THEORY_VISUAL_ARCHITECTURE.md
├── 12_WORLD_THEORY_SOURCE_AND_EVIDENCE_PROTOCOL.md
├── 13_WORLD_THEORY_GLOSSARY_AND_SYMBOL_REGISTRY.md
└── 14_WORLD_THEORY_DEPENDENCY_AND_LINK_MAP.md
```

The list reflects the intended package sequence. Check the actual repository before treating every listed filename as present. If a file has a different canonical name, update this map rather than creating a duplicate.

## 3. Role of each document

| File | Main responsibility | Depends primarily on |
|---|---|---|
| `README.md` | Entry point and quick orientation | Master overview and reading path |
| `00_WORLD_THEORY_MASTER_OVERVIEW.md` | Explains the whole project and its central question | Core definitions and model boundaries |
| `01_WORLD_MECHANISM_MAP.md` | Describes the process sequence and its connections | Master overview and glossary |
| `02_SCIENCE_AND_MODEL_BOUNDARIES.md` | Separates established science from project models and hypotheses | Claim register and evidence protocol |
| `03_TOPIC_TO_FILE_NAVIGATION.md` | Connects topic areas to detailed repository documents | Verified repository paths |
| `04_READING_PATH.md` | Guides readers through the package in a useful order | Master overview and navigation |
| `05_TOPIC_DOCUMENT_STANDARD.md` | Defines the structure for new topic documents | Claim, source, and glossary conventions |
| `06_WORLD_THEORY_INTEGRATION_AUDIT.md` | Checks consistency and integration across the project | Topic documents, claim register, and mechanism map |
| `07_WORLD_THEORY_CLAIM_REGISTER.md` | Records stable claims and their status | Evidence protocol and source records |
| `08_WORLD_THEORY_GLOSSARY.md` | Provides a general reader-facing glossary | Canonical terminology |
| `09_WORLD_THEORY_RESEARCH_GAPS.md` | Records unresolved questions and missing mechanisms | Claim register and mechanism map |
| `10_WORLD_THEORY_END_TO_END_DEMO.md` | Defines a bounded implementation test | Mechanism map, Gate rules, and evidence protocol |
| `11_WORLD_THEORY_VISUAL_ARCHITECTURE.md` | Defines how the whole project is represented visually | Master overview, mechanism map, and status legend |
| `12_WORLD_THEORY_SOURCE_AND_EVIDENCE_PROTOCOL.md` | Defines how claims are supported and reviewed | Claim register and model boundaries |
| `13_WORLD_THEORY_GLOSSARY_AND_SYMBOL_REGISTRY.md` | Canonical terms, symbols, colors, and verdict labels | Existing terminology and implementation conventions |
| `14_WORLD_THEORY_DEPENDENCY_AND_LINK_MAP.md` | Maintains document relationships and update impact | Verified package inventory |

## 4. Dependency layers

Use the following order when building or reviewing the documentation.

### Layer 1 — Orientation

- `README.md`
- `00_WORLD_THEORY_MASTER_OVERVIEW.md`
- `04_READING_PATH.md`

These documents explain what the project is, what question it addresses, and how to read it.

### Layer 2 — Structure

- `01_WORLD_MECHANISM_MAP.md`
- `11_WORLD_THEORY_VISUAL_ARCHITECTURE.md`
- `13_WORLD_THEORY_GLOSSARY_AND_SYMBOL_REGISTRY.md`

These documents define the process map, its visual presentation, and the vocabulary used to describe it.

### Layer 3 — Boundaries and evidence

- `02_SCIENCE_AND_MODEL_BOUNDARIES.md`
- `07_WORLD_THEORY_CLAIM_REGISTER.md`
- `09_WORLD_THEORY_RESEARCH_GAPS.md`
- `12_WORLD_THEORY_SOURCE_AND_EVIDENCE_PROTOCOL.md`

These documents constrain what the project claims and record what remains to be established.

### Layer 4 — Application and maintenance

- `03_TOPIC_TO_FILE_NAVIGATION.md`
- `05_TOPIC_DOCUMENT_STANDARD.md`
- `06_WORLD_THEORY_INTEGRATION_AUDIT.md`
- `10_WORLD_THEORY_END_TO_END_DEMO.md`
- `14_WORLD_THEORY_DEPENDENCY_AND_LINK_MAP.md`

These documents connect the framework to the repository, define how new content is added, and provide ways to test and maintain consistency.

## 5. Dependency graph

The following graph shows the intended documentation flow:

```text
README
  |
  v
MASTER OVERVIEW
  |
  +--------------------+
  |                    |
  v                    v
MECHANISM MAP      MODEL BOUNDARIES
  |                    |
  v                    v
VISUAL ARCHITECTURE  CLAIM REGISTER
  |                    |
  |              +-----+------+
  |              |            |
  |              v            v
  |          RESEARCH GAPS  SOURCE & EVIDENCE
  |                           |
  +-------------+-------------+
                |
                v
        TOPIC DOCUMENT STANDARD
                |
                v
        VERIFIED TOPIC DOCUMENTS
                |
                v
        INTEGRATION AUDIT
                |
                v
        END-TO-END DEMONSTRATION
```

The glossary and symbol registry support every layer. The topic navigation and reading path help readers move between them.

This graph is a maintenance guide, not a strict requirement that every document can only be written after all earlier documents are complete.

## 6. Change-impact rules

When a core item changes, review the documents listed below.

| Change made | Documents to review |
|---|---|
| Central process cycle changes | README, master overview, mechanism map, visual architecture, claim register |
| Meaning of Field, Vector, Form, Memory, or Transition changes | Glossary, symbol registry, mechanism map, master overview, topic standard |
| Flower, Gate, or Bindu rules change | Master overview, mechanism map, visual architecture, end-to-end demo, claim register |
| Color meanings or calculation rules change | Symbol registry, glossary, visual architecture, topic documents using color |
| A scientific claim changes status | Claim register, model boundaries, research gaps, source protocol, affected topic documents |
| A source is added, removed, or found unreliable | Source protocol, claim register, affected topic documents |
| A research gap is resolved or reclassified | Research gaps, claim register, affected topic documents, integration audit |
| A repository file is moved or renamed | Topic navigation, README links, relevant cross-references |
| A demonstration changes its implementation | End-to-end demo, claim register if conclusions change, integration audit |
| A new project term is introduced | Glossary, symbol registry, topic document standard, affected documents |

Do not update unrelated documents merely to create the appearance of activity. Follow the actual dependency.

## 7. Link conventions

Use relative links for files inside the same package.

Example:

```markdown
[Master Overview](00_WORLD_THEORY_MASTER_OVERVIEW.md)
[Research Gaps](09_WORLD_THEORY_RESEARCH_GAPS.md)
```

For documents elsewhere in the repository:

- verify the exact filename and directory;
- use a relative path from the linking file where possible;
- preserve the repository's canonical naming;
- do not guess paths or create links from truncated mobile display names;
- check that the target exists on the intended branch.

A link is valid only if its target exists. A blue link in a rendered page is not, by itself, proof that the target content is correct or current.

## 8. Canonical source of truth

Where two documents describe the same item, use these ownership rules:

- **Core project purpose and overall narrative:** Master Overview.
- **Process sequence and transition logic:** Mechanism Map.
- **Scientific status and limits:** Science and Model Boundaries, supported by the Claim Register and Evidence Protocol.
- **Canonical term and symbol definitions:** Glossary and Symbol Registry.
- **Open questions:** Research Gaps.
- **Repository locations:** Topic-to-File Navigation, after path verification.
- **Demonstration procedure and results:** End-to-End Demo and its run reports.
- **Document relationships:** this Dependency and Link Map.

If two documents conflict, do not silently choose one. Record the conflict, identify the owner document, and update the dependent document with a revision note.

## 9. Maintenance procedure

When adding or changing a document:

1. Confirm its exact path and canonical filename.
2. Identify its primary responsibility.
3. Identify the documents it depends on.
4. Identify the documents that depend on it.
5. Add or update links.
6. Check terminology against the glossary and symbol registry.
7. Check factual claims against the claim register and evidence protocol.
8. Update research gaps if the change exposes an unresolved question.
9. Run the relevant tests or link checks where available.
10. Record the change in the repository's normal commit history.

For a small edit, review only the affected dependencies. For a change to a core concept, perform a wider integration audit.

## 10. Link and consistency audit checklist

- [ ] Every internal link points to an existing file.
- [ ] No link depends on a guessed or truncated filename.
- [ ] The package README identifies the current entry point.
- [ ] The master overview agrees with the mechanism map.
- [ ] Key terms agree with the canonical registry.
- [ ] Claim statuses agree across linked documents.
- [ ] Research gaps are not described as resolved without evidence.
- [ ] Topic navigation points to verified repository paths.
- [ ] The end-to-end demonstration does not claim more than its tests establish.
- [ ] Duplicate or superseded documents are clearly identified.
- [ ] The intended Git branch is stated when link validity depends on branch contents.

## 11. Revision record

Use a short record when the dependency structure changes:

### WT-DOC-REV-XXXX — Documentation map update

- **Date:**
- **Changed file(s):**
- **Reason:**
- **Dependencies reviewed:**
- **Links checked:**
- **Terminology checked:**
- **Claims or gaps affected:**
- **Outstanding issues:**

## 12. Governing principle

The documentation should behave like a traceable system: every important concept has a defined home, every dependency is visible, and every change can be followed to the documents it affects.

The map should reduce confusion, not create artificial complexity. Keep it accurate, compact, and synchronized with the actual repository.

`Not every intent has the right to become action.`

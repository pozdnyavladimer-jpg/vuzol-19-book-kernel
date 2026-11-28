# WORLD THEORY — GLOSSARY AND SYMBOL REGISTRY

## 1. Purpose

This registry defines the approved project meanings of recurring terms, symbols, abbreviations, and notation used across World Theory documents.

Its purpose is consistency. A term must not silently change meaning between files, diagrams, code, and public explanations.

This registry records project usage. It does not make an author-defined term an established scientific concept.

## 2. Interpretation rules

Each entry must be read with its status:

- **ESTABLISHED TERM** — a term with an established meaning in a named scientific or technical field. Preserve that field-specific meaning.
- **PROJECT TERM** — a term defined for use inside World Theory.
- **ANALOGY** — a comparison used to explain an idea, not a claim of shared mechanism.
- **PROVISIONAL** — wording or meaning is still being refined.
- **HOLD** — meaning is unresolved; do not use it as if fully defined.

When a project term resembles an established scientific term, explicitly distinguish the two.

## 3. Core process notation

| Term | Project meaning | Status / usage |
|---|---|---|
| Field | The defined state-space, environment, or set of conditions being examined in a particular domain | PROJECT TERM; specify the domain and variables |
| Interaction | A defined relation or process through which entities affect one another | Use the established domain-specific mechanism where applicable |
| Vector | A directed change, proposal, or state difference; in physics, retain the mathematical meaning of vector | PROJECT TERM unless used in its formal scientific sense |
| Form | A recognizable configuration or organization of a system | Define the criterion for recognizing it |
| Memory | A retained trace or record that can influence later states | Specify the carrier and mechanism |
| Transition | A change from one defined state to another | Define initial and resulting states |
| New Field State | The updated conditions after a transition | PROJECT TERM; not a return to an identical starting state |
| Carrier | The material, biological, neural, or digital substrate that retains a trace | Specify the actual carrier |
| State | A defined description of a system at a given point or step | List variables and scope |
| Boundary | A constraint or limit defining the system or permitted changes | Specify whether physical, computational, or conceptual |

## 4. Flower architecture

| Term | Project meaning | Status / usage |
|---|---|---|
| Flower | A map of states, relationships, and candidate transitions | PROJECT TERM; not a claim that nature literally uses this diagram |
| Flower Grid | The project's structured representation of nodes and relationships | PROJECT TERM; requires a formal specification |
| Node | A represented state, entity, or component within a defined graph | Define node type and identity |
| Edge | A represented relationship or permitted connection between nodes | Define direction, type, and constraints |
| Gate | The evaluation stage that checks a candidate transition against explicit criteria | PROJECT TERM |
| Bindu | The point or record at which an evaluated verdict is fixed | PROJECT TERM; does not itself authorize external action |
| Human Gate Operator | The human role responsible for reviewing and authorizing consequential actions in the proposed workflow | PROJECT ROLE |
| AI Navigator | The AI role that analyzes, compares, and proposes without independently owning consequential authorization | PROJECT ROLE |
| Commit | Applying an approved change to the designated target state or system | Define authorization and rollback boundary |
| Hold | A decision to pause because information, confidence, or authorization is insufficient | PROJECT VERDICT |
| Repair | A request to revise a candidate before it can be evaluated again | PROJECT VERDICT |
| Block | A decision that a candidate must not proceed under the stated rules | PROJECT VERDICT |

## 5. Cross-cutting project terms

| Term | Project meaning | Status / usage |
|---|---|---|
| Pressure | A domain-specific constraint, risk, instability, cost, or load | Define measurable or observable meaning in each application |
| Shadow | An unaccounted factor, hidden constraint, missing information, or uncertainty | PROJECT TERM; do not use as a catch-all explanation |
| PRION | Metaphor for premature certainty or collapse of meaning in the project architecture | ANALOGY; not a biological prion |
| Aura | A proposed description of a person's overall state configuration and traces of prior organization | PROJECT MODEL; not an established separate energy field |
| MemoryAtom | A project-defined compact unit for recording a retained event or state trace | PROJECT TERM; specify schema |
| ShadowAtom | A project-defined record of an unresolved factor, missing dependency, or uncertainty | PROJECT TERM; specify schema |
| Safe Progressive Unpacking | Selective activation or expansion of stored information through controlled steps and checks | PROJECT TERM; analogy does not establish a universal physical process |
| Diffusion Alphabet | A project module that maps patterns from a reaction–diffusion field into discrete symbolic classes | PROJECT IMPLEMENTATION; document parameters and validation |
| Octave | A project grouping or progression concept | PROVISIONAL unless the specific mathematical or musical meaning is intended |
| 3 Forward / 3 Back | A project navigation or transition rule involving three forward and three backward steps | PROJECT RULE; define the graph and counting procedure |
| 19 Nodes | A project-specific structural arrangement | PROJECT MODEL; not a universal natural constant |
| PHI | The golden ratio, \(\varphi = (1+\sqrt{5})/2\), approximately 1.618 | ESTABLISHED MATHEMATICAL CONSTANT; its relevance to a particular system must be demonstrated |

## 6. Color registry

Color is a compressed project verdict or state label. It must always be backed by a written explanation and, where applicable, explicit rules or metrics.

| Color | Project meaning | Important limitation |
|---|---|---|
| RED | Pressure, risk, pain, anomaly | Define what is measured or observed |
| ORANGE | Movement, flow, active transition | Does not automatically mean positive progress |
| YELLOW | Structure and organization | State which structure is represented |
| GREEN | Balance and responsible integration | Define the criteria for balance |
| BLUE | Law, memory, archive, retained structure | Distinguish rules from stored records |
| VIOLET | Potential or possible future transition | A possibility is not a prediction |

Do not assign a color solely by intuition when the system claims to calculate it. Record the mapping, input values, decision rule, and uncertainty.

## 7. Scientific symbols and notation

Use scientific notation according to the relevant discipline. The following rules prevent project shorthand from being mistaken for formal equations.

### 7.1 General state notation

A project may use:

- \(S_t\) — state at step \(t\);
- \(S_{t+1}\) — resulting state at the next step;
- \(M_t\) — memory record available at step \(t\);
- \(T\) — a defined transition operation;
- \(G\) — a Gate evaluation function, if formally defined.

These are suggested notation conventions. They become official only when adopted consistently in the relevant specification.

A general illustrative expression is:

\[
S_{t+1} = T(S_t, M_t, C_t)
\]

where \(C_t\) represents the explicitly defined constraints or context at step \(t\).

This expression is a project-level abstraction. It is not a universal law of physics and does not specify a mechanism until \(T\), \(M_t\), and \(C_t\) are defined for a particular domain.

### 7.2 Avoid symbol collisions

- Do not use the same symbol for unrelated quantities in one document.
- Define every symbol near its first use.
- Include units for physical quantities.
- Distinguish a vector in the mathematical sense from a project “transition vector.”
- Distinguish \(G\) as a Gate function from the gravitational constant or other field-specific notation.
- Use \(\varphi\) for the golden ratio where appropriate; do not assume every appearance of the number 1.618 is meaningful.

## 8. Verdict vocabulary

Use these labels consistently in architecture documents and software outputs:

| Verdict | Meaning |
|---|---|
| ALLOW | The candidate passes the specified checks and may proceed to the required authorization step |
| HOLD | A decision cannot safely be made with the available information or authority |
| REPAIR | The candidate must be revised and evaluated again |
| BLOCK | The candidate is rejected under an explicit rule |
| COMMIT | The approved change is applied to the specified target |
| ROLLBACK | A failed or invalid change is reversed or discarded where the system supports it |

ALLOW is not the same as COMMIT. A passing evaluation does not bypass required human authorization.

## 9. Naming and identifier conventions

Use stable identifiers for records:

- `WT-CLAIM-XXXX` — claim record;
- `WT-GAP-XXXX` — research gap;
- `WT-SOURCE-XXXX` — source record;
- `WT-BRIDGE-XXXX` — cross-domain bridge;
- `WT-TASK-XXXX` — research task;
- `WT-DEMO-XXXX` — demonstration run.

Use uppercase names for canonical status labels. Use descriptive filenames and preserve existing repository naming conventions when linking to older files.

Do not reuse an identifier for a different record. Do not renumber existing records merely to make a list look continuous.

## 10. Term change protocol

When changing a term:

1. Identify every document, diagram, and code location that uses it.
2. State the old definition and proposed definition.
3. Explain why the change is needed.
4. Check whether the change alters the meaning of existing claims.
5. Update the glossary and navigation references.
6. Preserve a short revision note.
7. Mark unresolved usage as PROVISIONAL or HOLD.

Do not silently redefine a term in one document while leaving the old definition active elsewhere.

## 11. New term template

### TERM — Canonical name

- **Status:** ESTABLISHED TERM / PROJECT TERM / ANALOGY / PROVISIONAL / HOLD
- **Definition:**
- **Domain:**
- **Inputs or components:**
- **Output or role:**
- **What it does not mean:**
- **Related terms:**
- **Related claim IDs:**
- **First defining document:**
- **Revision date:**

## 12. Consistency checklist

Before publishing or updating a document:

- [ ] Each key term matches this registry or is explicitly marked as a new proposal.
- [ ] Established scientific terms retain their discipline-specific meaning.
- [ ] Project terms are not presented as established physical entities.
- [ ] Every symbol is defined.
- [ ] Equations distinguish formal science from project abstractions.
- [ ] Color labels have explicit criteria where used computationally.
- [ ] ALLOW is not confused with COMMIT.
- [ ] Identifiers remain stable.
- [ ] Any changed definition is recorded and cross-references are updated.

## 13. Governing principle

A shared vocabulary allows the project to connect documents without collapsing different meanings into one.

Consistency does not mean forcing every domain to use the same mechanism. It means stating clearly what each term means, where it applies, and where its meaning stops.

`Not every intent has the right to become action.`

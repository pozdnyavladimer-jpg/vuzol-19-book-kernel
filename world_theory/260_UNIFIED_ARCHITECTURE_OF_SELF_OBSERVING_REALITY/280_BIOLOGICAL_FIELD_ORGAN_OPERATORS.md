# 280 — BIOLOGICAL FIELD ORGAN OPERATORS

**Series:** Self-Observing Field Organism / Robot Architecture  
**Parent:** 270–279 — Unified Architecture of the Self-Observing Organism  
**Role:** Extend the physical-organ layer with a biological reference model of organs as coupled operators of physical and chemical processes  
**Status:** `RESEARCH MODEL / BIOLOGICAL REFERENCE / ENGINEERING TRANSLATION PROPOSAL`  
**Version:** `0.1`

> This document extends files 270–279; it does not replace the engineering organs in file 271. It describes biological organs using an operator model. It does not claim that organs are fundamental physical fields, that the body is controlled by one universal field, or that the proposed robot equivalents have been implemented.

---

## 0. Purpose and continuity

Files 270–279 define a self-observing organism as a distributed physical system with organs, resource exchange, local control, observation, prediction, authorization, and memory.

File 271 already describes the robot's engineered body: Pelvis / Power Server, Heart-6 / Heart Field Computer, Liquid Spine, vessels, ribs, actuators, and sensing membrane. Those are **robot-architecture components and metaphors**. They are not a complete map of biological organs.

This file adds the biological reference that was missing: lungs, liver, kidneys, heart, digestive organs, endocrine organs, nervous system, muscles, skin, and other systems considered as local operators that transform, regulate, exchange, or distribute physical resources and signals.

The central working expression is:

```text
BIOLOGICAL ORGAN =
LOCAL PHYSICAL CONDITIONS
+ INPUT / OUTPUT EXCHANGE
+ TRANSFORMATION OR REGULATION
+ FEEDBACK
+ STATE HISTORY
```

This is an engineering description, not a standard anatomical definition. An organ is living tissue with specialized structure and function. The operator model is a way to describe that function in a system map.

### 0.1 What “field” means here

In this document, “field” refers to a measurable physical quantity or interaction domain, for example:

- electrical potential and ionic current;
- pressure, flow, force, and deformation;
- temperature and heat transfer;
- concentration, diffusion, and chemical reaction;
- light and acoustic pressure, where relevant;
- fluid transport in blood, lymph, air, and digestive contents.

The term does **not** imply that every domain is a separate fundamental field in physics. “Information field” is used only as a computational description of signals, state, and coordination, not as an established fundamental physical field.

### 0.2 Source alignment

The following ideas are carried forward from the earlier project discussions and files:

- **3 and 6 December 2026:** organs were described as local operators acting across electrical, chemical, mechanical, thermal, fluid, and information domains.
- **11 December 2026:** the Biomedical Field Scanner idea associated organs with observable physical processes: lung ventilation and gas exchange; kidney perfusion and filtration; liver vascular supply and metabolism; heart flow, valves, and contraction; brain perfusion; nervous-system electrical activity.
- **File 270:** an organ needs defined inputs, outputs, resources, sensors, limits, feedback, and memory records.
- **File 271:** energy, information, fluid, mechanical-load, and thermal networks must be distinguished.
- **Files 272–275:** local reflexes, state observation, prediction, and memory must remain separate functions.
- **File 278:** claims must be testable and measurement must be separated from inference.
- **File 279:** every interface and claim requires traceability.

Additional physiological detail in this document is general biological knowledge added to make the operator map usable. It should not be mistaken for wording already present in the earlier project files.

---

## 1. Operator model

Each organ is described through six questions:

1. **Input:** what enters the organ or reaches it?
2. **Physical domains:** which physical processes are involved?
3. **Operation:** what is transformed, transported, filtered, stored, or regulated?
4. **Output:** what leaves the organ or changes elsewhere?
5. **Feedback:** what signals regulate its operation?
6. **Observable state:** what can be measured directly, and what must be estimated?

A compact organ record:

```yaml
biological_organ_operator:
  id: "ORGAN_ID"
  name: "Organ name"
  role: "Primary biological function"
  claim_class: "FACT|MODEL|HYPOTHESIS"
  physical_domains: []
  inputs: []
  transformations: []
  outputs: []
  regulation:
    local: []
    systemic: []
  observable_variables: []
  inferred_variables: []
  dependencies: []
  failure_or_disturbance_modes: []
  engineering_analogy: null
  maturity: "REFERENCE_MODEL"
```

`REFERENCE_MODEL` means a biological reference description, not an implemented robot subsystem.

---

## 2. Core biological organ operators

### 2.1 Heart — rhythmic pressure and circulation operator

**Primary role:** maintain blood circulation by coordinated electrical excitation and mechanical contraction.

**Physical domains:**
- electrical: cardiac electrical activity and conduction;
- mechanical: myocardial contraction and relaxation;
- fluid: blood flow, pressure, and vascular resistance;
- thermal: heat carried by circulating blood;
- chemical: oxygen, carbon dioxide, ions, metabolites, and signalling molecules transported in blood.

**Inputs:**
- venous blood returning to the heart;
- electrical excitation generated and conducted by cardiac tissue;
- autonomic and hormonal regulation;
- oxygen and metabolic substrates supplied to cardiac tissue.

**Operations:**
- coordinate contraction of chambers;
- generate pressure gradients that drive blood flow;
- use valves to maintain directional flow;
- adapt rate and contractility to changing demand.

**Outputs:**
- blood delivered to pulmonary and systemic circulations;
- pressure and flow patterns;
- changes in circulating transport capacity.

**Observable variables:** heart rate, electrical waveform (ECG), blood pressure, pulse waveform, cardiac imaging, and selected flow measurements.

**Important distinction:** electrical rhythm, mechanical contraction, and blood flow are coupled but are not the same signal. A pulse sensor does not directly measure every aspect of cardiac electrical activity or cardiac output.

**Engineering translation:** a pump-and-valve subsystem with local timing, pressure/flow sensing, and independent protection. “Heart-6” in file 271 is a robot design concept; it is not a biological heart model by itself.

### 2.2 Lungs — ventilation and gas-exchange operator

**Primary role:** move air into and out of the lungs and exchange oxygen and carbon dioxide between alveolar gas and blood.

**Physical domains:**
- mechanical: chest movement, diaphragm action, lung compliance, airway resistance;
- fluid/gas: airflow and gas transport;
- diffusion: transfer of gases across the alveolar-capillary membrane;
- chemical: blood-gas and acid–base relationships;
- fluid: pulmonary blood flow.

**Inputs:**
- inspired air;
- blood arriving through pulmonary circulation;
- respiratory-muscle activity and neural control.

**Operations:**
- ventilate alveoli;
- maintain a surface and gradient for gas exchange;
- transfer oxygen into blood and carbon dioxide out of blood;
- participate in regulation of blood pH through carbon dioxide removal.

**Outputs:**
- oxygenated blood;
- exhaled carbon dioxide;
- respiratory pressure and flow changes.

**Observable variables:** respiratory rate, airflow, tidal volume, oxygen saturation, end-tidal carbon dioxide, and selected blood-gas measurements. Each sensor measures only a defined part of the process.

**Important distinction:** ventilation is air movement; perfusion is blood flow through pulmonary capillaries; diffusion is gas transfer. They interact but are not interchangeable.

**Engineering translation:** a gas-flow and exchange module with separate airflow, pressure, concentration, and perfusion measurements. A robot “lung” should not be claimed to perform biological gas exchange unless it actually has an appropriate physical exchange process.

### 2.3 Liver — metabolic conversion and chemical regulation operator

**Primary role:** transform, store, release, and clear many substances; synthesize important proteins and contribute to chemical homeostasis.

**Physical domains:**
- chemical: enzyme-mediated reactions and molecular conversion;
- fluid: portal and arterial blood supply, venous drainage;
- energy: storage and mobilization of glycogen and other substrates;
- thermal: heat generated by metabolism;
- information/regulation: hormonal and neural signals affecting metabolic activity.

**Inputs:**
- nutrient-rich blood from the digestive tract through the portal circulation;
- oxygenated blood;
- hormones and other regulatory signals;
- metabolites and substances requiring transformation or clearance.

**Operations:**
- regulate glucose through storage and release pathways;
- process amino acids and lipids;
- synthesize plasma proteins and bile components;
- transform many drugs and potentially harmful substances;
- store selected vitamins, minerals, and energy substrates.

**Outputs:**
- metabolites and regulated nutrients returned to blood;
- plasma proteins;
- bile delivered to the biliary system;
- transformed compounds for further processing or excretion.

**Observable variables:** selected blood chemistry, glucose, liver-associated enzymes, bilirubin, coagulation-related markers, and imaging or flow measurements. No single measurement describes the full state of the liver.

**Engineering translation:** a chemical-processing and resource-management subsystem. A digital model can track material balances and reaction states, but software simulation is not equivalent to living hepatic tissue.

### 2.4 Kidneys — filtration and selective regulation operators

**Primary role:** filter blood plasma, selectively reabsorb and secrete substances, regulate water and electrolyte balance, and contribute to blood-pressure and acid–base regulation.

**Physical domains:**
- fluid: renal blood flow and tubular fluid flow;
- pressure: filtration pressure and vascular regulation;
- chemical: solute concentration and secretion/reabsorption;
- osmotic: water movement driven by concentration gradients;
- endocrine: renin, erythropoietin, and activation of vitamin D.

**Inputs:**
- blood supplied by renal arteries;
- hormonal and neural regulation;
- water, ions, and dissolved substances in plasma.

**Operations:**
- glomerular filtration;
- tubular reabsorption;
- tubular secretion;
- concentration or dilution of urine;
- regulation of electrolyte and acid–base balance.

**Outputs:**
- urine containing water and selected waste products;
- adjusted composition of circulating blood;
- hormonal signals contributing to systemic regulation.

**Observable variables:** urine volume and composition, blood creatinine, estimated filtration rate, electrolytes, acid–base markers, and selected perfusion measurements.

**Important distinction:** filtration is not the whole kidney function. Selective reabsorption and secretion are essential; “filter” alone is an incomplete model.

**Engineering translation:** a selective fluid-separation and chemical-regulation subsystem with pressure, flow, concentration, and membrane-state measurements. A filter cartridge alone is not a kidney analogue.

### 2.5 Brain — integrative neural coordination operator

**Primary role:** integrate sensory information, coordinate behaviour and autonomic regulation, support learning, memory, and many cognitive functions.

**Physical domains:**
- electrochemical: neuronal membrane potentials, ion flows, and synaptic transmission;
- fluid: cerebral blood flow and cerebrospinal-fluid dynamics;
- chemical: neurotransmitters, neuromodulators, ions, and metabolic substrates;
- thermal: heat production and temperature regulation;
- mechanical: tissue support and protection within the skull.

**Inputs:**
- sensory signals from the body and environment;
- internal physiological signals;
- hormonal and immune-related signals;
- memory and context.

**Operations:**
- integrate and transform neural signals;
- coordinate movement and autonomic functions;
- construct predictions and action plans;
- support learning and memory through distributed networks.

**Outputs:**
- neural commands and modulation;
- autonomic regulation;
- motor plans and behaviour;
- changes in attention, learning, and other cognitive functions.

**Observable variables:** electrical activity (for example EEG), blood-flow-related measurements, imaging signals, behaviour, and task performance. These are partial observations; none alone reveals the complete brain state.

**Important distinction:** the brain is not a single central controller for every fast body process. Many functions are distributed through spinal, brainstem, peripheral, endocrine, and local tissue mechanisms.

**Engineering translation:** a high-level state-estimation and planning system connected to distributed controllers. This analogy is functional and does not establish biological equivalence or consciousness.

### 2.6 Nervous system — distributed signalling and regulation network

**Primary role:** transmit and process signals between the brain, spinal cord, organs, muscles, and sensory structures.

**Physical domains:**
- electrical: membrane potentials and action potentials;
- chemical: neurotransmitter release and receptor activity;
- mechanical: sensory transduction of stretch, pressure, vibration, and movement;
- information: encoded patterns and timing of neural activity.

**Inputs:** sensory receptor activity, internal organ signals, and descending neural activity.

**Operations:** detect, transmit, integrate, gate, and modulate signals; support reflexes and coordinated responses.

**Outputs:** motor-neuron activity, autonomic regulation, sensory feedback, and inter-organ coordination.

**Observable variables:** nerve conduction, selected electrophysiological recordings, reflex responses, and functional measurements.

**Engineering translation:** distributed communication and local-control network. This directly complements file 272, but biological neural tissue must not be reduced to a conventional digital bus: it has electrochemical dynamics, plasticity, and complex cellular behaviour.

### 2.7 Muscles — electrochemical-to-mechanical actuator operators

**Primary role:** generate force and movement through activation and contraction of muscle fibres.

**Physical domains:**
- electrical: muscle membrane excitation;
- chemical: ATP use, ion regulation, and metabolic pathways;
- mechanical: force, shortening, tension, and deformation;
- thermal: heat generation;
- fluid: blood supply and metabolite transport.

**Inputs:** motor-neuron or other activation signals, oxygen, nutrients, and mechanical loading.

**Operations:** excitation–contraction coupling; generate and regulate force; absorb or dissipate mechanical energy; support posture and movement.

**Outputs:** force, joint torque, movement, heat, and metabolic by-products.

**Observable variables:** EMG, force, joint angle, velocity, acceleration, muscle oxygenation in selected setups, and temperature.

**Engineering translation:** actuator plus load sensing and local control. Biological muscle is not merely a motor: it is compliant, metabolically active, fatigue-sensitive tissue with distributed control and feedback.

### 2.8 Blood and vascular system — transport and distribution network

**Primary role:** distribute gases, nutrients, hormones, immune components, heat, and metabolic waste; maintain tissue perfusion.

**Physical domains:** fluid dynamics, pressure, chemical transport, heat transfer, and vessel-wall mechanics.

**Inputs:** cardiac output, substances entering from lungs and digestive tract, and signals from tissues.

**Operations:** transport, distribute, exchange, and regulate flow through vascular resistance and local control.

**Outputs:** tissue perfusion, venous return, heat distribution, and transport of waste toward organs of clearance.

**Observable variables:** blood pressure, pulse, flow, oxygen saturation, temperature, and selected blood composition measurements.

**Engineering translation:** a multi-branch fluid transport network. It is not a data bus. Pressure, flow, concentration, and timing must be modelled as separate variables.

### 2.9 Digestive tract — ingestion, breakdown, and absorption operator

**Primary role:** process food, move its contents, digest macromolecules, and absorb nutrients and water.

**Physical domains:** mechanical mixing and peristalsis; chemical digestion; fluid transport; diffusion and active transport; neural and hormonal regulation.

**Inputs:** food, water, digestive secretions, and regulatory signals.

**Operations:** mechanical breakdown, chemical digestion, controlled transit, and absorption.

**Outputs:** absorbed nutrients and water to circulation; remaining material to excretion.

**Engineering translation:** a staged material-processing and selective-absorption line. It should be modelled with separate compartments, transport rates, reaction stages, and feedback.

### 2.10 Pancreas — digestive enzyme and glucose-regulation operator

**Primary role:** provide digestive enzymes and bicarbonate to the intestine and release hormones, including insulin and glucagon, that regulate blood glucose.

**Physical domains:** chemical reactions, fluid secretion, endocrine signalling, and metabolic regulation.

**Inputs:** nutrients, neural and hormonal signals, and blood chemistry.

**Operations:** exocrine secretion for digestion; endocrine sensing and hormone release.

**Outputs:** pancreatic secretions to the digestive tract; hormones to blood.

**Engineering translation:** a dual-channel chemical system: local secretion and systemic feedback regulation. Its exocrine and endocrine functions should be represented separately.

### 2.11 Skin — boundary, sensing, and thermal-regulation operator

**Primary role:** form a protective boundary, detect aspects of the environment, reduce water loss, and contribute to temperature regulation.

**Physical domains:** mechanical protection, thermal transfer, fluid barrier, chemical defence, and sensory transduction.

**Inputs:** environmental contact, temperature, pressure, vibration, and internal thermoregulatory signals.

**Operations:** barrier protection, sensation, sweating, and changes in skin blood flow.

**Outputs:** sensory signals, heat exchange, and controlled sweat loss.

**Engineering translation:** an outer sensor membrane with contact, temperature, humidity, and damage detection, plus thermal-management functions. File 271's sensing membrane is a possible engineering counterpart, not a biological skin equivalent.

---

## 3. Supporting operators and organ systems

These systems complete the network and prevent the model from assigning every function to the heart, lungs, liver, kidneys, or brain alone.

| Organ / system | Main operator role | Main physical domains |
|---|---|---|
| Spleen | Filters blood, recycles components, supports immune functions | Fluid, mechanical, cellular/chemical |
| Lymphatic system | Returns interstitial fluid, transports immune cells and absorbed fats | Fluid, pressure, chemical |
| Immune system | Detects and responds to pathogens and tissue damage | Chemical, cellular, information/signalling |
| Endocrine glands | Release hormones that regulate distant tissues | Chemical transport and feedback |
| Thyroid | Regulates metabolic activity through thyroid hormones | Chemical, endocrine |
| Adrenal glands | Support stress response, salt balance, and metabolic regulation | Chemical, endocrine |
| Gallbladder | Stores and concentrates bile and releases it into the intestine | Fluid, chemical, mechanical |
| Bone marrow | Produces blood cells | Cellular, chemical, vascular |
| Bones | Support, protect, store minerals, and provide mechanical leverage | Mechanical, mineral/chemical |
| Joints and connective tissue | Transfer load, guide movement, and provide structural continuity | Mechanical, fluid, sensory |
| Reproductive organs | Support reproductive functions and associated endocrine roles | Chemical, fluid, mechanical, cellular |
| Urinary bladder | Stores and releases urine | Mechanical, neural, fluid |

The table is a high-level map. It is not a substitute for detailed physiology or a complete anatomy atlas.

---

## 4. Organ coupling: the body is a network, not a list

An organ's output becomes another organ's input. The organism therefore cannot be understood by modelling each organ in isolation.

### 4.1 Example: oxygen delivery loop

```text
LUNGS
  gas exchange
      |
      v
BLOOD
  oxygen transport
      |
      v
HEART
  pressure and circulation
      |
      v
TISSUES / MUSCLES / BRAIN
  oxygen use and metabolic activity
      |
      v
BLOOD
  carbon dioxide transport
      |
      v
LUNGS
  carbon dioxide removal
```

This is a coupled transport loop. The lungs do not deliver oxygen to tissues by themselves: ventilation, diffusion, pulmonary perfusion, cardiac output, haemoglobin, and tissue perfusion all matter.

### 4.2 Example: glucose regulation loop

```text
DIGESTIVE TRACT
  nutrient absorption
      |
      v
BLOOD GLUCOSE
      |
      +----> PANCREAS senses and releases hormones
      |              |
      |              v
      |       INSULIN / GLUCAGON
      |              |
      v              v
LIVER <---------- MUSCLE / OTHER TISSUES
  storage, release, uptake, use
      |
      v
UPDATED BLOOD GLUCOSE
```

This loop is regulated through multiple organs and hormonal feedback. The liver is not simply a fuel tank; it is a chemical conversion and regulation organ.

### 4.3 Example: water and pressure regulation loop

```text
BLOOD VOLUME / PRESSURE / OSMOLALITY
       |
       +----> KIDNEYS: filtration and selective reabsorption
       |
       +----> HORMONAL SIGNALS: ADH / aldosterone / renin pathways
       |
       +----> HEART AND VESSELS: circulation and vascular tone
       |
       v
WATER / ELECTROLYTE BALANCE AND PERFUSION
       |
       v
UPDATED SIGNALS TO REGULATORY SYSTEMS
```

The exact mechanisms are distributed and involve additional organs and feedback pathways.

### 4.4 Example: temperature regulation

```text
THERMAL SENSING
   |
   v
NERVOUS / HYPOTHALAMIC REGULATION
   |
   +----> SKIN BLOOD FLOW
   +----> SWEATING
   +----> MUSCLE ACTIVITY / SHIVERING
   +----> BEHAVIOURAL RESPONSE
   |
   v
HEAT LOSS OR HEAT PRODUCTION
   |
   v
UPDATED BODY TEMPERATURE
```

The body regulates temperature through several effectors, not a single “thermal organ”.

---

## 5. FieldInteractionAtom — common interaction record

The earlier project discussion used the idea that an object or organ can create, modify, and transmit interactions. This section formalizes that idea as a data record.

`FieldInteractionAtom` is an **architectural data structure**, not a physical atom, particle, or newly discovered unit of nature.

```yaml
field_interaction_atom:
  id: "FIA-..."
  timestamp:
    value: "ISO-8601"
    clock_domain: "source-clock-id"
    quality: "VALID|DEGRADED|UNKNOWN"
  source:
    organ_id: "ORGAN_ID"
    component_id: "COMPONENT_ID"
  target:
    organ_id: "ORGAN_ID_OR_ENVIRONMENT"
    component_id: "COMPONENT_ID_OR_NULL"
  interaction:
    domain: "ELECTRICAL|FLUID|MECHANICAL|THERMAL|CHEMICAL|OPTICAL|ACOUSTIC"
    mechanism: "measured physical mechanism"
    direction: "IN|OUT|BIDIRECTIONAL|UNKNOWN"
  quantity:
    name: "pressure|flow|temperature|concentration|voltage|force|..."
    value: null
    unit: "SI or explicitly defined unit"
    status: "MEASURED|ESTIMATED|PREDICTED|CONFIGURED"
  conditions:
    operating_state: "..."
    calibration_id: null
    sensor_id: null
    uncertainty: null
  effect:
    description: "observed or modelled effect"
    status: "OBSERVED|INFERRED|PREDICTED|UNKNOWN"
  provenance:
    source_record_id: null
    software_version: null
  safety:
    limit_status: "NORMAL|WARNING|LIMIT|FAULT|UNKNOWN"
  maturity: "PROPOSED"
```

### 5.1 Record rules

- A measured value must include units and sensor provenance.
- An estimated value must identify the estimator and uncertainty.
- A prediction must never be written as an observation.
- Missing data must be `UNKNOWN`, `NOT_MEASURED`, or `NOT_INSTALLED`, not zero.
- The same event may contain multiple atoms for different physical domains.
- A single timestamp does not prove synchronization between different clock domains.
- Do not infer causation from correlation alone.

### 5.2 Example: a measured circulation event

```yaml
field_interaction_atom:
  id: "FIA-HEART-FLOW-EXAMPLE"
  source:
    organ_id: "HEART"
    component_id: "LEFT_VENTRICLE"
  target:
    organ_id: "VASCULAR_SYSTEM"
    component_id: "AORTA"
  interaction:
    domain: "FLUID"
    mechanism: "blood ejection during ventricular systole"
    direction: "OUT"
  quantity:
    name: "flow"
    value: null
    unit: "mL/s"
    status: "NOT_MEASURED"
  effect:
    description: "A defined flow event is expected; numerical value is not supplied."
    status: "UNKNOWN"
  safety:
    limit_status: "UNKNOWN"
  maturity: "REFERENCE_MODEL"
```

The example intentionally leaves the numerical flow value empty. A plausible-looking number must not be invented.

---

## 6. Biological observer: what can actually be measured

The Biomedical Field Scanner should not claim to see every internal field directly. It should declare the measurement method and the limits of each channel.

| Domain | Example measurable signals | Example instruments / methods | Common limitation |
|---|---|---|---|
| Electrical | ECG, EEG, EMG, bio-impedance | Electrodes and suitable amplifiers | Signal is indirect and affected by placement, noise, and tissue conduction |
| Mechanical | movement, force, pressure, deformation | Load cells, pressure sensors, accelerometers, imaging | Surface measurements may not reveal internal loads |
| Fluid | blood-flow velocity, pressure, respiratory airflow | Doppler methods, pressure sensors, flow sensors, spirometry | A measurement at one location does not describe the whole circulation |
| Thermal | skin temperature, selected internal temperatures | Contact sensors, calibrated infrared methods | Surface temperature is not core temperature |
| Chemical | glucose, oxygen, carbon dioxide, electrolytes, selected metabolites | Validated chemical sensors and laboratory assays | Many substances require sampling; sensor selectivity and calibration matter |
| Optical | tissue appearance, motion, selected optical signals | Cameras, endoscopy, optical sensors | Optical access is limited by tissue depth and scattering |
| Acoustic | heart sounds, lung sounds, tissue vibration | Microphones, stethoscopes, ultrasound | Sound patterns are not unique diagnoses and require context |

### 6.1 Observation states

Use explicit states:

- `MEASURED` — directly read from an identified instrument.
- `VALIDATED` — passed defined quality checks.
- `ESTIMATED` — calculated from measurements and a stated model.
- `PREDICTED` — forecast by a model.
- `NOT_MEASURED` — no measurement exists.
- `NOT_INSTALLED` — no relevant sensor is installed.
- `INVALID` — measurement failed quality checks.
- `HOLD` — cannot safely interpret the value.

This follows the distinction in files 250, 274, and 278 between sensor output, validated observation, state estimate, and prediction.

---

## 7. Biological rhythms and synchronization

Organs operate across different timescales. They are coordinated, but not all processes share one clock or phase.

Examples include:
- cardiac cycles;
- respiratory cycles;
- neural signalling and reflexes;
- vascular regulation;
- endocrine feedback, often on slower timescales;
- digestion and nutrient absorption;
- kidney filtration and longer-term fluid/electrolyte regulation;
- circadian rhythms affecting multiple systems.

The engineering model should represent each rhythm with:
- measured period or rate, where available;
- source and timestamp;
- variability;
- phase estimate only when the signal supports it;
- coupling mechanism;
- confidence and uncertainty;
- response to disturbances.

**Do not assume universal phase locking.** Two rhythms may influence each other without maintaining a fixed phase relationship. Correlation, entrainment, synchronization, and causal control are distinct claims and require different evidence.

A useful representation:

```yaml
rhythm_state:
  process_id: "RESPIRATION"
  rate:
    value: null
    unit: "cycles/min"
    status: "NOT_MEASURED"
  phase:
    value: null
    unit: "rad"
    status: "UNKNOWN"
  variability:
    value: null
    unit: "defined metric"
    status: "NOT_MEASURED"
  coupling:
    target_process: "CARDIAC_CYCLE"
    mechanism: "to be specified"
    status: "HYPOTHESIS"
```

---

## 8. Mapping biological operators to the robot architecture

The mapping below is functional, not literal. It proposes where a robot might implement a similar class of operation.

| Biological operator | Possible robot subsystem | What can be transferred | What cannot be assumed |
|---|---|---|---|
| Heart | Pump, valves, flow controller, resource coordinator | Flow regulation, pressure sensing, rhythmic delivery | Biological cardiac tissue, automatic physiological adaptation |
| Lungs | Air handling, gas sensor, ventilation or gas-exchange module | Flow, pressure, concentration measurement | Human alveolar gas exchange without an equivalent mechanism |
| Liver | Chemical/material processing module or resource-state manager | Material balance, conversion model, storage/release logic | Living metabolism or full biochemical detoxification |
| Kidneys | Filtration, separation, and fluid-quality module | Selective separation and balance monitoring | Biological endocrine and tubular functions from a simple filter |
| Brain | Navigator, state estimator, planner | Integration, prediction, candidate generation | Human cognition or subjective consciousness |
| Nervous system | Distributed sensing and local-control network | Local reflexes, signal routing, feedback | Biological neural plasticity from a standard bus |
| Muscles | Actuators with force and position feedback | Force generation and compliant movement | Biological metabolism, repair, and fatigue behaviour |
| Skin | Sensor membrane and protective shell | Contact, temperature, damage, and boundary sensing | Living tissue and immune/barrier functions |
| Digestive tract | Staged processing and material-handling system | Transport, mixing, conversion, selective intake | Biological digestion from a mechanical conveyor |
| Pancreas / endocrine system | Chemical-state estimator and feedback controller | Multi-variable regulation | Biological hormone production and receptor dynamics |

### 8.1 Relationship to file 271

Keep the existing robot architecture names where they already have a defined project role:

- Pelvis / Power Server — energy and structural base;
- Heart-6 / Heart Field Computer — proposed resource-flow coordination;
- Liquid Spine — internal routing concept;
- Spiral Vessels — proposed fluidic or routing structures;
- ribs and actuator modules — structural and mechanical components;
- sensing membrane — distributed sensing surface.

The biological map in file 280 gives a reference for function and coupling. It does not rename these components or claim that their biological counterparts have been recreated.

### 8.2 Avoid false equivalence

A robot subsystem should be called a biological analogue only when the comparison is explicit and limited. Prefer:

- “performs a pump function similar in one respect to the heart”;
- “measures gas concentration and airflow”;
- “implements a selective filtration process”;
- “uses distributed local control inspired by neural organization”.

Avoid claims such as “this is an artificial liver” unless the system reproduces a clearly specified set of liver functions and those functions have been validated.

---

## 9. Integration with Flower / V-Kernel

The Flower architecture can represent the organism as a graph of states, dependencies, transitions, and constraints.

The mapping is:

```text
BIOLOGICAL OBSERVATION
        |
        v
FLOWER STATE MAP
        |
        v
PANDORA +3
candidate transitions / possible responses
        |
        v
SHADOW -3
reverse audit / missing variables / risk / contradiction
        |
        v
GATE
admissibility, scope, freshness, and authority checks
        |
        v
BINDU
permission boundary / commit decision
        |
        v
LOCAL ORGAN CONTROLLERS
bounded execution within biological or hardware limits
        |
        v
MEMORYATOM
observation, action, outcome, provenance, and learning record
```

This is a computational mapping. It does not mean that biological organs literally contain Flower nodes, Bindu points, or software MemoryAtoms.

### 9.1 Organ state node

```yaml
organ_state:
  organ_id: "KIDNEY"
  timestamp: "ISO-8601"
  observations:
    - variable: "urine_flow"
      value: null
      unit: "mL/min"
      status: "NOT_MEASURED"
  estimates:
    - variable: "fluid_balance_state"
      value: null
      status: "UNKNOWN"
  constraints:
    - "measurement_quality_required"
    - "no action from unvalidated estimate"
  dependencies:
    - "BLOOD_PRESSURE"
    - "BLOOD_VOLUME"
    - "HORMONAL_REGULATION"
  transition_candidates: []
  gate_status: "HOLD"
  memory_ref: null
```

### 9.2 Pandora +3

Pandora generates possible transitions from the current validated state. Examples in a robot system may include:
- reduce actuator demand when the energy budget is low;
- increase cooling when temperature rises within a permitted control envelope;
- isolate a leaking fluid branch;
- request a new sensor measurement when state uncertainty is too high.

Pandora does not autonomously invent medical interventions or change human biological treatment. This architecture is a systems model, not a medical decision system.

### 9.3 Shadow −3

Shadow audits the reverse path:
- which input or dependency is missing?
- could a sensor be stale or miscalibrated?
- is a flow change caused by a different subsystem?
- does the candidate exceed pressure, temperature, force, or power limits?
- is an unknown being treated as a zero?
- is the model confusing a measured value with an inferred state?

### 9.4 Gate and Bindu

Gate checks admissibility, authority, scope, and safety. Bindu represents the permission/commit boundary in the project's architecture.

For a robot, independent local protection remains active even when the human or cognitive loop is disconnected. The AI navigator may propose and explain; it must not silently gain authority over consequential actions.

### 9.5 MemoryAtom

A MemoryAtom should preserve:
- source observation and sensor provenance;
- organ and component identity;
- state before transition;
- candidate and audit result;
- Gate verdict and authorization scope;
- action actually executed;
- measured outcome;
- deviations and uncertainty;
- software, model, and hardware versions.

Memory is evidence and history, not permission.

---

## 10. Failure and disturbance model

A field-organism architecture must model not only normal operation but also disturbances and failures.

| Disturbance | Possible affected operators | Example observable | Engineering response concept |
|---|---|---|---|
| Reduced oxygen availability | Lungs, blood, heart, tissues | Oxygen-related measurements and perfusion indicators | Detect degraded state; avoid unsupported causal diagnosis |
| Reduced perfusion | Heart, vessels, kidneys, brain, tissues | Pressure/flow indicators | Check sensor quality and local limits; enter safe mode where applicable |
| Fluid loss | Vascular, kidney, endocrine regulation | Volume/pressure-related indicators | Reconcile measurements; do not infer total state from one signal |
| Thermal overload | Multiple organs and tissues | Temperature measurements | Derate or isolate hardware; maintain independent thermal protection |
| Chemical imbalance | Liver, kidneys, lungs, endocrine systems | Selected laboratory or sensor measurements | Treat values as domain-specific; require validated measurement |
| Neural signal disruption | Nervous system, muscles, autonomic functions | Electrophysiological or behavioural changes | Detect signal degradation; preserve independent local safety |
| Sensor failure | Any observed organ | Invalid, stale, or missing data | Mark `INVALID` / `NOT_MEASURED`; never silently substitute zero |
| Communication failure | Distributed control | Packet loss, stale timestamps | Local controllers continue bounded protection; report degraded coordination |

This table is an engineering disturbance map, not a diagnostic guide.

---

## 11. Validation plan for the biological operator model

The document itself is a reference model. It does not report completed experiments.

### 11.1 Stage A — model consistency

- Check that each organ has inputs, operations, outputs, and dependencies.
- Check that no physical domain is used without a defined mechanism.
- Check that units and measured/estimated/predicted status are explicit.
- Check that the same process is not assigned to conflicting organs without a defined interface.

### 11.2 Stage B — simulation

Build small, independent models before integrating them:
- circulation and pressure-flow model;
- ventilation and gas-exchange model;
- glucose regulation model;
- kidney filtration and fluid-balance model;
- thermal regulation model.

Compare each model against published reference behaviour and documented assumptions. A simulation is only as reliable as its equations, parameters, and validation data.

### 11.3 Stage C — sensor validation

For each sensor channel:
- define the physical quantity;
- identify the sensor and calibration;
- specify range, accuracy, sampling rate, and latency;
- test noise, drift, missing samples, and failure;
- compare with an independent reference method where possible.

### 11.4 Stage D — robot subsystem translation

Test only the engineering subsystem actually built. For example, a pump-and-valve rig can validate pressure and flow control, but it cannot validate a biological heart model as a whole.

### 11.5 Stage E — integrated validation

Test coupling between subsystems with:
- traceable timestamps;
- known disturbances;
- independent safety paths;
- predefined acceptance thresholds;
- repeatable procedures;
- raw data and version records.

Use file 278's evidence discipline. Never upgrade `PROPOSED` to `TESTED` because a diagram or simulation looks plausible.

---

## 12. Open questions and HOLD items

The following questions remain open until a specific design and evidence are supplied:

1. Which biological functions are the first target for robot translation?
2. Which variables can be measured directly with available sensors?
3. Which variables are estimates, and what model produces them?
4. What is the minimum useful organ set for a first physical prototype?
5. Which couplings need real-time coordination, and which can be handled at slower timescales?
6. Which processes should remain local and autonomous for safety?
7. What evidence would demonstrate that a physical subsystem performs a useful computation rather than merely exhibiting a dynamic response?
8. How should uncertainty propagate through organ dependencies and Gate checks?

Until resolved, mark unsupported claims `HOLD`.

---

## 13. Integration changes required in the series

File 280 extends the series with a biological reference layer. The following links should be added to the series index / README:

- **270:** core organism architecture — unchanged.
- **271:** engineered physical body and resource exchange — unchanged; file 280 clarifies the biological reference is separate.
- **272:** distributed nervous system and local reflexes — connect to biological nervous-system operator in §2.6.
- **273:** self-model and predictive navigator — connect to brain operator in §2.5, while preserving the distinction between functional analogy and biological cognition.
- **274:** body-state observer — connect to measurement table in §6.
- **275:** recursive memory — connect to state history and MemoryAtom; memory is not a biological organ by itself.
- **276:** Human–Robot Gate and Buga Bridge — retain authority and interface boundaries.
- **277:** consciousness hypothesis — file 280 supplies biological comparison only; it does not establish consciousness.
- **278:** experiments and validation — use §11 as an additional validation target.
- **279:** integration map — add `M-BIO-REFERENCE` as a reference module, not a runtime controller.

Suggested module entry for file 279:

```yaml
module:
  id: "M-BIO-REFERENCE"
  name: "Biological Field Organ Operators"
  source: "280_BIOLOGICAL_FIELD_ORGAN_OPERATORS.md"
  role: "Biological reference model for organ functions and coupled physical processes"
  runtime_authority: "NONE"
  dependencies:
    - "M-BODY"
    - "M-OBSERVER"
    - "M-VALIDATION"
  outputs:
    - "organ operator definitions"
    - "biological coupling map"
    - "measurement and translation requirements"
  maturity: "REFERENCE_MODEL"
```

---

## 14. Final architecture statement

The biological body can be represented as a network of specialized, coupled operators:

```text
HEART       → rhythmic pressure and circulation
LUNGS       → ventilation and gas exchange
LIVER       → metabolic conversion and chemical regulation
KIDNEYS     → filtration and selective fluid/solute regulation
BRAIN       → integrative neural coordination
NERVOUS     → distributed electrochemical signalling
MUSCLES     → electrochemical-to-mechanical force
BLOOD       → transport and distribution
DIGESTION   → breakdown and absorption
PANCREAS    → digestive secretion and glucose regulation
SKIN        → boundary, sensing, and thermal regulation
```

No organ operates alone. Their functions depend on shared resources, transport pathways, feedback, and different timescales.

The most useful engineering abstraction is therefore not “one organ controls the whole body”, but:

```text
ORGAN NETWORK
= LOCAL OPERATORS
+ SHARED RESOURCE FLOWS
+ MULTI-SCALE FEEDBACK
+ DISTRIBUTED REGULATION
+ TRACEABLE STATE HISTORY
```

**Core rule:** describe the physical mechanism first, the operator function second, and the computational analogy third. Never reverse that order and mistake a metaphor for a biological or physical fact.

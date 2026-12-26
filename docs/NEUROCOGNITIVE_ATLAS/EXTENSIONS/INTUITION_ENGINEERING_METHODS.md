# Intuition Engineering: Models, Measurement and Applied Methods

Method package ID: NCBSA-INT-ENG-001  
Status: Proposed operational framework; not a diagnostic or clinical intervention.

## 1. Operational definition

For this package, intuition means a judgment, expectation or action tendency that emerges rapidly with limited conscious step-by-step reasoning. Candidate mechanisms include learned pattern recognition, implicit memory, predictive inference, affective valuation and interoceptive signals.

Distinguish:
- expert pattern recognition;
- learned implicit association;
- affective judgment;
- interoceptive sensation;
- insight / sudden solution generation;
- heuristic shortcut;
- impulse, anxiety-driven threat response or familiarity;
- spiritual, paranormal or non-local claims (separate epistemic category; not presumed empirically established).

Do not assume all rapid judgments share one mechanism.

## 2. Three-brain and distributed-system mapping

| Popular label | More precise biological referent | Safe interpretation |
|---|---|---|
| Head brain | CNS, especially distributed cortical, subcortical and brainstem networks | Perception, memory, reasoning, action selection and integration are distributed |
| Heart brain | Intrinsic cardiac nervous system plus autonomic, sensory, mechanical and humoral pathways | Local cardiac regulation and bidirectional brain–heart signaling; not independent conscious cognition |
| Gut brain | Enteric nervous system plus vagal/spinal, endocrine, immune and microbiota-mediated signaling | Local gastrointestinal control and gut–brain communication; not a second human-like mind |
| Tree brain / three brain | Non-standard alias; source-specific meaning required | Keep as search alias, not a canonical anatomy node |
| Multi-brain / all-brain | Informal umbrella term | Use “distributed brain–body regulatory network” in scientific records |

The existing NCBSA BRAIN_BODY_SYSTEMS.md remains authoritative for system topology. This extension supplies applied measurement methods.

## 3. Reliability conditions for intuitive judgment

Kahneman and Klein (2009) identify two essential boundary conditions for skilled intuition:
1. The environment contains sufficiently stable and learnable regularities.
2. The decision-maker has had adequate opportunity to learn those regularities through experience and feedback.

Subjective certainty is not proof of accuracy. Intuition is expected to be less reliable in novel, unstable, adversarial or low-feedback environments.

Primary source: https://pubmed.ncbi.nlm.nih.gov/19739881/

## 4. Intuition-to-evidence workflow

### Stage A — Capture before outcome

For each decision, record:
- decision ID and timestamp;
- context and domain;
- available evidence and missing information;
- initial intuitive judgment, recorded before detailed analysis;
- confidence estimate (0–100%);
- expected outcome and time horizon;
- alternative hypotheses;
- physiological/emotional context, only if voluntarily reported and relevant;
- final decision and rationale.

Avoid retroactive editing of the initial judgment. Append corrections with timestamps.

### Stage B — Independent analytical assessment

- Generate at least one non-intuitive baseline or explicit alternative.
- Identify base rates and reference classes.
- Separate observations from interpretations.
- Estimate uncertainty and downside.
- Check whether the environment is stable enough for learned pattern recognition.
- Identify conflicts of interest, confirmation bias and availability effects.

### Stage C — Outcome registration

At a predefined horizon, record the observable outcome, whether it was correctly predicted, the evidence source and confounders. Do not score an intuition against an outcome that was never specified in advance.

### Stage D — Calibration

For binary forecasts, use a Brier score:

BS = (1/N) × sum((p_i − o_i)^2)

where p_i is the forecast probability from 0 to 1 and o_i is 1 if the event occurred, otherwise 0. Lower scores are better. Compare against base-rate and simple statistical baselines.

For continuous forecasts, select suitable error metrics (MAE, RMSE) and calibration plots. For categorical judgments, use proper scoring rules and confusion matrices where applicable.

### Stage E — Review and adaptation

Segment results by domain, task type, time horizon, confidence band and experience level. Look for overconfidence, underconfidence, calibration drift, domain-specific skill, misleading physiological cues, selection bias, missing outcomes and changes in environmental regularity.

Never pool all domains into one intuition-accuracy score without stratification.

## 5. Practical techniques and evidence status

| Technique | Purpose | Evidence / limitation |
|---|---|---|
| Recognition-primed decision analysis | Identify pattern matching and mental simulation in experienced practitioners | Supported as a naturalistic decision-making framework; performance is domain-dependent |
| Prediction journal | Capture forecasts and prevent hindsight bias | Measurement practice; effectiveness depends on consistent outcome scoring |
| Confidence calibration | Align subjective confidence with observed accuracy | Established decision-science technique |
| Base-rate check | Reduce neglect of prior probabilities | Strong decision-science rationale; use a relevant reference class |
| Interoceptive observation | Notice cardiac, respiratory and gastric signals | Interoception is a valid research construct; sensations are not inherently accurate predictions |
| mBIT / head-heart-gut alignment exercises | Coaching and reflective practice | Treat as a branded behavioral method; do not claim proven neural synchronization or clinical efficacy without controlled evidence |
| Slow breathing / biofeedback | Observe autonomic state and train specific physiological skills | Evaluate as a separate intervention with outcome-specific evidence; do not infer three-brain alignment |

## 6. Measurement and instrumentation

Potential non-invasive measurements, depending on research question and consent:
- ECG / heart rate / heart-rate variability;
- respiratory rate and respiratory phase;
- electrodermal activity;
- blood pressure and baroreflex-related measures;
- eye tracking and response time;
- behavioral choice and confidence reports;
- ecological momentary assessment;
- validated psychometric scales;
- EEG / MEG / fMRI only where the question and resources justify them.

A single HRV value is not a direct measure of intuition, emotional intelligence, vagal tone in all contexts or health. Device algorithms, posture, breathing, activity, age, medication and measurement duration affect interpretation.

## 7. Stress and decision quality

Stress can alter attention, working memory, threat appraisal, autonomic state and decision strategy. Do not use a universal claim that stress simply disconnects the three brains. Record the stressor, timing, physiological context and task; compare performance with a suitable baseline.

## 8. EKTA implementation objects

Recommended records (proposed local IDs; not canonical taxonomy IDs):

- INTUITION-DECISION-RECORD: immutable initial judgment and timestamp.
- INTUITION-FORECAST: probability, target event and horizon.
- INTUITION-OUTCOME: verified outcome and evidence.
- INTUITION-CALIBRATION: Brier score / error metrics and segment.
- INTEROCEPTION-OBSERVATION: voluntarily entered internal-signal observation; sensitive-data controls required.
- DECISION-BASELINE: analytical or base-rate comparator.
- EVIDENCE-APPRAISAL: source, design, bias, limitations and reviewer.

Each object should carry provenance, version, consent/privacy classification, retention policy and links to existing EKTA evidence and decision systems.

## 9. Safety and ethics

- No medical, psychiatric or trauma diagnosis from intuition logs or wearable data.
- Do not infer a user's hidden mental state from heart rate, HRV, voice or gut symptoms.
- Do not use intuition scores for employment, credit, insurance or other high-impact decisions without validated evidence, transparency, consent and legal review.
- Physiological data is sensitive personal data. Minimize collection, support local storage and explicit deletion/retention controls.
- The user remains the decision-maker; the system supports reflection and evidence comparison rather than claiming privileged access to subconscious truth.

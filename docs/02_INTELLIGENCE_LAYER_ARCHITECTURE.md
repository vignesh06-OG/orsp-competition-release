# OPERATING ROOM SAFETY PLATFORM
## INTELLIGENCE LAYER ARCHITECTURE
### Document Control

| Field | Value |
|-------|-------|
| Document ID | ORSP-AI-ARCH-001 |
| Revision | A |
| Classification | Controlled Design Input / SaMD Architectural Specification (design intent) |
| Audience | FDA/ISO medical device software & AI/ML reviewers; clinical safety boards; IEC 62304 / ISO 14971 / IEC 81001-5-1 stakeholders |
| Author role | Principal AI Systems Architect |
| Prerequisite | ORSP-HW-ARCH-001 (hardware finalized) |
| Scope | Intelligence layer only — models, data contracts, safety constraints, fallbacks. **No application code. No UI layout. No deterministic counting algorithms.** |
| Governing prohibition | **The AI MUST NEVER perform deterministic counting.** Legal/regulatory counts remain a human clinical procedure. AI produces workflow evidence, drift signals, risk estimates, and audit narratives — not count totals as sole authority. |

---

# 0. NON-NEGOTIABLE SAFETY DOCTRINE

```
┌─────────────────────────────────────────────────────────────────┐
│  DETERMINISTIC COUNTING IS A HUMAN CLINICAL ACT                 │
│  (manual count, barcode scan tallies, sponge stick tallies)     │
│                                                                 │
│  AI MAY: monitor, detect drift, understand speech context,      │
│  flag anomalies, validate handovers, adapt emergency workflows, │
│  generate audit timelines, predict risk                         │
│                                                                 │
│  AI MUST NOT: assert “count is N”, auto-close cavity on AI      │
│  alone, suppress mandatory count steps, or silently “correct”   │
│  a nurse’s count number                                         │
└─────────────────────────────────────────────────────────────────┘
```

### Authority hierarchy (always)

1. **Attending surgeon clinical authority** for operative decisions  
2. **Circulating / scrub nurse count procedure** per hospital policy & AORN  
3. **Institutional protocol**  
4. **AI advisory signals** (lowest authority; never sole gate)

### Output labeling standard (all models)

Every AI output artifact carries one of:

- `OBSERVATION` — descriptive, non-directive  
- `ADVISORY` — suggests human check  
- `WARNING` — elevated risk; requires human acknowledgment  
- `CRITICAL` — immediate human action path; cannot auto-resolve  

No output may be labeled `DETERMINISTIC_COUNT` or equivalent.

---

# 1. INTELLIGENCE LAYER SYSTEM CONTEXT

## 1.1 Position relative to hardware

Hardware (SST, SWC, edge hub sensors) emits **time-synchronized multi-modal event streams** and health registers. The intelligence layer consumes these streams plus room context (phase of case, staff role beacons if available, speech, EHR case metadata) and emits **workflow intelligence products**.

```
 [SST sensors] [SWC sensors] [Room mics] [Staff badges] [EHR/HL7 case context]
        │            │            │            │                │
        └────────────┴─────┬──────┴────────────┴────────────────┘
                           ▼
                 ┌─────────────────────┐
                 │  EDGE INGEST &      │
                 │  NORMALIZATION      │
                 │  (timebase, quality │
                 │   flags, PHI scrub  │
                 │   where required)   │
                 └──────────┬──────────┘
                            ▼
                 ┌─────────────────────┐
                 │  WORKFLOW STATE     │
                 │  ESTIMATOR (WSE)    │
                 └──────────┬──────────┘
          ┌─────────────────┼──────────────────────┐
          ▼                 ▼                      ▼
   ┌────────────┐   ┌──────────────┐      ┌────────────────┐
   │ PROTOCOL   │   │ SPEECH       │      │ ANOMALY        │
   │ DRIFT      │   │ UNDERSTANDING│      │ DETECTION      │
   └─────┬──────┘   └──────┬───────┘      └───────┬────────┘
         │                 │                      │
         ▼                 ▼                      ▼
   ┌────────────┐   ┌──────────────┐      ┌────────────────┐
   │ HANDOVER   │   │ EMERGENCY    │      │ RISK           │
   │ VALIDATION │   │ ADAPTATION   │      │ PREDICTION     │
   └─────┬──────┘   └──────┬───────┘      └───────┬────────┘
         │                 │                      │
         └─────────────────┼──────────────────────┘
                           ▼
                 ┌─────────────────────┐
                 │  AUDIT TIMELINE     │
                 │  GENERATOR          │
                 └──────────┬──────────┘
                            ▼
                 ┌─────────────────────┐
                 │  SAFETY SUPERVISOR  │
                 │  (policy, inhibit,  │
                 │   human override)   │
                 └─────────────────────┘
```

## 1.2 Deployment topology

| Tier | Location | Models hosted | Latency class | PHI |
|------|----------|---------------|---------------|-----|
| L1 Edge | OR edge hub | WSE, Anomaly (light), Handover rules+ML hybrid, Safety Supervisor | Hard real-time / near-RT | Minimized; case-local |
| L2 Near-edge | Hospital GPU appliance (DMZ) | Speech, Protocol Drift, Risk, Audit narrative | Soft RT | PHI under BAA |
| L3 Cloud (optional) | Vendor secure enclave | Training, fleet learning, non-urgent model eval | Offline / batch | De-identified preferred |

**Clinical case continuity must survive L2/L3 loss** via L1 degraded intelligence.

## 1.3 Shared input fabric (all models)

| Channel | Content | Quality flags |
|---------|---------|---------------|
| `evt.rfid` | Tag EPC/ID, antenna zone, RSSI, phase, timestamp | multipath_suspect, collision |
| `evt.mass` | Delta mass, absolute, tare state | drift, overload, untared |
| `evt.optical` | Throat passage clips, occupancy embeddings (not raw forever store by default) | fog, low_light, occlusion |
| `evt.beam` | IR break direction/order | dual_mismatch |
| `evt.imu` | Shock, tilt, transport | freefall |
| `evt.acoustic` | Flap/drop embeddings | high_noise |
| `evt.speech` | Beamformed audio segments / ASR partials | SNR, diarization conf |
| `evt.staff` | Role presence (scrub/circulator/surgeon) if badged | unknown_badge |
| `ctx.case` | Procedure type, laterality, scheduled duration, allergy/implant flags (limited) | stale_advisement |
| `ctx.phase_hint` | Human-declared phase (setup, timeout, closing…) | missing |
| `hlt.device` | Sensor health, IP moisture, battery | degraded_mode |

**Explicit absence:** No model receives a field named `legal_count_total` as an AI training target for autonomous closure decisions.

---

# 2. MODEL CATALOG

Eight intelligence functions. Each section follows the mandatory template:

- Input  
- Output  
- Training data  
- Latency  
- Failure cases  
- Fallback  
- Human override  
- Medical safety constraints  

---

# 3. MODEL M1 — WORKFLOW MONITORING  
### Workflow State Estimator (WSE)

## 3.1 Purpose

Infer the **probabilistic operative workflow phase** and sub-state to contextualize all other intelligence. Phases are organizational, not count values.

### Example state taxonomy (hospital-configurable)

```
PRE_OP_ROOM_READY
PATIENT_IN
ANESTHESIA_INDUCTION
STERILE_SETUP
TIME_OUT / BRIEFING
INCISION
INTRA_OP_STEADY
INTRA_OP_HIGH_ACTIVITY
COUNT_PAUSE (human-declared or speech-hinted)
CLOSING_PREP
CAVITY_CLOSURE_WINDOW
SKIN_CLOSURE
DRESSING
PATIENT_OUT
ROOM_TURNOVER
EMERGENCY_MODE (parallel flag)
SHIFT_HANDOVER_ACTIVE (parallel flag)
DEGRADED_SENSING (parallel flag)
```

## 3.2 Input

- Multi-modal event stream (RFID zone churn rates, disposal throat events, mass volatility, IMU)  
- Speech dialog acts from M3 (e.g., “time out”, “closing count”) as **soft evidence only**  
- Human phase declarations from nurse station  
- Case context (procedure class: laparoscopic vs open, expected duration band)  
- Clock and sterile field disruption signals  

## 3.3 Output

```
{
  primary_phase: <enum>,
  confidence: 0.0–1.0,
  secondary_flags: [EMERGENCY_MODE, ...],
  phase_since_utc: <ts>,
  evidence_summary: [ {channel, weight, note} ],  // OBSERVATION
  next_expected_phases: [ ... ],
  quality: NOMINAL | DEGRADED | UNKNOWN
}
```

Label class: **OBSERVATION** (phase) with optional **ADVISORY** if human-declared phase conflicts with sensors.

## 3.4 Training data

- De-identified OR timelines labeled by clinical informatics + circulating nurse charters  
- Synthetic workflow sequences from protocol graphs  
- Multi-hospital procedure ontologies (CPT/ICD mapped to phase priors)  
- Adversarial examples: emergency conversion, cancelled case, multiple count pauses  

**Must not train to output sponge/instrument integers as phase labels.**

## 3.5 Latency

| Mode | Budget |
|------|--------|
| Edge incremental update | ≤ 200 ms from event |
| Full posterior smooth | ≤ 1 s |
| Cold start after power | ≤ 5 s to UNKNOWN then rising confidence |

## 3.6 Failure cases

| Failure | Cause | Effect |
|---------|-------|--------|
| Phase thrashing | Noisy sensors | Alert fatigue downstream |
| Stuck in SETUP | Missed incision cues | Wrong protocol expectations |
| Premature CLOSING | Disposal burst misread | Inappropriate closing advisories |
| EMERGENCY not detected | Silent hemorrhage workflow | Under-sensitive risk models |
| Over-trust speech | Banter contains “closing” | False phase jump |

## 3.7 Fallback

- Freeze last stable phase with `quality=DEGRADED` after confidence < threshold for > T seconds  
- Rely on **human-declared phase only**  
- Downstream models switch to conservative priors  

## 3.8 Human override

- Circulator can **pin phase** (hard clamp) for remainder of case segment  
- Pin events fully audited  
- Unpin requires confirmation  

## 3.9 Medical safety constraints

- Phase is never a substitute for surgical timeout completion attestation  
- Must not auto-advance to `CAVITY_CLOSURE_WINDOW` clearance  
- Conflict between human pin and sensors → **WARNING** to humans, sensors do not win  

---

# 4. MODEL M2 — PROTOCOL DRIFT DETECTION

## 4.1 Purpose

Detect **statistically and rule-significant deviations** from the hospital’s configured protocol graph for the declared procedure—without enforcing counts.

Examples of drift (non-count):

- Timeout not observed before incision evidence  
- Closing checklist speech/markers absent during closure window  
- Sharps container events missing when expected by procedure class  
- Specimen pathway skipped  
- Handover required but not initiated after shift threshold  
- Sterile field break patterns inconsistent with documented technique change  

## 4.2 Input

- WSE phase posterior  
- Hospital protocol graph (versioned): nodes = required workflow attestations / expected event classes; edges = allowed transitions with time windows  
- Event stream aggregated features (rates, absences, order violations)  
- Staff role presence  
- Speech dialog acts (checklist mentions)  
- Case context modifiers (trauma pathway, airborne precautions)  

## 4.3 Output

```
{
  drift_events: [
    {
      id,
      protocol_node,
      drift_type: SKIP | REORDER | TIMING | ROLE_ABSENCE | UNEXPECTED_EVENT,
      severity: ADVISORY | WARNING | CRITICAL,
      evidence: [...],
      recommended_human_check: <text>,  // non-prescriptive clinically
      suppressible: true/false,
      policy_version
    }
  ],
  overall_protocol_adherence_index: 0–1  // OBSERVATION only, not a grade for punishment alone
}
```

## 4.4 Training data

- Hospital protocol documents converted to graphs by clinical engineers  
- Historical cases with retrospective QI labels (“documentation incomplete”, “timeout delayed”)  
- Simulated drifts  
- **Careful exclusion** of punitive HR labels; train on process safety labels  

Semi-supervised: rare CRITICAL drifts need expert review loops.

## 4.5 Latency

| Drift class | Budget |
|-------------|--------|
| Hard safety order violation (e.g., incision before timeout evidence) | ≤ 1 s to WARNING |
| Soft timing drift | 5–30 s aggregation |
| End-of-case adherence index | At phase transitions + case end |

## 4.6 Failure cases

| Failure | Effect |
|---------|--------|
| Protocol graph outdated after policy change | False CRITICAL |
| Emergency legitimately skips nodes | False drift storm |
| Missing sensors interpreted as SKIP | Nuisance WARNING |
| Overfitting to one hospital’s charting style | Poor generalization |

## 4.7 Fallback

- If protocol version mismatch or graph unavailable → **disable drift severities above ADVISORY** and announce protocol intelligence offline  
- Rule-only subset (hardcoded institutional must-not-skip nodes) remains if ML graph fails  

## 4.8 Human override

- Circulator/surgeon can **acknowledge** drift (reason codes: emergency, clinical judgment, equipment, false positive)  
- QI lead can **suppress node** for case type under change control (not ad hoc mid-case except emergency flag)  
- Acknowledgments never delete underlying evidence; they annotate  

## 4.9 Medical safety constraints

- Drift alerts must not block life-saving workflow  
- No automatic reporting to punitive systems without hospital configuration and governance  
- **Never** encode “count discrepancy” as a numeric AI judgment; if hospital maps a protocol node to “count performed attestation,” AI only checks **attestation event existence / order**, not whether numbers match  

---

# 5. MODEL M3 — SPEECH UNDERSTANDING

## 5.1 Purpose

Convert OR audio into **structured clinical dialog acts** and entities relevant to safety workflow: phase cues, checklist mentions, handover phrases, emergency declarations, request/response pairs between scrub and circulator—not open-ended chat control of devices.

## 5.2 Input

- Multi-mic array audio (edge beamforming pre-process hardware/firmware)  
- Speaker diarization features / badge-linked voice profiles **only if consented and hospital-enabled**  
- WSE phase (for language priors)  
- Institution phrase lexicon (count-out phrases, timeout script, emergency codes)  
- Language pack configuration (primary + secondary languages)  

## 5.3 Output

```
{
  segments: [
    {
      t_start, t_end,
      speaker_role_posterior: {circulator: p, scrub: p, surgeon: p, unknown: p},
      transcript_text,      // may be ephemeral
      dialog_act: TIMEOUT_START | TIMEOUT_COMPLETE | COUNT_START_DECLARED |
                  COUNT_COMPLETE_DECLARED | ITEM_REQUEST | ITEM_READBACK |
                  HANDOVER_START | HANDOVER_ACCEPT | EMERGENCY_DECLARE |
                  CLOSING_DECLARE | CONCERN_RAISED | OTHER,
      entities: [ {type: ITEM_CLASS|LATERALITY|PERSON_ROLE|PROTOCOL_STEP, value, conf} ],
      asr_conf, nlu_conf,
      phi_risk_flag
    }
  ],
  room_noise_floor,
  understanding_quality: NOMINAL | DEGRADED
}
```

**Note:** `COUNT_START_DECLARED` / `COUNT_COMPLETE_DECLARED` are **speech events about human process**, not AI counts.

## 5.4 Training data

- OR-specific ASR corpora (with heavy PHI redaction pipelines)  
- Augmentation: surgical noise, saws, music, ESUs snap, multiple talkers  
- NLU intents labeled by clinical linguists  
- Multilingual packs per market  
- Contrastive training against TV medical drama speech (domain mismatch rejection)  

## 5.5 Latency

| Path | Budget |
|------|--------|
| Partial ASR for barge-in cues | 300–500 ms |
| Final segment NLU | ≤ 1.0 s after end-of-utterance |
| Emergency lexicon spotter (keyword/phrase) | ≤ 200 ms edge |

## 5.6 Failure cases

| Failure | Effect |
|---------|--------|
| Mis-hear “not closing” vs “now closing” | Phase / drift errors |
| Surgeon accent / mask muffling | Low recall |
| Music / radio | False entities |
| PHI leakage into long-term logs | Compliance incident |
| Over-confident wrong readback match | False handover validation |

## 5.7 Fallback

- Degrade to **emergency keyword spotter only**  
- Disable transcript storage; keep dialog_act if conf > high threshold else drop  
- Prompt human to use button declarations for timeout/handover/count-process  

## 5.8 Human override

- “Scrap last utterance interpretation” control  
- Entire speech intelligence off toggle per case (hard)  
- Correct dialog_act via quick pick list (audited)  

## 5.9 Medical safety constraints

- Speech must **never** directly actuate waste chute locks or sterile devices in a way that impedes care  
- Default: **no long-term raw audio retention**; features + redacted acts only unless medicolegal hold configured  
- Not a medical advice engine; no differential diagnosis speech  
- Masked speech model shall not be used for performance evaluation of staff (anti-workplace-surveillance policy default ON)  

---

# 6. MODEL M4 — ANOMALY DETECTION

## 6.1 Purpose

Identify **unexpected multi-modal patterns** relative to learned baseline for phase + procedure class. Anomalies are evidence of possible safety issues (sterile break patterns, disposal path misuse, device tamper, sudden mass disappearance without throat event, etc.)—explicitly **not** “your count is wrong by 2.”

## 6.2 Input

- Windowed feature vectors: zone occupancy embeddings, disposal event shapes, mass residuals, optical passage embeddings, acoustic embeddings, IMU shocks  
- WSE phase & procedure prior  
- Device health (to avoid sensor-fault-as-anomaly)  
- Recent acknowledged overrides  

## 6.3 Output

```
{
  anomalies: [
    {
      id,
      type: SENSOR_FAULT_SUSPECT | WORKFLOW_ODDITY | DISPOSAL_PATH_MISMATCH |
            STERILE_ZONE_CHURN | TAMPER_SUSPECT | UNKNOWN_PATTERN,
      score: 0–1,
      severity: OBSERVATION | ADVISORY | WARNING | CRITICAL,
      contributing_channels: [...],
      human_readable_hypothesis: <non-accusatory>,
      suggested_checks: [ ... ],  // process checks, not diagnoses
      correlates_with_drift_ids: [ ... ]
    }
  ]
}
```

## 6.4 Training data

- Normal case multi-modal streams (majority)  
- Injected synthetic anomalies  
- Labeled QI events (near misses) where available  
- Unsupervised / self-supervised pretraining on fleet de-identified embeddings  
- Explicit negative training: “busy but normal” high-activity intra-op  

**Forbidden target:** supervised label = discrepancy of count integer.

## 6.5 Latency

| Path | Budget |
|------|--------|
| Streaming score update | ≤ 500 ms |
| CRITICAL path (tamper, freefall) | ≤ 100 ms (may be mostly rule+IMU at edge) |
| Batch case anomaly digest | End of case |

## 6.6 Failure cases

| Failure | Effect |
|---------|--------|
| Sensor fault masquerades as workflow anomaly | Wild goose chase |
| New procedure type | High false positives |
| Blood on optics | Vision channel anomaly spam |
| Concept drift over months | Silent miss |

## 6.7 Fallback

- Channel ablation: drop unhealthy sensors from model  
- Revert to **rule-based anomaly sheet** (e.g., freefall, moisture, bag absent during disposal IR)  
- Widen thresholds in EMERGENCY_MODE  

## 6.8 Human override

- Mark anomaly as **expected** with reason (teaching case, equipment trial)  
- Snooze type for case  
- Cannot snooze CRITICAL device safety (moisture ingress, freefall) — only acknowledge  

## 6.9 Medical safety constraints

- Anomaly text must be **non-punitive** and **non-diagnostic**  
- Must present uncertainty  
- Must not instruct to leave foreign body or to close  
- Pair with human count procedure reminders only as protocol attestation prompts, not numeric  

---

# 7. MODEL M5 — HANDOVER VALIDATION

## 7.1 Purpose

Validate **quality and completeness of shift/relief handovers** between circulating nurses (and optionally scrub relief) against a structured handover schema (SBAR-like / hospital count-status narrative)—without computing the count.

## 7.2 Input

- Speech dialog acts spanning handover window  
- Button/structured form fields completed by outgoing/incoming nurse (human-entered state of counts, holds, specimens, implants)  
- WSE flags (`SHIFT_HANDOVER_ACTIVE`)  
- Open WARNING/CRITICAL items unresolved  
- Protocol nodes pending  
- Device health summary  
- Duration of handover  

## 7.3 Output

```
{
  handover_id,
  completeness_score: 0–1,          // OBSERVATION
  missing_elements: [ "specimen status", "open advisories review", ... ],
  readback_alignment: ALIGNED | PARTIAL | CONFLICT | UNKNOWN,
  conflicts: [
     { topic, outgoing_claim, incoming_claim, conf }  // claims are human statements
  ],
  severity: ADVISORY | WARNING,
  recommendation: "Resolve conflict topics before outgoing leaves room"
}
```

**Readback alignment** compares **human-stated** items and statuses, not AI-invented totals.

## 7.4 Training data

- Recorded/structured handovers with expert completeness labels  
- Simulated conflict dialogues  
- Negative examples: rushed handovers, overlapping speech  

## 7.5 Latency

- Interactive during handover: element checklist update ≤ 1 s  
- Final validation seal: ≤ 2 s after both parties declare complete  

## 7.6 Failure cases

| Failure | Effect |
|---------|--------|
| Speech miss of critical phrase | False incomplete |
| Both nurses confirm wrong shared belief | False ALIGNED (shared falsehood) |
| Noisy room | UNKNOWN overuse |

## 7.7 Fallback

- Structured form only (speech off)  
- Force dual attestation buttons without ML scoring  
- Mark handover `VALIDATION_UNAVAILABLE` but allow care continuity  

## 7.8 Human override

- Charge nurse can accept incomplete handover with **elevated risk acknowledgment**  
- Either party can reject handover → remains OPEN  

## 7.9 Medical safety constraints

- System **cannot lock nurses out of the room**  
- Cannot auto-transfer legal responsibility  
- Shared falsehood problem: mitigate by attaching **sensor evidence timeline** for human review during handover, not by AI asserting numbers  
- Minimum mandatory human fields defined by hospital policy, not by model whim  

---

# 8. MODEL M6 — EMERGENCY WORKFLOW ADAPTATION

## 8.1 Purpose

When emergency is declared or detected with high confidence, **reconfigure intelligence behavior**: suppress nuisance advisories, elevate life-critical protocol nodes, retune anomaly thresholds, switch speech to emergency lexicon, extend battery/performance profiles via hardware control plane requests—while preserving future auditability.

## 8.2 Input

- Explicit human emergency declare (button / speech code)  
- Proxy signals: mass transfusion pathway flags from EHR (if integrated), sudden phase jump, crash cart badge, multiple CRITICAL anomalies  
- WSE  
- Hospital emergency profiles (trauma laparotomy, malignant hyperthermia, fire, code blue)  

## 8.3 Output

```
{
  emergency_profile: <enum> | NONE,
  confidence,
  source: HUMAN | AI_SUGGESTED | COMBINED,
  active_adaptations: [
    "suppress_soft_drift",
    "elevate_timeout_reentry_after_stabilize",
    "anomaly_threshold_widen",
    "speech_emergency_lexicon",
    "audit_high_rate_recording"
  ],
  requires_human_confirm_if_AI_suggested: true/false,
  expires_on: human_clear | timer | phase
}
```

## 8.4 Training data

- Rare event datasets; heavy simulation  
- MIMIC-style timing is insufficient alone — use OR emergency drills, in-situ sim centers  
- Expert policy tables (primary), ML secondary for detection only  

## 8.5 Latency

- Human declare → adaptations applied ≤ 250 ms  
- AI-suggested emergency → ADVISORY prompt ≤ 1 s; **no silent full profile** without policy exception  

## 8.6 Failure cases

| Failure | Effect |
|---------|--------|
| False emergency profile | Over-suppression of useful alerts |
| Missed emergency | Alert spam during crisis |
| Failure to exit emergency mode | Long-term under-alerting |
| Wrong profile (fire vs hemorrhage) | Mis-prioritized prompts |

## 8.7 Fallback

- Human button always wins  
- If model crashes, last declared profile persists with banner `ADAPTATION_STALE`  
- Hard timer reminds to re-evaluate mode every N minutes  

## 8.8 Human override

- Declare / clear / switch profile anytime  
- Lock out AI suggestion for rest of case  

## 8.9 Medical safety constraints

- **AI cannot declare surgical emergency unilaterally as fact** — only suggest  
- Suppressions must never include loss of device hazard alarms (moisture, freefall, battery critical)  
- Post-emergency, force **protocol re-entry advisories** (e.g., re-timeout, count process attestation) as WARNING, still non-numeric  
- High-rate audit capture enabled to protect patients and staff legally  

---

# 9. MODEL M7 — AUDIT TIMELINE GENERATION

## 9.1 Purpose

Produce a **human-readable, chronologically ordered, evidence-linked timeline** of the case for QI, M&M, accreditation, and medicolegal review. Narrative is explanatory, not verdictive.

## 9.2 Input

- All persistent events, model outputs with severities, human overrides, phase history  
- Speech dialog acts (redacted)  
- Device health log  
- Handover records  
- Protocol versions in force  
- Hospital narrative template  

## 9.3 Output

```
{
  case_id,
  timeline: [
    {
      ts, 
      category: PHASE | PROTOCOL | ANOMALY | SPEECH_ACT | HANDOVER | DEVICE | HUMAN_OVERRIDE | EMERGENCY,
      title,
      narrative_sentence,
      evidence_links: [event_ids],
      severity_at_time,
      actors_roles,
      confidence
    }
  ],
  abstract_summary: <paragraph>,
  open_items_at_close: [ ... ],
  generation_model_version,
  human_edit_log: [ ... ]
}
```

Label: **OBSERVATION** document; human-editable under audit trail.

## 9.4 Training data

- Expert-written case narratives paired with raw timelines  
- Style guides from risk management  
- RLHF / preference learning with **clinical risk managers** (not general crowd)  
- Red-team for hallucinated events  

## 9.5 Latency

| Product | Budget |
|---------|--------|
| Live “tail” timeline (last 5 min) | ≤ 2 s refresh |
| Full case draft | ≤ 60 s after patient out |
| Export package (PDF/CDA structure — format not software here) | ≤ 3 min |

## 9.6 Failure cases

| Failure | Effect |
|---------|--------|
| Hallucinated event not in evidence_links | Legal hazard |
| Omitted CRITICAL | Incomplete record |
| Biased language blaming nurse | HR harm |
| PHI in narrative | Breach |

## 9.7 Fallback

- **Evidence-list mode only** (bulleted raw events, no NLG prose)  
- Template fill-in-the-blanks with only high-confidence structured fields  

## 9.8 Human override

- Risk manager / circulator edits narrative; every edit diffs retained  
- “Regenerate section” with instructions  
- Freeze final for legal hold  

## 9.9 Medical safety constraints

- **Every narrative sentence must link evidence IDs** or be marked `HUMAN_SUPPLIED`  
- Ban unsupported causal language (“because nurse failed”)  
- Default neutral voice  
- Not admissible as sole expert testimony; labeled “decision support reconstruction”  
- Retention per hospital legal schedule  

---

# 10. MODEL M8 — RISK PREDICTION

## 10.1 Purpose

Estimate **forward-looking risk scores** for defined safety endpoints to enable proactive human checks—not autonomous intervention.

### Endpoint examples (configurable)

- Risk of protocol-critical skip in next K minutes  
- Risk of chaotic handover if shift change occurs now  
- Risk of documentation gap at close  
- Risk of sensor-degraded blind spot impacting evidence quality  
- Risk of emergency conversion (very low base rate — extreme calibration care)  
- **Not:** “probability retained sponge = X” as a standalone diagnostic claim without extreme validation; if hospital enables an RSI-related endpoint, it must be framed as **risk of unresolved process gaps associated historically with RSI**, never as detection of a retained item inside the patient  

## 10.2 Input

- Features from WSE, drift history, anomaly rates, handover quality, emergency flags, procedure class, case duration percentile, staffing stability, device health  
- Population priors from fleet (de-identified)  

## 10.3 Output

```
{
  risks: [
    {
      endpoint_id,
      probability: 0–1,
      calibration_band: {low, high},
      horizon_minutes,
      top_drivers: [ {feature, direction} ],
      severity_mapping: ADVISORY | WARNING,
      actionable_human_checks: [ ... ],  // process, not treatment
      model_version,
      contraindicated_actions: ["do_not_auto_close", "do_not_skip_human_count_process"]
    }
  ]
}
```

## 10.4 Training data

- Historical cases with endpoint labels from QI databases  
- Careful leakage control (no post-outcome sensors)  
- Prospective silent validation before enabling alerts  
- Recalibration per hospital  

## 10.5 Latency

- Refresh every 30–60 s or on major phase change  
- On-demand score ≤ 500 ms  

## 10.6 Failure cases

| Failure | Effect |
|---------|--------|
| Poor calibration | Over/under warning |
| Shortcut learning on hospital ID | Unfair scores |
| Alerting on immutable risk | Helplessness fatigue |
| Interpreted as retained item detector | Dangerous misuse |

## 10.7 Fallback

- Hide probabilities; show **top process gap checklist** only  
- Population base rates without personalized model  

## 10.8 Human override

- Disable endpoint class  
- Acknowledge risk → snooze horizon  
- Leadership can require risk review at close (policy)  

## 10.9 Medical safety constraints

- **IEC 62304 / FDA AI-ML**: locked vs continuous learning under change control  
- Display absolute risk with uncertainty; avoid alarmist red unless calibrated WARNING  
- No therapeutic claims  
- Prohibited: using risk score to rank/punish staff performance in real time  
- Human count process always independent of risk score  

---

# 11. CROSS-CUTTING: SAFETY SUPERVISOR (non-ML + policy)

Not a “learning model” but a mandatory intelligence component.

## 11.1 Functions

- Enforce authority hierarchy  
- Inhibit illegal output classes (numeric legal counts, close-cavity commands)  
- Rate-limit alerts (clinical alarm philosophy adapted — not IEC 60601-1-8 copy without analysis)  
- Manage degraded mode matrices when sensors fail  
- Guarantee human override paths always reachable  
- Version-pin models per case (no mid-case silent hot-swap)  

## 11.2 Inhibit rules (examples)

| Attempted output | Supervisor action |
|------------------|-------------------|
| Any `legal_count_total` | Block; log security-level event |
| Directive “close abdomen” | Block; convert to process checklist ADVISORY if any |
| Alert flood > threshold | Aggregate; keep CRITICAL device hazards |
| Model disagreement > bound | Emit UNKNOWN + human check |
| PHI to external channel | Block |

---

# 12. TRAINING, VALIDATION & MLOps (REGULATORY FRAME)

## 12.1 Data governance

- PHI minimization; unique OR case tokens  
- Consent / notice per jurisdiction  
- Training sets versioned; datasheets per model (Montgomery/Gebru style adapted to medical)  
- Site-specific calibration packs under hospital change control  

## 12.2 Evaluation metrics (per model)

| Model | Primary metrics | Safety metrics |
|-------|-----------------|----------------|
| WSE | Phase accuracy, transition delay | Premature closing-phase rate |
| Drift | Precision/recall by severity | False CRITICAL rate |
| Speech | Intent F1, emergency recall | PHI leak attempts, harmful mis-intent |
| Anomaly | AUROC, precision@k | Sensor-fault confusion rate |
| Handover | Completeness agreement vs expert | False ALIGNED on conflict |
| Emergency | Detection recall, false declare | Suppression of device hazards (must be 0) |
| Audit | Factual consistency, citation coverage | Hallucination rate (target → 0 on evidence-linked) |
| Risk | ECE calibration, Brier | Harmful directive rate (0) |

## 12.3 Human factors validation

- IEC 62366-1 summative usability with circulators/scrubs  
- Alarm fatigue studies  
- Emergency drill integration  

## 12.4 Continuous learning policy

Default: **locked models in field**; periodic update via regulated release.  
If local learning enabled: only non-PHI threshold calibration, audited, reversible.

---

# 13. LATENCY BUDGET SUMMARY (EDGE-CRITICAL PATH)

```
Sensor event t0
  → Ingest+normalize          ≤ 20 ms
  → WSE update                ≤ 200 ms
  → Anomaly light             ≤ 500 ms
  → Safety supervisor         ≤ 50 ms
  → Alert bus                 ≤ 50 ms
Total advisory path           ≤ ~1 s typical
Emergency keyword             ≤ 200 ms parallel
```

Soft path (speech final NLU, risk, audit): 1–60 s class.

---

# 14. FAILURE MODE GLOBAL MATRIX (INTELLIGENCE)

| ID | Mode | User-visible behavior | Clinical continuity |
|----|------|----------------------|---------------------|
| I01 | Total AI dead | Hardware LEDs only; manual workflow | Full continue |
| I02 | Speech dead | Buttons for declarations | Full continue |
| I03 | Cloud dead | Edge-only models | Full continue |
| I04 | Model disagreement | UNKNOWN + human | Full continue |
| I05 | Protocol pack missing | Drift limited | Full continue |
| I06 | Over-alert | Supervisor aggregation | Full continue |
| I07 | Under-alert | Risk silent fail flags in audit | Mitigate via human checklists |

---

# 15. HUMAN OVERRIDE GLOBAL DESIGN PRINCIPLES

1. **One-gesture silence** of non-CRITICAL advisories for T minutes during crisis  
2. **Never bury** device hazard (hardware moisture, freefall, battery)  
3. **Two-person rule** optional for clearing CRITICAL protocol gaps at close (hospital config)  
4. All overrides: who, role, time, reason code, free text, immutable log  
5. Override does not erase sensor evidence  

---

# 16. MEDICAL SAFETY CONSTRAINTS — GLOBAL CHECKLIST

| # | Constraint |
|---|------------|
| G1 | No deterministic counting by AI |
| G2 | No autonomous tissue/cavity close authorization |
| G3 | No sole-source legal count document |
| G4 | Fail open for physical care pathways |
| G5 | Fail closed for PHI exfiltration |
| G6 | Evidence linkage mandatory for generated prose |
| G7 | Alarm philosophy clinically validated |
| G8 | Emergency suppressions cannot hide device hazards |
| G9 | Staff surveillance / scoring default OFF |
| G10 | Human authority always superior |
| G11 | Models version-pinned per case |
| G12 | Degraded modes explicitly signaled |
| G13 | RSI-related outputs framed as process-gap risk, not implant detection inside patient bodies |
| G14 | Multilingual safety parity before market claim |
| G15 | Cybersecurity per IEC 81001-5-1 design controls |

---

# 17. INTER-MODEL SEQUENCE (NOMINAL CASE SLICE)

```
Patient in → WSE: PATIENT_IN
Speech: timeout script → M3 dialog acts → M2 verifies timeout node order
Incision cues → WSE: INCISION
Intra-op: M4 watches anomalies; M8 updates process-gap risk
Speech: “relief RN” → M5 handover validation session
Closing declare → WSE: CLOSING_PREP → M2 expects checklist attestations
Human performs counts (outside AI) → speech/button COUNT_COMPLETE_DECLARED
M7 builds timeline continuously
Patient out → M7 full draft; M8 final residual risks; supervisor seals model versions
```

Emergency splice:

```
Human EMERGENCY → M6 profile → M2 soft nodes suppressed → M4 thresholds widen
→ M3 emergency lexicon → M7 high-rate log → stabilize → human CLEAR
→ M2 re-entry WARNINGs for essential nodes → resume
```

---

# 18. WHAT THIS LAYER EXPLICITLY DOES NOT CONTAIN

- Deterministic sponge/instrument arithmetic engines  
- Autonomous robot control  
- Diagnostic imaging interpretation of radiographs for retained items (separate device class if ever)  
- Physician treatment recommendation engines  
- HR performance scoring dashboards driven by live AI  

---

# 19. TRACEABILITY TO HARDWARE

| Hardware channel | Primary consumers |
|------------------|-------------------|
| SST RFID zones | WSE, M4, M7, M8 |
| SST mass | WSE, M4 |
| SWC throat multi-modal | WSE, M4, M7 |
| SWC bag identity | M2 (chain), M7 |
| IMU | M4 CRITICAL, M6 proxies |
| Device health | All (gating) |
| Mics | M3, M5, M6, M7 |
| Nurse declaration controls | All (authority inputs) |

---

# 20. DOCUMENT ENDORSEMENT BLOCK

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Principal AI Systems Architect | | | |
| Clinical Safety Officer | | | |
| Regulatory Affairs (SaMD) | | | |
| Medical Officer / Surgeon advisor | | | |
| Nursing advisor (perioperative) | | | |
| Cybersecurity lead | | | |
| Quality (ISO 13485 / 62304) | | | |

---

*End of ORSP-AI-ARCH-001 Rev A — Intelligence Layer Only; No Deterministic Counting*

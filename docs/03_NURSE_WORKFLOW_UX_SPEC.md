# OPERATING ROOM SAFETY PLATFORM
## COMPLETE NURSE WORKFLOW & INTERACTION SPECIFICATION
### Document Control

| Field | Value |
|-------|-------|
| Document ID | ORSP-UX-WF-001 |
| Revision | A |
| Classification | Controlled Usability Engineering File input (IEC 62366-1) |
| Audience | Perioperative nursing leadership, human factors engineers, clinical educators, FDA human factors reviewers |
| Author role | Senior UX Designer — Operating Room Specialist |
| Prerequisites | ORSP-HW-ARCH-001 (finalized hardware); ORSP-AI-ARCH-001 (intelligence layer) |
| Scope | End-to-end circulating + scrub-adjacent nurse workflow; screen-by-screen specification. **No UI mockup images. No code. No software architecture.** |
| Primary users | Circulating RN (primary console user), Scrub person (voice + glanceable tray LEDs), Relief RN, Charge RN, SPD tech (peripheral) |

---

# 0. UX DOCTRINE FOR THE OR

## 0.1 Environment constraints

- Gloves (sterile and non-sterile), often wet  
- Eyes on field, not on glass  
- High noise, masks, rapid role switching  
- Zero tolerance for buried critical info  
- Interrupt-driven work  
- Legal weight of documentation at close  

## 0.2 Minimal cognitive load principles (mandatory on every screen)

| ID | Principle | Implementation rule |
|----|-----------|---------------------|
| CL1 | Recognition over recall | Show phase, open risks, and next expected human act without navigation |
| CL2 | One primary question per glance | Top 20% of screen answers “What do you need from me now?” |
| CL3 | Progressive disclosure | Details behind single expand; never multi-level menus mid-case |
| CL4 | Stable spatial memory | Identical chrome positions case-long; no rearranging widgets by AI |
| CL5 | Color = severity only | Color never encodes decoration or brand emotion mid-case |
| CL6 | 2-tap / 1-utterance max for frequent acts | Timeout attest, count-process declare, emergency, acknowledge |
| CL7 | Voice and touch parity for critical acts | Either channel completes the act; both audited |
| CL8 | AI is advisor chrome, not the workflow | Human procedure steps remain the spine |
| CL9 | No numeric AI counts | Screens never display AI-computed legal totals |
| CL10 | Degraded mode always visible | Persistent strip when sensors/AI limited |
| CL11 | Thumb zone for standing circulator | Primary actions lower third if tablet; mid if wall kiosk |
| CL12 | Glove-safe targets | Minimum 48×48 dp; preferred 56–64 dp; high contrast |

## 0.3 Global visual language

### Colors (clinical severity — not marketing)

| Token | Hex guidance | Meaning | Allowed uses |
|-------|--------------|---------|--------------|
| `SURFACE_BG` | #0B0F14 dark OR / #F5F7FA light | Background | Hospital theme pick; default **dark** reduces glare under OR lights |
| `SURFACE_CARD` | #161C24 / #FFFFFF | Cards | |
| `TEXT_PRIMARY` | #F3F5F7 / #101418 | Body | WCAG AAA vs surface |
| `TEXT_MUTED` | #9AA3AD / #5C6670 | Meta | Timestamps, secondary |
| `OK_GREEN` | #1F8A4C | Nominal / complete | Phase OK, attested step done |
| `ATTENTION_AMBER` | #C48A00 | Advisory / needs human look | Drift advisory, incomplete handover element |
| `WARNING_ORANGE` | #D35400 | Warning | Elevated protocol gap, risk |
| `CRITICAL_RED` | #C0392B | Critical | Emergency, device hazard, unresolved close blocker per policy |
| `INFO_BLUE` | #2F6FED | Informational selection | Neutral actions, links to evidence |
| `AI_VIOLET` | #7B6CAD | AI-origin label only | 4 px left rail on AI cards — never full-bleed red/green |
| `DISABLED` | #3A424C | Unavailable | |

**Priority hierarchy (paint order / attention):**  
CRITICAL_RED > WARNING_ORANGE > ATTENTION_AMBER > OK_GREEN > INFO_BLUE > AI_VIOLET > muted text.

### Typography

- Phase title: large sans, 28–34 pt equivalent  
- Primary prompt: 22–24 pt  
- Body: 16–18 pt  
- Meta: 13–14 pt  
- No decorative fonts; no all-caps paragraphs  

### Motion

- 150–200 ms ease for panels  
- **No** continuous bouncing  
- Critical alerts: one pulse then static (fatigue control)  
- Emergency mode: chrome border 4 px CRITICAL_RED solid, not animated strobe  

### Sound / haptic (console)

- CRITICAL: distinct 2-tone + haptic  
- WARNING: single tone  
- Advisory: haptic only optional  
- Mute path always available except uncensorable device hazards (configurable double-mute with reason)  

### Global chrome (every in-case screen)

```
┌──────────────────────────────────────────────────────────────────────────┐
│ [PHASE: name] [EMERGENCY pill if on] [DEGRADED strip if on]   ⏱ case time │
│ Patient initials • procedure short • laterality • room                   │
├──────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│                     PRIMARY CONTENT REGION                               │
│                                                                          │
├──────────────────────────────────────────────────────────────────────────┤
│ 🎤 Voice status   │  Open items (N)  │  [Emergency] [Declare ▾] [More]   │
└──────────────────────────────────────────────────────────────────────────┘
```

---

# 1. WORKFLOW MAP (END-TO-END)

```
 PATIENT ENTRY
      │
      ▼
 STERILE / ROOM SETUP
      │
      ▼
 TIMEOUT / BRIEFING
      │
      ▼
 INTRA-OP MONITORING ◄─────────────┐
      │                            │
      ├─► COUNT PROCESS (human) ───┤  (may repeat)
      │                            │
      ├─► EMERGENCY ADAPT ─────────┤
      │                            │
      └─► SHIFT CHANGE / HANDOVER ─┘
      │
      ▼
 CLOSING WINDOW
      │
      ▼
 CLOSURE / DRESSING
      │
      ▼
 PATIENT OUT / ROOM TURNOVER
      │
      ▼
 AUDIT & CASE SEAL
```

Parallel always-on: device health, anomaly advisories, risk strip, voice listening state.

---

# 2. ROLE × SURFACE MATRIX

| Surface | Circulator | Scrub | Relief | Charge | SPD |
|---------|------------|-------|--------|--------|-----|
| Wall/boom console (primary) | ●●● | glance | ●●● during handover | ● review | — |
| SST LED light pipe | glance | ●● | — | — | — |
| SWC LED + aperture | ●● | toss feedback glance | ● | — | — |
| Handheld tablet (optional) | ●● mobile | — | ●● | ● | — |
| SPD reprocessing kiosk | — | — | — | — | ●●● |

●●● primary  ●● frequent  ● occasional

---

# 3. GLOBAL INTERACTIONS

## 3.1 Touch interactions (standard patterns)

| Pattern | Gesture | Use |
|---------|---------|-----|
| Primary act | Single tap large button | Attest, acknowledge, declare |
| Confirm destructive / legal | Tap → hold 0.8 s OR two-step confirm | Seal case, clear emergency, accept incomplete handover |
| Expand evidence | Tap AI card | Timeline snippet, sensor channels |
| Snooze advisory | Swipe right on card (with undo 5 s) | Non-critical only |
| List scroll | Vertical swipe | Open items, timeline |
| No pinch-zoom required for core tasks | — | Reduces glove friction |
| Glove palm rejection | Hardware + large targets | Prevent accidental hits |

## 3.2 Voice interactions (standard patterns)

| Pattern | Example phrases (lexicon configurable) | System behavior |
|---------|----------------------------------------|-----------------|
| Wake (optional) | “Console” / always-on in case mode if policy | Listening pill turns INFO_BLUE |
| Phase / process declare | “Starting timeout”, “Closing count starting”, “Count complete” | Creates **human declaration** event; does not compute counts |
| Acknowledge | “Acknowledged”, “Got it” | Clears focused WARNING if policy allows voice ack |
| Emergency | “Emergency protocol”, hospital code terms | Opens emergency confirm (unless panic-config one-shot) |
| Handover | “Handover starting”, “I accept handover” | Opens M5 flow |
| Correction | “Scrap that”, “Cancel last” | Voids last voice interpretation |
| Help | “What do you need” | Reads primary prompt aloud (short) |

**Voice rules:**  
- Always show **what was heard** in a 2-line caption for 4 seconds  
- Confidence low → force touch confirm  
- No voice control of electrosurgery, table, or anesthesia devices  

## 3.3 Alert behavior

| Severity | Banner | Blocks workflow? | Ack required | Sound |
|----------|--------|------------------|--------------|-------|
| OBSERVATION | None / inline | No | No | No |
| ADVISORY | Amber thin | No | Optional | Haptic optional |
| WARNING | Orange bar | No | Yes before case seal if still open | Tone |
| CRITICAL | Red full-width | No physical block; **visual insistence** | Yes; dual ack optional at close | 2-tone |

---

# 4. SCREEN SPECIFICATIONS BY PHASE

---

## SCREEN S0 — PRE-CASE DOCK / LOGIN

### Purpose
Identify user, room, verify device health before patient entry.

### Displayed information
- User role pick: Circulator / Relief / Charge / Read-only QI  
- Badge tap or secure hospital SSO status  
- Room ID, scheduled case list (time, procedure, surgeon, laterality)  
- Hardware health cards: SST, SWC, Hub — OK_GREEN / ATTENTION / CRITICAL  
- Battery %, sterile plate ID matched / not matched  
- Protocol pack version  
- AI pack version (pinned)  

### Buttons
- `Select case`  
- `Start room ready`  
- `Run hardware check`  
- `Open SPD plate status`  
- `Switch user`  

### Alerts
- CRITICAL if moisture tape wet, battery < threshold, plate ID mismatch  
- AMBER if AI cloud unreachable (edge-only mode)  

### Colors
- Dark clinical chrome; health using severity tokens only  

### Priority hierarchy
1. Device not ready (CRITICAL)  
2. Case selection  
3. User identity  

### Touch
- Large case rows; swipe for more schedule  
- Hardware check = one tap → animated progress with plain language  

### Voice
- “Select case room three knee” if schedule ASR enabled; else touch preferred  

### Cognitive load
- No training content here; only readiness gate  
- Single path: identity → case → health → continue  

---

## SCREEN S1 — PATIENT ENTRY

### Purpose
Confirm correct patient/procedure context; mark patient-in; capture implants/allergies flags relevant to RFID power profile (hardware profile only).

### Displayed information
- Patient identifier per hospital policy (e.g., initials + MRN last4 + DOB — **display policy hospital-controlled**)  
- Procedure, laterality big type  
- Allergy / implant / airborne banners if fed from EHR  
- Consent/timeout not yet done checklist (process, not AI count)  
- Primary prompt: **“Confirm patient and procedure, then mark Patient In.”**  

### Buttons
- `Confirm context` (primary INFO_BLUE → turns OK_GREEN when done)  
- `Patient in` (primary; enabled after confirm)  
- `Wrong case` (escape)  
- `Request chart refresh`  
- `RFID low-power profile` toggle if implant flag (with explanation)  

### Alerts
- Laterality mismatch vs schedule → WARNING  
- Chart stale > N min → AMBER  

### Colors
- Laterality emphasized with text + icon, not color alone (color-blind safe)  

### Priority hierarchy
1. Wrong-patient / wrong-side prevention  
2. Patient-in timestamp  
3. Secondary flags  

### Touch
- Confirm context requires deliberate tap on summary card + confirm  
- Patient-in two-step first case of day optional  

### Voice
- “Confirm context”, “Patient in” with caption confirm  

### Cognitive load
- One screen; no settings  
- Chart data read-only  

---

## SCREEN S2 — SETUP (STERILE FIELD + DEVICES)

### Purpose
Guide circulator through room/device setup while scrub prepares field; bind sterile plate; arm SWC liner; declare setup complete.

### Displayed information
- Setup checklist (hospital template), e.g.:  
  - SST plate seated + drape kit  
  - SWC liner RFID present  
  - Waste chute flap OK  
  - Mayo position note  
  - Count sheets / whiteboard ready (**human tools**)  
  - Specimens containers  
  - Electrosurgery / suction present (manual check)  
- Live device glance: tray LED interpreted as text “Tray Ready”  
- AI OBSERVATION: setup churn detected / idle  
- Primary prompt: **“Complete setup checks. Scrub may request items normally.”**  

### Buttons
- Checklist items as large toggle chips (tap to attest)  
- `Plate bind`  
- `Liner bind`  
- `Setup complete` (primary; validates minimum required chips)  
- `Skip item…` (reason code required → AMBER annotation)  
- `Call SPD` (optional)  

### Alerts
- Plate/sensor mismatch CRITICAL  
- Liner absent when SWC powered WARNING  
- AI advisory if setup declared but tray never disturbed (possible false complete)  

### Colors
- Incomplete chips: neutral outline  
- Complete: OK_GREEN check  
- Skipped: AMBER with reason icon  

### Priority hierarchy
1. Safety binds (plate, liner)  
2. Mandatory checklist  
3. Optional convenience  

### Touch
- Entire chip row tappable  
- No drag-and-drop  

### Voice
- “Liner bound”, “Setup complete”  
- Scrub voice item requests appear as **read-only ticker** for circulator (“Scrub requested: Metz”) — not inventory AI count  

### Cognitive load
- Max 7(+2) visible mandatory items; rest under `More setup`  
- Parallel work: checklist does not block item fetching  

---

## SCREEN S3 — TIMEOUT / BRIEFING

### Purpose
Support WHO-style / hospital timeout as a **human-led** ritual with attestation and drift detection if incision evidence appears early.

### Displayed information
- Timeout script steps (configurable list)  
- Participants present (if badges) / manual role checks  
- Laterality + procedure repeat-back field (human typed or voice captured as text)  
- Fire risk / antibiotic / imaging checklist elements as hospital requires  
- Primary prompt: **“Lead timeout. Attest each section. Surgery must not rely on AI to complete timeout.”**  
- AI: speech dialog acts showing which sections were heard (AI_VIOLET rail)  

### Buttons
- Per-section `Attest`  
- `Mark timeout complete` (primary)  
- `Pause timeout`  
- `Add concern` (opens free text + severity)  
- `Display script full screen` for team visibility  

### Alerts
- Incision-like sensor pattern before timeout complete → CRITICAL_RED protocol drift  
- Missing role → WARNING  
- Low speech understanding → AMBER “use touch attest”  

### Colors
- Incomplete section: white/neutral  
- Attested: OK_GREEN  
- Active section: INFO_BLUE left bar  

### Priority hierarchy
1. Prevent silent skip of timeout  
2. Capture concerns  
3. Speech assist  

### Touch
- Big section cards; attest target bottom of each  
- Full screen mode hides AI cards to reduce distraction during ritual  

### Voice
- Team may speak script naturally; system maps dialog acts  
- Circulator still taps `Mark timeout complete` (human authority seal)  

### Cognitive load
- Full-screen ritual mode default  
- AI hypotheses collapsed unless mismatch  

---

## SCREEN S4 — INTRA-OP HOME (MONITORING)

### Purpose
Default screen during surgery: situational awareness with minimal distraction; rapid access to count-process, emergency, handover.

### Displayed information
- **Primary prompt band** (one sentence): e.g., “Monitoring — no action required” / “Advisory: disposal path anomaly — review when able”  
- Phase name + duration in phase  
- Open items count badge  
- Compact risk strip (M8): top 1–2 process risks as short text, not percentages by default (percent under expand)  
- Latest 3 events (disposal evidence, declarations)  
- Staff present icons  
- Device health dots  
- AI cards only if ADVISORY+  

### Buttons
- `Count process` (large)  
- `Emergency` (CRITICAL styled, guarded)  
- `Handover`  
- `Declare ▾` (phase, concern, specimen, hold)  
- `Open items`  
- `Timeline`  
- `Silence advisories 5 min` (emergency-friendly)  

### Alerts
- Inline stack max 3; overflow to Open items  
- Device CRITICAL sticky top  

### Colors
- Calm dark surface when nominal  
- Chrome border only if EMERGENCY or CRITICAL open  

### Priority hierarchy
1. Device hazards  
2. CRITICAL protocol  
3. Primary prompt  
4. Quick actions  
5. AI narrative  

### Touch
- One-thumb quick actions  
- Pull-down for timeline peek  

### Voice
- Always-on listening optional indicator  
- “Start count process”, “Emergency”, “Open items”  

### Cognitive load
- **Empty calm is success** — do not invent content  
- No charts, no bouncing live graphs by default  
- Percentages hidden unless user expands risk  

---

## SCREEN S5 — COUNT PROCESS (HUMAN-LED)

### Purpose
Support the nurse’s **mandated count procedure** without the AI performing deterministic counting. The screen is a **process scaffold + evidence mirror**.

### Displayed information
- Count type: Initial / Intra / Closing / Final (human-selected)  
- Participants: scrub + circulator attestation slots  
- Hospital count sequence checklist (sponges, sharps, instruments, misc.) as **process steps**, each step: Not started / In progress / Nurse-attested complete  
- **Evidence mirror panel** (AI_VIOLET): recent disposal events, tray zone churn summary as qualitative (“high churn”, “idle”), speech heard (“count complete” phrase) — **explicit banner: “Evidence only — not a legal count”**  
- Whiteboard / sheet reminder: “Record numbers on hospital count record”  
- Primary prompt: **“Perform count per policy. Record totals on official count sheet. Attest each category when you and scrub agree.”**  

### Buttons
- Select count type  
- Per category: `Start` / `Attest complete` / `Cannot complete` (reason)  
- `Add interruption`  
- `Request pause in timeline`  
- `Display evidence full`  
- `End count process` (requires all mandatory categories attested or escalated)  
- `Surgeon notified` checkbox if discrepancy process per policy (human workflow)  

### Alerts
- AI MUST NOT show “missing 2 sponges”  
- AI MAY show WARNING: “Closing phase active but count process not attested”  
- AI MAY show ADVISORY: “Disposal events since last count process: review evidence”  
- If hospital discrepancy protocol invoked by nurse → switch to S5b  

### Colors
- Category attested OK_GREEN  
- In progress INFO_BLUE  
- Cannot complete WARNING_ORANGE  
- Evidence panel always AI_VIOLET rail + watermark “NON-AUTHORITATIVE”  

### Priority hierarchy
1. Human attestation state  
2. Policy discrepancy path access  
3. Evidence mirror  
4. Nice-to-know sensor health  

### Touch
- Category cards large; attest is two-person if policy: circulator taps, scrub confirms on same screen or voice “Scrub agrees”  

### Voice
- “Starting closing count”, “Sponges complete”, “Scrub agrees”, “Count process complete”  
- Captions show interpretation; wrong → “Scrap that”  

### Cognitive load
- Official numbers live on **existing hospital sheet/EMR count module** — this screen does not replace it  
- No calculator  
- No AI suggested totals  
- Maximum clarity that responsibility remains human  

---

## SCREEN S5b — DISCREPANCY / RESOLUTION PROCESS (HUMAN-LED)

### Purpose
When the **nurse** declares a count discrepancy (human judgment), scaffold hospital resolution steps.

### Displayed information
- Human-entered discrepancy description (category level, not AI math)  
- Policy step list: recount, search field, search trash, imaging notify, etc.  
- Evidence timeline filtered to category window  
- Persons notified log  
- Primary prompt: **“Follow hospital discrepancy protocol. Document each step.”**  

### Buttons
- `Mark step done`  
- `Notify surgeon` / `Notify charge`  
- `Request imaging` (order message to hospital workflow — not diagnostic AI)  
- `Resolved` / `Unresolved escalate`  
- `Attach note`  

### Alerts
- Unresolved at skin closure attempt → CRITICAL sticky  

### Colors
- CRITICAL chrome while open  

### Priority hierarchy
1. Patient safety resolution steps  
2. Communication  
3. Documentation  

### Touch / Voice
- Step attest large  
- Voice “Surgeon notified”  

### Cognitive load
- Linear checklist; no branching AI recommendations beyond hospital template  

---

## SCREEN S6 — EMERGENCY WORKFLOW

### Purpose
One-tap entry into emergency profiles; suppress nuisance; keep hazards; maximize audit.

### Displayed information
- Profile chips: Hemorrhage / Trauma conversion / Code / Fire / MH / Other  
- Source: Human declared vs AI suggested (AI suggestion requires confirm)  
- Active adaptations list (plain language): “Soft advisories suppressed”, “Emergency speech lexicon on”  
- Uncensorable hazards still listed  
- Primary prompt: **“Manage patient. Console is in Emergency Mode. Clear when stable.”**  
- Elapsed in emergency  

### Buttons
- Profile select  
- `Confirm emergency` (hold 0.8 s)  
- `Clear emergency` (hold + reason)  
- `Re-entry checklist` (post clear)  
- `Silence soft alerts` (default on in this mode)  
- `Still show device hazards` (locked on)  

### Alerts
- Only CRITICAL device + human-pinned  
- AI suggested emergency = AMBER modal, not auto red chrome  

### Colors
- 4 px CRITICAL_RED border entire chrome  
- Buttons high contrast  

### Priority hierarchy
1. Clinical care (minimize UI demands)  
2. Profile accuracy  
3. Audit capture (automatic)  

### Touch
- Giant targets  
- Confirm hold to reduce accidental panic hit from hip  

### Voice
- Code lexicon  
- “Clear emergency” requires touch confirm always  

### Cognitive load
- **Remove** risk percentages, educational text, non-essential AI cards  
- Single column  

---

## SCREEN S7 — SHIFT CHANGE / HANDOVER

### Purpose
Structure outgoing → incoming circulator handover with validation (M5), evidence review, dual attestation.

### Displayed information
- Outgoing nurse identity + time on case  
- Incoming nurse identity  
- Structured sections (hospital SBAR + count-status **as narrated by humans**):  
  - Patient/procedure  
  - Phase & plan  
  - Human count record status (fields the nurse fills: “initial complete”, “closing pending”, etc. — **typed/spoken status, not AI totals**)  
  - Specimens  
  - Holds / implants  
  - Open WARNING/CRITICAL items  
  - Equipment issues  
- Readback alignment indicator: ALIGNED / PARTIAL / CONFLICT / UNKNOWN  
- Conflicts list with both claims  
- Primary prompt: **“Brief incoming RN. Resolve conflicts. Both attest to accept.”**  

### Buttons
- Section complete toggles  
- `Play evidence summary` (audio 30–60 s generated — factual)  
- `Flag conflict resolved`  
- `Outgoing sign-out`  
- `Incoming accept` (enabled when policy minimum met OR charge override)  
- `Charge accept incomplete`  
- `Cancel handover`  

### Alerts
- CONFLICT → WARNING_ORANGE section  
- Open CRITICAL → cannot complete without acknowledge path  
- UNKNOWN speech quality → prompt to use form fields  

### Colors
- Section complete OK_GREEN  
- Conflict orange border  
- AI validation rail violet  

### Priority hierarchy
1. Critical open items visibility  
2. Conflicts  
3. Completeness niceties  

### Touch
- Two-user sequence: system prompts “Incoming PIN/badge” before accept  
- Scroll sections as accordion (one open)  

### Voice
- “Handover starting”, section dictation into notes  
- “I accept handover” from incoming → still needs badge confirm  

### Cognitive load
- Accordion reduces wall of text  
- Auto-pull open advisories so outgoing cannot forget  
- No simultaneous editing wars — turn indicator  

---

## SCREEN S8 — CLOSING WINDOW

### Purpose
Heighten attention as case enters closing; ensure count processes and protocol nodes addressed before cavity/skin closure progresses — still non-deterministic on counts.

### Displayed information
- Phase: CLOSING_PREP / CAVITY_CLOSURE_WINDOW / SKIN_CLOSURE  
- Closing checklist (hospital): count processes attested, instruments addressed per policy, specimens, drains, etc.  
- Open discrepancies banner  
- Risk strip: process-gap risk at close  
- Evidence mirror condensed  
- Primary prompt: **“Closing window. Complete required attestations. Official counts remain on count record.”**  

### Buttons
- `Launch closing count process` → S5  
- `Attest checklist item`  
- `Escalate open item`  
- `Surgeon pause request` (documents communication)  
- `Enter skin closure phase` (human declare)  

### Alerts
- Missing mandatory attestation → WARNING then CRITICAL per policy timers  
- AI never says “safe to close”  

### Colors
- Elevated use of AMBER/ORANGE until checklist clear  
- No green “safe” full screen ever  

### Priority hierarchy
1. Unresolved discrepancy  
2. Mandatory attestations  
3. Secondary docs  

### Touch / Voice
- Same as S5 patterns  
- Phrase “safe to close” if heard → system responds with caption: “AI cannot confirm safety to close — use hospital checklist” (safety copy)  

### Cognitive load
- Short checklist  
- Resist additional AI essays  

---

## SCREEN S9 — CLOSURE / DRESSING / PATIENT OUT

### Purpose
Wind down clinical UI; capture final declarations; prepare room turnover.

### Displayed information
- Final checklist: dressings, drains, family notify (if nursing task), belongings  
- Final count process attestation state (human)  
- Device undock reminders  
- Primary prompt: **“Finish closing tasks. Mark patient out when leaving room.”**  

### Buttons
- Final checklist toggles  
- `Patient out`  
- `Start turnover`  
- `Hold case open` (complication)  
- `Go to audit draft`  

### Alerts
- Unresolved CRITICAL at patient out attempt → block **digital seal**, not physical door; require charge override reason  

### Colors
- Return toward calm green only when mandatory digital items clear  

### Priority hierarchy
1. Unresolved safeties  
2. Patient out timestamp  
3. Turnover  

### Touch / Voice
- “Patient out” with confirm  

### Cognitive load
- Short  

---

## SCREEN S10 — ROOM TURNOVER

### Purpose
Reset devices for next case; infection control steps; battery swap.

### Displayed information
- Turnover checklist: trash liner remove, SST wipe, plate to SPD, battery swap, drape kit restock  
- Hardware ready state for next case  
- Next scheduled case peek  
- Primary prompt: **“Turn over room. Send plates to SPD.”**  

### Buttons
- Checklist toggles  
- `Release room`  
- `Chain to next case`  
- `Report device issue`  

### Alerts
- Moisture after wipe CRITICAL  
- Battery not seated AMBER  

### Colors
- Neutral utilitarian  

### Priority hierarchy
1. Contaminated path handling  
2. Device readiness  
3. Speed  

### Touch / Voice
- Fast chip toggles  
- Minimal voice  

### Cognitive load
- Designed for fatigue at shift end — very large chips, few words  

---

## SCREEN S11 — AUDIT TIMELINE & CASE SEAL

### Purpose
Review AI-generated timeline (M7), human-edit, seal case record for QI/legal.

### Displayed information
- Abstract summary paragraph  
- Scrollable timeline (category icons + sentences + evidence link chips)  
- Open items at close  
- Model versions pinned  
- Human edit log  
- Watermark: “Decision support reconstruction — not sole legal count record”  
- Primary prompt: **“Review timeline. Edit errors. Seal when accurate.”**  

### Buttons
- `Edit entry`  
- `Add human note`  
- `Remove AI entry` (only if uncited or marked erroneous; evidence remains in raw log)  
- `Regenerate section`  
- `Export packet`  
- `Seal case` (hold confirm)  
- `Legal hold`  

### Alerts
- Uncited AI sentence → AMBER must fix before seal if policy  
- Hallucination suspect flag from supervisor  

### Colors
- AI entries violet rail  
- Human entries INFO_BLUE rail  
- Edits show strike/diff amber  

### Priority hierarchy
1. Factual integrity  
2. Seal  
3. Export  

### Touch
- Timeline scrubber  
- Tap evidence chip → raw event viewer (read-only)  

### Voice
- Optional “add note” dictation  
- No voice seal  

### Cognitive load
- Start collapsed abstract + “problems only” filter default ON  
- Full timeline opt-in  

---

# 5. CROSS-CUTTING MICRO-FLOWS

## 5.1 Open Items drawer

**Purpose:** Single place for all unfinished acknowledgments.  
**Content:** Sorted by severity then time.  
**Actions:** Ack, Snooze, Escalate, Open source screen.  
**Voice:** “Read open items” → top 3 spoken.

## 5.2 Degraded mode strip

Persistent AMBER/CRITICAL strip:  
“Sensing degraded — tray RFID zone B offline. Manual workflow unchanged.”  
Tap → details and estimated impact on evidence (not on legal count).

## 5.3 Concern raised

Any phase: `Add concern` → severity + free text + optional photo (non-sterile phone policy hospital).  
Appears in handover and audit automatically.

## 5.4 Specimen path

Declare specimen → label prompt → chain timestamps.  
AI drift if specimen declared but never leaves room logistics (hospital config).

## 5.5 Silence / Do not disturb

- Soft advisories only  
- Hard stop after 5/10/15 min with re-alert  
- Never silences moisture, freefall, battery critical, legal seal blockers  

---

# 6. SCRUB PERSON EXPERIENCE (NON-CONSOLE)

Scrub rarely touches glass.

| Signal | Meaning |
|--------|---------|
| SST LED Green | Tray nominal |
| SST LED Amber | Look to circulator / zone issue |
| SST LED Red | Fault or sterile barrier warning — do not ignore |
| SWC soft click + LED flash | Disposal event registered (evidence) |
| Circulator call-out | Unchanged human practice |

Voice from scrub: item requests, count agree phrases — captured for circulator ticker and handover.

---

# 7. ALERT COPY DECK (EXAMPLES — NON-ACCUSATORY)

| Situation | Copy | Severity |
|-----------|------|----------|
| Timeout incomplete, incision cues | “Incision-related activity detected before timeout attestation. Confirm team status.” | CRITICAL |
| Closing without count process | “Closing phase active. Closing count process not yet attested.” | WARNING |
| Disposal anomaly | “Disposal event did not match expected multi-sensor pattern. Review when able.” | ADVISORY |
| Handover conflict | “Outgoing and incoming statements differ on specimen status.” | WARNING |
| AI offline | “Advanced advisories offline. Continue standard nursing procedure.” | AMBER strip |
| Emergency AI suggest | “System suggests reviewing Emergency profile: Hemorrhage. Confirm or dismiss.” | ADVISORY |
| Never used | “Count is incorrect” / “2 sponges missing” / “Safe to close” | FORBIDDEN |

---

# 8. PHASE × SCREEN ROUTING TABLE

| WSE phase | Default screen | Allowed rapid jumps |
|-----------|----------------|---------------------|
| PRE_OP_ROOM_READY | S0/S2 | S1 |
| PATIENT_IN | S1 → S2 | S3 |
| STERILE_SETUP | S2 | S3, S4 |
| TIME_OUT | S3 | S4 |
| INCISION / INTRA_OP_* | S4 | S5, S6, S7 |
| COUNT_PAUSE | S5 | S4 |
| EMERGENCY_MODE | S6 | S4 (view) |
| SHIFT_HANDOVER_ACTIVE | S7 | S4 |
| CLOSING_* | S8 | S5, S5b, S6 |
| DRESSING / PATIENT_OUT | S9 | S11 |
| ROOM_TURNOVER | S10 | S0 |
| Case end | S11 | Export |

Human can always jump via `More` but defaults reduce hunting.

---

# 9. ACCESSIBILITY & INCLUSIVE DESIGN

- Color never sole channel (icons + text)  
- Screen reader labels on all controls (for docking station use / low vision circulators)  
- Left-hand / right-hand lower action bar flip  
- Language toggle mid-case for secondary language staff (limited lexicon)  
- Hearing: visual captions for all voice recognitions  
- One-glove mode: increase target size profile  

---

# 10. FATIGUE & NIGHT CONSIDERATIONS

- Default dark theme  
- Reduce blue late shift option  
- “Quiet hours” sound profile for nighttime ORs with stronger visual CRITICAL  
- End-of-case turnover chips oversized  

---

# 11. TRAINING MODE vs LIVE MODE

| | Training | Live |
|--|----------|------|
| Banner | MAGENTA “SIMULATION — NOT PATIENT” | None |
| Audit seal | Marked sim | Legal path |
| Emergency sound | Optional muted | Full |
| Data | Isolated | Production PHI controls |

---

# 12. METRICS FOR UX VALIDATION (SUMMATIVE HF)

- Time to mark patient in (novice/expert)  
- Time to complete timeout attestations  
- Error rate: accidental emergency  
- Time to dual-attest handover  
- % of CRITICAL correctly acknowledged within 30 s  
- NASA-TLX / SURG-TLX deltas vs baseline without system  
- Forbidden content probe: users must not believe AI shows legal counts (comprehension test)  
- Emergency drill: ability to silence soft alerts in < 2 s  

---

# 13. COPY & LANGUAGE PRINCIPLES

- Active voice, short sentences  
- “You” / role-based prompts  
- No blame  
- No dark patterns forcing AI agreement  
- Reading level ~ grade 7–8 for alerts  
- Bilingual packaging before claim  

---

# 14. WHAT THE NURSE NEVER HAS TO DO

- Mentally fuse raw RFID hex tags  
- Trust AI totals  
- Navigate more than one level deep mid-emergency  
- Reboot hub to silence an advisory  
- Remember model versions (shown at seal automatically)  

---

# 15. END-TO-END SCENARIO NARRATIVE (NOMINAL)

1. Circulator badges in on **S0**, selects case, all devices green →  
2. **S1** confirms left knee arthroplasty, patient in →  
3. **S2** binds plate & liner, setup complete while scrub drapes →  
4. **S3** full-screen timeout; speech assists; human seals timeout →  
5. **S4** calm monitoring; occasional disposal evidence ticks →  
6. Mid-case relief: **S7** handover; one conflict on specimen resolved; dual attest →  
7. Closing: **S8** prompts closing count process → **S5** human count with evidence mirror; attest categories; numbers on hospital sheet →  
8. **S9** patient out → **S10** turnover → **S11** review timeline, seal.

## Emergency variant splice

At step 5: massive bleed → voice/touch **S6** hemorrhage profile → soft alerts die → device hazards remain → stabilize → clear emergency → **S8/S5** re-entry WARNINGs for count process & re-timeout per policy → continue.

---

# 16. DOCUMENT ENDORSEMENT BLOCK

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Senior UX Designer (OR) | | | |
| Human Factors lead (IEC 62366) | | | |
| Perioperative Nursing Director | | | |
| Circulating RN super-user | | | |
| Scrub tech advisor | | | |
| Clinical Safety Officer | | | |
| Quality | | | |

---

*End of ORSP-UX-WF-001 Rev A — Complete Nurse Workflow Specification*

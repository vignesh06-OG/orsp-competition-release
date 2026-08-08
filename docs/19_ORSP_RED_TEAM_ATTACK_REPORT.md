# ORSP-RT-001 — RED TEAM ATTACK REPORT
### Hostile Independent Safety Review

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-RT-001 |
| **File** | 19_ORSP_RED_TEAM_ATTACK_REPORT.md |
| **Revision** | A |
| **Stance** | Adversarial. No praise. Assume the design will fail in a real OR unless proven otherwise. |
| **Upstream** | Entire ORSP-01…18 package |
| **Doctrine check** | Attacks that push system toward count-of-record or closure authority are treated as **critical design abuse paths** |

---

# 1. EXECUTIVE HOSTILE SUMMARY

The package is a coherent **paper system**. It has not survived contact with:

- blood, metal multipath, production pressure, or night-shift staffing;
- a single signed verification run;
- a real SPD department;
- a hospital CISO;
- a Notified Body/FDA reviewer who dislikes Rule 11 software;
- a nurse who has been burned by “smart” OR gadgets.

**Greatest danger is not missing sensors — it is false reassurance dressed as safety infrastructure.**

---

# 2. ATTACK CATALOG

Severity: C Critical / H High / M Medium / L Low  
Likelihood: pre-mitigation engineering judgment in real OR once deployed without proof.

## 2.1 Hardware & physics

### ATK-HW-001 — Multipath “ghost sponge”
| | |
|--|--|
| **Assumption attacked** | RFID observation ≈ physical truth |
| **Scenario** | Metal table + lights + moving people create intermittent UHF reads of tags still on back table while chute inventory runs |
| **Why design may fail** | κ caps and multipath_suspect are unspecified in quantitative OR layouts; install survey optional |
| **Sev** | H | **Likely** | H |
| **Existing mitigation** | HF near-field preference; multi-modal HIGH bar; flags |
| **Residual** | HIGH FUS still possible if IR false + ghost RFID correlate by chance |
| **Required action** | Worst-case metal fixture suite; forbid HIGH without IR+impulse or dual independent |

### ATK-HW-002 — Bloody clump = one impulse, many items
| Assumption | Passage event maps cleanly to item acts |
| Scenario | Three soaked sponges stuffed as one clump |
| Why fail | Fusion emits one FUS; humans may subconsciously tally events |
| Sev | H | Likely | H |
| Mitigation | Non-count doctrine; untagged clump flags |
| Residual | Event counting culture |
| Action | HF training against event≠count; scenario ADV-002 mandatory |

### ATK-HW-003 — Load-cell “counts” by mass bins
| Assumption | Mass does not become inventory |
| Scenario | Future eng “helpfully” bins 3–5 g deltas as sponge guesses under schedule pressure |
| Why fail | Architecture forbids but org incentives strong |
| Sev | C | Likely | M |
| Mitigation | NOCOUNT CI; SYS-020 |
| Residual | Process failure |
| Action | Hard CI + RA claim police + code owners |

### ATK-HW-004 — Bypass toss into red bag beside chute
| Assumption | Physical architecture prevents workflow bypass |
| Scenario | Circulator under pressure uses kick bucket not instrumented |
| Why fail | Skirt sensor incomplete; fail-open means no force function |
| Sev | H | Likely | H |
| Mitigation | Advisory mismatch; IFU single aperture |
| Residual | **High** — convenience wins |
| Action | Hospital workflow contract; maybe larger aperture ergonomics; never claim prevention |

### ATK-HW-005 — IP seals pass lab, fail after 40 autoclave plate bangs + bleach
| Assumption | IP68 holds in service life |
| Scenario | Membrane micro-tear → intermittent resets misread as nuisance |
| Sev | M | Likely | M |
| Action | Cycle testing beyond happy IP; moisture false-negative study |

### ATK-HW-006 — IMU freefall miss + clamp slip
| Assumption | HAZ path catches drops |
| Scenario | Slow tip without freefall signature; instruments slide |
| Sev | H | Likely | M |
| Residual | Explicit in FMEA Yellow |
| Action | Mechanical first; don’t market drop detection as reliable safety |

## 2.2 Sensor fusion

### ATK-FUS-001 — Correlated false IR + acoustic slap
| Assumption | Multiple sensors are independent |
| Scenario | Same fluid stream breaks both beams and hits flap |
| Why fail | “Multi-modal” not independent |
| Sev | H | Likely | M |
| Action | Diversity analysis; require mass or RFID for HIGH in fluid-rich windows |

### ATK-FUS-002 — SYNC_LOST but UI still shows last HIGH confidence green chrome
| Assumption | Degraded state always perceived |
| Scenario | Strip ignored; old cards remain |
| Sev | H | Likely | H |
| Action | HF-DEG; auto-downgrade visual authority of stale FUS |

### ATK-FUS-003 — Quarantine discards the only good evidence after key rotation bug
| Assumption | Fail-closed integrity always safe |
| Scenario | Mis-provisioned key → all OBS quarantined → empty audit after incident |
| Sev | H | Likely | L–M |
| Action | Key rotation drills; dual-key accept window; conspicuous integrity alarm |

## 2.3 AI & analytics

### ATK-AI-001 — Model says nothing; staff reads silence as safety
| Assumption | AI anomaly detection will be noticed when absent |
| Scenario | AI process dead; calm UI |
| Sev | H | Likely | M |
| Mitigation | AI offline strip |
| Residual | Strip blindness |
| Action | Hard visual debt indicator; SYS health in chrome always |

### ATK-AI-002 — Speech “we’re good on sponges” → false process complete
| Assumption | Dialog acts help without usurping count |
| Scenario | NLU maps banter to COUNT_COMPLETE_DECLARED |
| Sev | C | Likely | M |
| Action | High threshold; dual touch attest only for completion; never speech-only seal of count process |

### ATK-AI-003 — NLG writes “team completed closing counts uneventfully” without attest evidence
| Assumption | Evidence linking prevents hallucination harm |
| Scenario | Linked to unrelated disposal FUS |
| Sev | H | Likely | M |
| Action | NLG allowlist templates; seal blocked if count attest missing regardless of prose |

### ATK-AI-004 — Risk % scares team into rushed wrong action
| Assumption | Risk display helps |
| Scenario | 72% process-gap risk → skip steps to “catch up” |
| Sev | M | Likely | M |
| Action | Default hide probabilities (UX already); HF validate |

### ATK-AI-005 — Handover false ALIGNED on shared delusion
| Assumption | Readback alignment catches errors |
| Scenario | Both nurses state “final count done” when sheet incomplete |
| Sev | C | Likely | M |
| Mitigation | Sensor timeline attach |
| Residual | **Cannot fix shared false belief with AI** |
| Action | Force display of open digital attest gaps; never call it count correct |

## 2.4 Human factors & workflow

### ATK-HFE-001 — LED green = “inventory OK”
| Assumption | Nurses will learn LED taxonomy |
| Scenario | New agency circulator first week |
| Sev | C | Likely | H |
| Action | Physical icon engraving “DEVICE” not “COUNT”; training gate HF-KNOW |

### ATK-HFE-002 — Production pressure normalization
| Assumption | Nurses will follow advisory prompts |
| Scenario | Surgeon yelling; silence 15 min looping |
| Sev | H | Likely | H |
| Residual | Sociotechnical — device cannot fix |
| Action | Don’t claim behavior change; measure override rates in PMS |

### ATK-HFE-003 — Closing “empty calm is success” backfires
| Assumption | Minimal UI reduces load |
| Scenario | Missing config of mandatory nodes → false calm |
| Sev | H | Likely | M |
| Action | Safe-default protocol packs; hospital config validation checklist |

### ATK-HFE-004 — Charge override becomes rubber stamp
| Assumption | Override with reason is rare and thoughtful |
| Scenario | Reason code “other” 90% |
| Sev | H | Likely | H |
| Action | PMS audit overrides; force free text min length; coaching not punishment alone |

### ATK-HFE-005 — Emergency hold-to-confirm too slow under gloves/blood
| Assumption | Guard prevents accidents without harming crisis |
| Scenario | User fails to activate emergency profile |
| Sev | M | Likely | M |
| Action | HF drill metrics; alternate large guarded control |

## 2.5 Emergency operation

### ATK-EM-001 — Soft suppress hides non-P0 that were actually critical clinically
| Assumption | Emergency mode preserves what matters |
| Scenario | Protocol re-timeout after stabilize suppressed too long |
| Sev | H | Likely | M |
| Action | Timer re-eval; forced re-entry list not silenceable |

### ATK-EM-002 — State desync dual console
| Assumption | Single case state authoritative |
| Scenario | Tablet offline clears emergency locally |
| Sev | H | Likely | L–M |
| Action | Single writer case state; no split brain |

## 2.6 Handover

### ATK-HO-001 — Incoming trusts device more than outgoing narrative
| Scenario | “System was quiet so we’re fine” |
| Sev | H | Likely | M |
| Action | Handover UI forces open items and non-authoritative evidence mirror |

### ATK-HO-002 — Badge share
| Scenario | Dual attest with one person two badges |
| Sev | M | Likely | M |
| Action | Hospital policy; optional face-to-face attestation culture |

## 2.7 Maintenance & sterilization

### ATK-SPD-001 — Electronics autoclaved once
| Assumption | Labels prevent misprocess |
| Sev | M | Likely | M |
| Action | Poka-yoke geometry cannot fit autoclave rack; thermal fuse telltale |

### ATK-SPD-002 — Plate cycle count lies
| Scenario | Tag counter not updated; worn plate warps |
| Sev | M | Likely | M |
| Action | Flatness QC; force retire policy |

### ATK-BIO-001 — Cal overdue overridden for “just today’s list”
| Sev | M | Likely | H |
| Action | Hard block clinical ready vs soft (governance choice) — pick one and HF it |

## 2.8 Cybersecurity

### ATK-CY-001 — Insider circulator + stolen biomed creds
| Scenario | Disable supervisor via broken RBAC |
| Sev | C | Likely | L |
| Action | Pen test; dual control; blue team |

### ATK-CY-002 — RF replay within window after clone
| Sev | H | Likely | L |
| Action | Tight ts windows; session nonces; anomaly on duplicate seq |

### ATK-CY-003 — Ransomware during case
| Sev | H | Likely | L–M |
| Action | Immutable export cadence; offline backup |

### ATK-CY-004 — Supply chain malicious RFID module
| Sev | H | Likely | L |
| Action | AVL; hash firmware of modules if possible |

## 2.9 Hospital integration

### ATK-INT-001 — Wrong patient, confirm clicked blind
| Sev | C | Likely | M |
| Action | Two-element verification UX; laterality hard stop |

### ATK-INT-002 — Interface engine maps FUS to “sponge count” OBX
| Assumption | Downstream will respect ICD |
| Sev | C | Likely | M |
| Action | Conformance suite; contractual HIS spec; refuse unsupported fields |

### ATK-INT-003 — PHI on shared boom display
| Sev | H | Likely | M |
| Action | Minimize tokens; privacy view distance |

## 2.10 Regulatory / claims

### ATK-REG-001 — Sales deck says “prevents RSI”
| Assumption | Claim discipline holds |
| Sev | C | Likely | H without controls |
| Action | Legal review every asset; SYS-020 |

### ATK-REG-002 — Predicate mismatch → surprise De Novo
| Sev | H (program) | Likely | M |
| Action | FDA Pre-Sub before hard tool spend |

### ATK-REG-003 — Rule 11 up-classification argument
| Sev | H | Likely | M |
| Action | Human-in-loop evidence; avoid autonomous language |

## 2.11 Misuse & misunderstanding

### ATK-MIS-001 — System used as sole count in ASC with weak policy
| Sev | C | Likely | M |
| Action | Labeling; admin config cannot disable count attest mandates |

### ATK-MIS-002 — Simulator metrics in 510(k) as clinical performance
| Sev | H | Likely | M if rushed |
| Action | Watermarks; RA training |

### ATK-MIS-003 — “Tagged list length” on screen during discrepancy becomes de facto count
| Sev | C | Likely | H |
| Action | Display design: no monospace length emphasis; qualitative only |

---

# 3. HIDDEN ASSUMPTION KILL LIST

| # | Hidden assumption | Kill status |
|---|-------------------|-------------|
| 1 | Sensor evidence means physical truth | **Killed** — multipath, clump, bypass |
| 2 | Multiple sensors are independent | **Killed** — fluid correlates IR+mic |
| 3 | Mass uniquely identifies item count | **Killed** — must never implement |
| 4 | RFID always detectable | **Killed** |
| 5 | AI anomalies will be noticed | **Killed** — silence/offline |
| 6 | Nurses follow advisories | **Killed** — pressure |
| 7 | Emergency preserves state | **At risk** — needs dual-console tests |
| 8 | Physical design prevents bypass | **Killed** |
| 9 | Watermarks stop misconception | **Unproven** |
| 10 | Hospital IT won’t invent count OBX | **Killed** as assumption |
| 11 | Paper verification = product safety | **Killed** — 0 tests run |
| 12 | Bench UHF ≈ OR UHF | **Killed** |

---

# 4. TOP CRITICAL ATTACK PATHS (PRIORITY FIX BEFORE DEMO)

1. **False reassurance / count misconception** (ATK-HFE-001, MIS-003, AI-002, REG-001)  
2. **HIS maps to legal count** (ATK-INT-002)  
3. **Bypass chute** (ATK-HW-004)  
4. **Correlated multi-sensor false HIGH** (ATK-FUS-001 + HW-001)  
5. **Handover shared delusion** (ATK-AI-005)  
6. **Speech auto-completes count process** (ATK-AI-002)  
7. **Sales claim creep** (ATK-REG-001)  

---

# 5. WHAT WOULD MAKE THE RED TEAM STAND DOWN (PARTIAL)

Only with evidence:

- HF summative 100% knowledge probe + low serious use errors  
- NOCOUNT+FORBID suites green on real builds  
- Metal multipath suite metrics  
- ADV-001…025 signed  
- HIS conformance contractual tests  
- Emergency dual-user drills  
- PMS plan live for misconception complaints  

Until then: **do not demo as “OR safety completed.”** Demo only as “engineering sensing+workflow bench.”

---

# 6. ENDORSEMENT (ADVERSARIAL REVIEWER)

| Role | Signature | Date |
|------|-----------|------|
| Red Team Lead (independent) | | |
| Clinical Safety (acknowledge residuals) | | |
| Quality (file in DHF) | | |

*End ORSP-RT-001 Rev A — Hostile by design*
